/***************************************************************************//**
 * @file     isp_user.c
 * @brief    ISP command source file
 * @version  0x32
 *
 * @copyright SPDX-License-Identifier: Apache-2.0
 * @copyright Copyright (C) 2021 Nuvoton Technology Corp. All rights reserved.
 ******************************************************************************/
#include <stdio.h>
#include <string.h>
#include "NuMicro.h"
#include "isp_user.h"
#include "i2c_transfer.h"
#include "ssd1306.h"
#include "HAL_TICK_CONTROL.h"
#include "targetdev.h"

// -----------DEBUG-------------

// -----------DEBUG-------------
#define DEBUG
#define i2c_delay 1000
#define CHECK_RETRY 3   /* re-read attempts per address in check_boot (flowchart "Re-try Read") */

/* Boot-state codes reported per slot by CMD_GET_HUBBOOT.
 * 0x0 = APROM, 0x1 = LDROM (both require a Nuvoton ISP device @0x70).
 * BOOT_HUB_ONLY = only an SPD5 hub is present (Nuvoton or 3rd-party); the
 * slot supports SPD read/write but NOT APROM programming. Keep this value in
 * sync with BOOT_HUB_ONLY in the Tool (DDR5_test.py). */
#define BOOT_HUB_ONLY 0x2
#define BOOT_SCAN_ERROR 0xFE

/* Max payload of one CMD_READ_APROM response: the response packet carries a 4-byte
 * header, and u32Data[] / g_au8ResponseBuff are PACK_SIZE bytes (word aligned). */
#define ISP_READ_MAX_LEN   (PACK_SIZE - 8)

/* Data Flash layout used by offline programming: base+0x400 holds [len 4B][crc32 4B][bin]. */
#define DF_BIN_HEADER_OFFSET   0x400
#define DF_BIN_BODY_OFFSET     0x408
#define OFFLINE_APROM_MAX_SIZE 0x10000UL
/* Erase size for offline data: SPD 0x400 + header 8 + 64KB bin, rounded up to 4KB pages. */
#define DF_ERASE_SIZE          (((DF_BIN_BODY_OFFSET + 0x10000UL) + FMC_FLASH_PAGE_SIZE - 1UL) & ~(FMC_FLASH_PAGE_SIZE - 1UL))

uint8_t g_au8ResponseBuff[PACK_SIZE];

static uint8_t g_au8ApromBuf[FMC_FLASH_PAGE_SIZE];

uint32_t g_u32UpdateApromCmd;
uint32_t g_u32ApromSize, g_u32DataFlashAddr, g_u32DataFlashSize;

I2C_T * I2C_PORT[5] = {I2C0, I2C1, I2C2, I2C4, I2C3};
uint8_t port_boot_state[MAX_PORT];
uint8_t port_boot_addr[MAX_PORT];
uint8_t port_spd_state[MAX_PORT] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF};
uint8_t port_spd_addr[MAX_PORT];
uint8_t port_is_1264[MAX_PORT];   /* 1 = NUC1264, 0 = NUC1263, per-port device type */

static  uint8_t  I2C_TxData[65];
static  uint8_t  I2C_RxData_0[65];
static  uint8_t  I2C_RxData_1[65];
static  uint8_t  I2C_RxData_2[65];
static  uint8_t  I2C_RxData_3[65];
static  uint8_t  I2C_RxData_4[65];
static  uint8_t* I2C_RxData[5] = {I2C_RxData_0, I2C_RxData_1, I2C_RxData_2, I2C_RxData_4, I2C_RxData_3};

extern int view_mode;
extern unsigned char st[1024];

static  uint8_t  Verify_Data[65];
static  uint8_t  isNuvoton = 0;
static  uint8_t  isNuvotonSPD = 0;

uint32_t u32Data[PACK_SIZE / 4];
void check_boot(void);

static uint16_t Checksum(unsigned char *buf, int len)
{
    int i;
    uint16_t c;

    for(c = 0, i = 0 ; i < len; i++)
    {
        c += buf[i];
    }
		
    return (c);
}

static void sel_map_addr(uint8_t u8Lcmd, uint8_t u8Lext,
                         uint8_t sel_addr[MAX_PORT],
                         uint8_t *pI2C_num, uint8_t *pI2C_ext)
{
    uint8_t num = 0, ext = 0;
    for (int i = 0; i < MAX_PORT; i++){
        sel_addr[i] = (port_spd_state[i] == 0x0)   ? port_spd_addr[i]
                    : (port_boot_state[i] != 0xFF) ? port_boot_addr[i]
                    : (port_spd_state[i] == 0x2)   ? port_spd_addr[i]
                    :                                port_boot_addr[i];
        if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0) num |= (0x01 << i);
        else if (i == 4 && u8Lext != 0x0) ext = 1;
    }
    *pI2C_num = num;
    *pI2C_ext = ext;
}

static void sel_run_target(uint8_t u8Lcmd, uint8_t u8Lext,
                           uint8_t sel_addr[MAX_PORT],
                           uint8_t *pI2C_num, uint8_t *pI2C_ext)
{
    uint8_t num = 0, ext = 0;
    for (int i = 0; i < MAX_PORT; i++){
        uint8_t selected = (i != 4) ? ((u8Lcmd & (0x01 << i)) != 0x0) : (u8Lext != 0x0);
        uint8_t is_spd   = (port_spd_state[i]  == 0x0);
        uint8_t is_aprom = (port_boot_state[i] == 0x0);
        sel_addr[i] = is_spd ? port_spd_addr[i] : port_boot_addr[i];
        if (selected && (is_spd || is_aprom)){
            if (i != 4) num |= (0x01 << i);
            else        ext = 1;
        }
    }
    *pI2C_num = num;
    *pI2C_ext = ext;
}

static void sel_spd_target(uint8_t u8Lcmd, uint8_t u8Lext,
                           uint8_t sel_addr[MAX_PORT],
                           uint8_t *pI2C_num, uint8_t *pI2C_ext)
{
    uint8_t num = 0, ext = 0;
    for (int i = 0; i < MAX_PORT; i++){
        uint8_t selected = (i != 4) ? ((u8Lcmd & (0x01 << i)) != 0x0) : (u8Lext != 0x0);
        uint8_t is_spd   = (port_spd_state[i]  == 0x0) || (port_spd_state[i] == 0x2);
        uint8_t is_aprom = (port_boot_state[i] == 0x0);
        sel_addr[i] = is_spd ? port_spd_addr[i] : port_boot_addr[i];
        if (selected && (is_spd || is_aprom)){
            if (i != 4) num |= (0x01 << i);
            else        ext = 1;
        }
    }
    *pI2C_num = num;
    *pI2C_ext = ext;
}

/* Apply the I2C bus clock to every port. The value is volatile: it is NOT stored in
 * Data Flash and falls back to I2C_CLK_DEFAULT after a power cycle. Out-of-range
 * values are replaced by I2C_CLK_DEFAULT. */
void Apply_I2C_Clock(uint32_t clk)
{
	if (clk < I2C_CLK_MIN || clk > I2C_CLK_MAX) clk = I2C_CLK_DEFAULT;

	I2C_SetBusClockFreq(I2C0, clk);
	I2C_SetBusClockFreq(I2C1, clk);
	I2C_SetBusClockFreq(I2C2, clk);
	I2C_SetBusClockFreq(I2C3, clk);
	I2C_SetBusClockFreq(I2C4, clk);
	UI2C_SetBusClockFreq(UI2C0, clk);
	i2c_clock_time = (int)clk;
}

/* 1 if [addr, addr+len) lies entirely inside Data Flash (g_u32DataFlashAddr/Size must be valid). */
static int df_range_ok(uint32_t addr, uint32_t len)
{
	if (g_u32DataFlashSize == 0 || len > g_u32DataFlashSize) return 0;
	if (addr < g_u32DataFlashAddr) return 0;
	return (addr - g_u32DataFlashAddr) <= (g_u32DataFlashSize - len);
}

/* Standard CRC-32 (zlib / 0xEDB88320) of len bytes in Data Flash; addr must be 4-byte aligned. */
static uint32_t df_crc32(uint32_t addr, uint32_t len)
{
	uint32_t crc = 0xFFFFFFFF;
	uint32_t word = 0;
	for (uint32_t i = 0; i < len; i++){
			if ((i & 3) == 0){
					FMC_Read_User(addr + i, &word);
			}
			crc ^= (word >> ((i & 3) * 8)) & 0xFF;
			for (int b = 0; b < 8; b++){
					crc = (crc >> 1) ^ (0xEDB88320u & (0u - (crc & 1u)));
			}
	}
	return ~crc;
}

/* Port masks used by the offline flow: bit i = port i (0..3 = num bits, 4 = ext port). */
static uint8_t port_mask(uint8_t num, uint8_t ext)
{
	return (uint8_t)((num & 0x0F) | (ext ? 0x10 : 0x00));
}

/* A timeout-only exclusion mask scoped to the current online SPD or APROM burn.
 * It is applied only to write transfers; selection/reply masks and later verification
 * remain unchanged. A new burn resets its own mask, so replacing a DIMM needs no reboot. */
static uint8_t spd_timeout_skip_mask = 0;
static uint8_t aprom_timeout_skip_mask = 0;

/* CMD_CONNECT with ext=0 is also used as an in-burn heartbeat. Only the Tool's
 * explicit new-session marker may release both masks; ordinary pings must not. */
#define CONNECT_NEW_SESSION_EXT  0xA5u

static void clear_burn_timeout_masks(void)
{
	spd_timeout_skip_mask = 0;
	aprom_timeout_skip_mask = 0;
}

static void apply_timeout_skip(uint8_t selected_num, uint8_t selected_ext, uint8_t skip_mask,
								  uint8_t *active_num, uint8_t *active_ext)
{
	*active_num = (uint8_t)(selected_num & (uint8_t)~(skip_mask & 0x0F));
	*active_ext = ((skip_mask & 0x10) != 0) ? 0 : (uint8_t)(selected_ext & 0x01);
}

static void accumulate_i2c_timeouts(uint8_t *skip_mask)
{
	*skip_mask |= i2c_last_timeout;
}

/* NUC1263 online CRC start: capture the register ACK before STOP changes status.
 * The legacy zero-payload helper's returned byte count cannot report that ACK. */
static uint8_t crc_start_1263_one(int port)
{
	I2C_T *p = I2C_PORT[port];
	uint8_t expected[3] = {0x08u, 0x18u, 0x28u};
	uint8_t failed = 0;
	I2C_START(p);
	for (int step = 0; step < 3; step++){
		uint32_t wait = I2C_TIMEOUT / 100u;
		while (!(p->CTL0 & I2C_CTL0_SI_Msk) && --wait) {}
		if (wait == 0 || I2C_GET_STATUS(p) != expected[step]){
			failed = 1;
			break;
		}
		if (step < 2){
			I2C_SET_DATA(p, (step == 0) ? (uint8_t)(port_boot_addr[port] << 1u) : 0xA4u);
			I2C_SET_CONTROL_REG(p, I2C_CTL_SI);
		}
	}
	I2C_SET_CONTROL_REG(p, I2C_CTL_STO_SI);
	uint32_t wait = I2C_TIMEOUT / 100u;
	while ((p->CTL0 & I2C_CTL0_STO_Msk) && --wait) {}
	if (failed || wait == 0){
		I2C_Port_Recover(port);
		return 0;
	}
	return 1;
}

/* Clear the DDR5 SPD Hub NVM write-protect maps (MR12/MR13), then read them
 * back on every selected port. A zero bit means the corresponding NVM block
 * is not protected. Return a per-port mask for any failed I2C operation or
 * any protection bit that remained set. */
static uint8_t spd_clear_write_protect(uint8_t num, uint8_t ext,
                                      uint8_t spd_addr[MAX_PORT])
{
	uint8_t target = port_mask(num, ext);
	uint8_t fail = 0;
	uint8_t read_fail;

	if (target == 0){
		return 0;
	}

	I2C_TxData[0] = 0x00;
	I2C_Read_Write(num, ext, spd_addr, 0x0C, (uint8_t *)I2C_TxData,
	               (uint8_t **)I2C_RxData, 1, 0, 1);
	fail |= (uint8_t)(i2c_last_fail & target);

	I2C_TxData[0] = 0x00;
	I2C_Read_Write(num, ext, spd_addr, 0x0D, (uint8_t *)I2C_TxData,
	               (uint8_t **)I2C_RxData, 1, 0, 1);
	fail |= (uint8_t)(i2c_last_fail & target);
	CLK_SysTickDelay(20000);

	I2C_Read_Write(num, ext, spd_addr, 0x0C, (uint8_t *)I2C_TxData,
	               (uint8_t **)I2C_RxData, 0, 1, 1);
	read_fail = (uint8_t)(i2c_last_fail & target);
	fail |= read_fail;
	for (int i = 0; i < MAX_PORT; i++){
		uint8_t bit = (uint8_t)(1u << i);
		if ((target & bit) && !(read_fail & bit) && I2C_RxData[i][0] != 0x00){
			fail |= bit;
		}
	}

	I2C_Read_Write(num, ext, spd_addr, 0x0D, (uint8_t *)I2C_TxData,
	               (uint8_t **)I2C_RxData, 0, 1, 1);
	read_fail = (uint8_t)(i2c_last_fail & target);
	fail |= read_fail;
	for (int i = 0; i < MAX_PORT; i++){
		uint8_t bit = (uint8_t)(1u << i);
		if ((target & bit) && !(read_fail & bit) && I2C_RxData[i][0] != 0x00){
			fail |= bit;
		}
	}

	return fail;
}

/* Selected ports on which a Nuvoton ISP device or an SPD hub answered in the last
 * check_boot(): these are the ports the operator expects a PASS/FAIL LED for. */
static uint8_t sel_present_mask(uint8_t num_base, uint8_t ext_base)
{
	uint8_t sel = port_mask(num_base, ext_base);
	uint8_t m = 0;
	for (int i = 0; i < MAX_PORT; i++){
			if ((sel & (0x1 << i)) && (port_boot_state[i] != 0xFF || port_spd_state[i] != 0xFF)){
					m |= (uint8_t)(0x1 << i);
			}
	}
	return m;
}

/* A port that fails this many SPD transfers in a row is treated as not answering. Every failed
 * transfer to a silent port costs a no-progress timeout (0.1 to 0.3 s), so without a limit one dead
 * DIMM would stall the whole offline SPD stage for minutes. */
#define SPD_DEAD_LIMIT   6

/* One register write to the ports in (num, ext) minus *dead, using I2C_TxData. Tracks consecutive
 * failures per port in cnt[]; a port reaching SPD_DEAD_LIMIT is added to *dead and not written again
 * (it is reported FAIL by the readback stage). A port that answers again resets its counter, so a
 * transient error or a short NVM-busy NACK never drops a working DIMM. */
static void spd_wr(uint8_t *dead, uint8_t cnt[MAX_PORT], uint8_t num, uint8_t ext,
                   uint8_t spd_addr[MAX_PORT], uint8_t reg, int len)
{
	uint8_t mask = (uint8_t)(port_mask(num, ext) & ~*dead);

	if (mask == 0){
		return;
	}
	I2C_Read_Write(mask & 0x0F, (mask & 0x10) ? 1 : 0, spd_addr, reg, (uint8_t *)I2C_TxData,
	               (uint8_t **)I2C_RxData, len, 0, 1);
	for (int i = 0; i < MAX_PORT; i++){
		uint8_t bit = (uint8_t)(0x1 << i);
		if (!(mask & bit)){
			continue;
		}
		if (i2c_last_fail & bit){
			if (++cnt[i] >= SPD_DEAD_LIMIT){
				*dead |= bit;
			}
		}
		else {
			cnt[i] = 0;
		}
	}
}

/* Show the result LEDs: FAIL (0x1) has priority over PASS (0x4); ports in neither mask stay dark. */
static void led_show_result(uint8_t pass_mask, uint8_t fail_mask)
{
	uint32_t light = 0x7FFF;
	for (int i = 0; i < MAX_PORT; i++){
			if (fail_mask & (0x1 << i)){
					light &= ~(0x1u << (i * 3));   // FAIL ON
			}
			else if (pass_mask & (0x1 << i)){
					light &= ~(0x4u << (i * 3));   // PASS ON
			}
	}
	gpio_led_ctrl(light);
}

/* Build " 1 3 0" style slot list (slot# matches the UI: ext port = SLOT0, else i+1). */
static void slot_list(char *buf, size_t size, uint8_t mask)
{
	buf[0] = 0;
	for (int i = 0; i < MAX_PORT; i++){
			if (mask & (0x1 << i)){
					char tmp[8];
					sprintf(tmp, " %d", (i == 4) ? 0 : i + 1);
					if (strlen(buf) + strlen(tmp) < size){
							strcat(buf, tmp);
					}
			}
	}
}

/* Read the 1024-byte SPD back from every port in `mask` and compare it with the image
 * stored at df_addr (Data Flash, SPD at offset 0). Returns the mask of ports that differ.
 * Each port's receive buffer is pre-filled with the inverse of the expected data, so a
 * port that does not answer can never match by accident. */
static uint8_t spd_readback_mismatch(uint8_t mask, uint8_t spd_addr[MAX_PORT], uint32_t df_addr)
{
	uint8_t bad = 0;
	uint8_t live = mask;            // ports still being read; a port that keeps failing is dropped (bounded time)
	uint8_t miss[MAX_PORT] = {0};   // consecutive failed blocks per port
	uint8_t num = mask & 0x0F;
	uint8_t ext = (mask & 0x10) ? 1 : 0;
	uint32_t word[8];
	uint8_t expb[32];

	if (mask == 0){
			return 0;
	}
	for (int page = 0; page < 8; page++){
			I2C_TxData[0] = (uint8_t)page;
			I2C_Read_Write(num, ext, spd_addr, 0x0B, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
			CLK_SysTickDelay(10000);
			for (int blk = 0; blk < 4; blk++){
					for (int w = 0; w < 8; w++){
							FMC_Read_User(df_addr + page * 128 + blk * 32 + w * 4, &word[w]);
					}
					memcpy(expb, word, 32);
					uint8_t blk_bad = 0;
					uint8_t rd = live;
					// One retry per block (only for the ports that differed) so a single transient
					// I2C error does not fail a correct SPD.
					for (int attempt = 0; attempt < 2 && rd; attempt++){
							for (int i = 0; i < MAX_PORT; i++){
									if (rd & (0x1 << i)){
											for (int j = 0; j < 32; j++){
												I2C_RxData[i][j] = (uint8_t)~expb[j];
											}
									}
							}
							I2C_Read_Write(rd & 0x0F, (rd & 0x10) ? 1 : 0, spd_addr, (uint8_t)(0x80 + blk * 32), (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 32, 1);
							blk_bad = 0;
							for (int i = 0; i < MAX_PORT; i++){
									if ((rd & (0x1 << i)) && memcmp(I2C_RxData[i], expb, 32) != 0){
											blk_bad |= (uint8_t)(0x1 << i);
									}
							}
							rd = blk_bad;
					}
					bad |= blk_bad;
					for (int i = 0; i < MAX_PORT; i++){
							if (!(live & (0x1 << i))){
									continue;
							}
							if (blk_bad & (0x1 << i)){
									if (++miss[i] >= SPD_DEAD_LIMIT){
											live &= (uint8_t)~(0x1 << i);
									}
							}
							else {
									miss[i] = 0;
							}
					}
					num = live & 0x0F;
					ext = (live & 0x10) ? 1 : 0;
			}
	}
	// Leave the SPD page register at page 0, like the online flow (Reset_SPD_page).
	I2C_TxData[0] = 0;
	I2C_Read_Write(mask & 0x0F, (mask & 0x10) ? 1 : 0, spd_addr, 0x0B, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
	CLK_SysTickDelay(10000);
	return bad;
}

/* SPD stage epilogue: read back every selected port, compare with the Data Flash image and
 * drive the PASS/FAIL LEDs. Ports in `present` (selected and seen at start) that did not
 * read back identical - mismatch, no SPD hub, or lost after the LDROM->APROM jump - show
 * FAIL. Returns the FAIL mask. */
static uint8_t spd_verify_and_light(uint8_t present, uint8_t written, uint8_t wr_fail,
                                    uint8_t spd_addr[MAX_PORT], uint32_t df_addr)
{
	uint8_t check = (uint8_t)(written & ~wr_fail);
	uint8_t bad;
	uint8_t pass;
	uint8_t fail;

	present |= written;
	CLK_SysTickDelay(50000);   // let the last SPD block finish committing
	CLK_SysTickDelay(50000);
	bad = spd_readback_mismatch(check, spd_addr, df_addr);
	pass = (uint8_t)(check & ~bad);
	fail = (uint8_t)(present & ~pass);
	led_show_result(pass, fail);
	return fail;
}

int ParseCmd(uint8_t *pu8Buffer, uint32_t u8len)
{
    uint8_t *pu8Response;
    uint16_t u16Lcksum;
	uint8_t u8Lcmd, u8Lext;
    uint32_t u32srclen, u32i, u32StartAddress;
    uint8_t *pu8Src;
    pu8Response = g_au8ResponseBuff;
    pu8Src = pu8Buffer;
	
	uint32_t light_ctrl = 0xFFFF;
	
    u32srclen = u8len;
    u8Lcmd = inps(pu8Src);
    pu8Src += 1;
    u32srclen -= 1;
	u8Lext = inps(pu8Src);
    pu8Src += 1;
    u32srclen -= 1;
	
	memset(I2C_TxData, 0xFF, sizeof(I2C_TxData));
	memset(I2C_RxData_0, 0xFF, sizeof(I2C_RxData_0));
	memset(I2C_RxData_1, 0xFF, sizeof(I2C_RxData_1));
	memset(I2C_RxData_2, 0xFF, sizeof(I2C_RxData_2));
	memset(I2C_RxData_4, 0xFF, sizeof(I2C_RxData_4));
	memset(I2C_RxData_3, 0xFF, sizeof(I2C_RxData_3));
	
	memset(pu8Response, 0xFF, 64);
	I2C_Cmd_Begin();   /* forget the I2C timeouts of the previous command */

    if(u8Lcmd == CMD_GET_FWVER)
    {
        pu8Response[4] = FW_VERSION; /* version 2.3 */
		pu8Response[3] = 0;
		pu8Response[2] = 0;
		goto out;
    }
    else if(u8Lcmd == CMD_GET_DEVICEID)
    {			
		pu8Response[3] = 0;
		pu8Response[2] = 0;
			
        pu8Response[7] = (uint8_t)((SYS->PDID >> 24) & 0xFF); 
		pu8Response[6] = (uint8_t)((SYS->PDID >> 16) & 0xFF);
		pu8Response[5] = (uint8_t)((SYS->PDID >> 8) & 0xFF);  
		pu8Response[4] = (uint8_t)(SYS->PDID & 0xFF);

        goto out;
    }
	else if(u8Lcmd == CMD_UPDATE_CLOCK)
    {
		/* Volatile set only: no Data Flash access. */
		uint32_t i2c_clock = I2C_CLK_DEFAULT;
		memcpy(&i2c_clock, pu8Src, sizeof(i2c_clock));
		Apply_I2C_Clock(i2c_clock);
	}
	else if(u8Lcmd == CMD_READ_CONFIG)
    {
		uint32_t u32Data, u32Data2;
			
        SYS_UnlockReg();
		FMC_Open(); 
		FMC_ENABLE_AP_UPDATE();
		FMC_ENABLE_CFG_UPDATE();
	
		FMC_Read_User(Config0, &u32Data);
		FMC_Read_User(Config1, &u32Data2);
	
		pu8Response[11] = (uint8_t)((u32Data2 >> 24) & 0xFF); 
		pu8Response[10] = (uint8_t)((u32Data2 >> 16) & 0xFF);
		pu8Response[9] = (uint8_t)((u32Data2 >> 8) & 0xFF);  
		pu8Response[8] = (uint8_t)(u32Data2 & 0xFF);
	
		pu8Response[7] = (uint8_t)((u32Data >> 24) & 0xFF); 
		pu8Response[6] = (uint8_t)((u32Data >> 16) & 0xFF);
		pu8Response[5] = (uint8_t)((u32Data >> 8) & 0xFF);  
		pu8Response[4] = (uint8_t)(u32Data & 0xFF);
	
		pu8Response[3] = 0;
		pu8Response[2] = 0;
	
		FMC_DISABLE_CFG_UPDATE();
		FMC_DISABLE_AP_UPDATE(); 
		FMC_Close(); 
		SYS_LockReg();
			
        goto out;
    }
    else if(u8Lcmd == CMD_CONNECT)
    { 
		if (u8Lext == CONNECT_NEW_SESSION_EXT){
				clear_burn_timeout_masks();
		}
		pu8Response[2] = 0;
		pu8Response[3] = 0;
	
		pu8Response[7] = (uint8_t)((SYS->PDID >> 24) & 0xFF); 
		pu8Response[6] = (uint8_t)((SYS->PDID >> 16) & 0xFF);
		pu8Response[5] = (uint8_t)((SYS->PDID >> 8) & 0xFF);  
		pu8Response[4] = (uint8_t)(SYS->PDID & 0xFF);

        goto out;
    }
	else if(u8Lcmd == CMD_ERASE_APROM)
    { 
		/* Offline Data Flash upload begins here, not an online target erase. */
		clear_burn_timeout_masks();
		SYS_UnlockReg();
		FMC_Open(); 
		FMC_ENABLE_AP_UPDATE();
	
		g_u32ApromSize = GetApromSize();
		GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
		
		u32StartAddress = g_u32DataFlashAddr;
	
		if(g_u32DataFlashSize != 0)
		{
			uint32_t u32EraseSize = (g_u32DataFlashSize < DF_ERASE_SIZE) ? g_u32DataFlashSize : DF_ERASE_SIZE;
			int retc = EraseAP(g_u32DataFlashAddr, u32EraseSize);
		}
		
		FMC_DISABLE_AP_UPDATE(); 
		FMC_Close(); 
		SYS_LockReg();
        goto out;
    }
		else if(u8Lcmd == CMD_UPDATE_APROM)
    { 
		// write data into dataflash 
		SYS_UnlockReg();
		FMC_Open(); 
		FMC_ENABLE_AP_UPDATE();
		if (inpb(pu8Src) != 0){
				u32srclen = inpb(pu8Src) - 5;
				pu8Src += 2;
		}
		else {
			u32srclen = inps(pu8Src + 1);
			pu8Src += 3;
		}
		u32StartAddress = inpw(pu8Src);
		pu8Src += 4;
		/* Host-supplied range: must stay inside Data Flash and inside this packet. */
		g_u32ApromSize = GetApromSize();
		GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
		if (df_range_ok(u32StartAddress, u32srclen) && u32srclen <= u8len - (uint32_t)(pu8Src - pu8Buffer)){
				/* Also allow a fresh offline upload without a preceding erase. */
				if (u32srclen != 0 &&
						(u32StartAddress == g_u32DataFlashAddr ||
						 u32StartAddress == g_u32DataFlashAddr + DF_BIN_HEADER_OFFSET ||
						 u32StartAddress == g_u32DataFlashAddr + DF_BIN_BODY_OFFSET)){
						clear_burn_timeout_masks();
				}
				WriteData(u32StartAddress, u32StartAddress + u32srclen, (uint32_t *)(uint32_t)pu8Src);
		}
	
		FMC_DISABLE_AP_UPDATE(); 
		FMC_Close(); 
		SYS_LockReg();
        goto out;
    }
		else if(u8Lcmd == CMD_READ_APROM)
    { 				
				// read dataflash 
				SYS_UnlockReg();
				FMC_Open(); 
				FMC_ENABLE_AP_UPDATE();
				if (inpb(pu8Src) != 0){
						u32srclen = inpb(pu8Src) - 1;
						pu8Src += 2;
				}
				else {
						u32srclen = inps(pu8Src + 1);
						pu8Src += 3;
				}
				u32StartAddress = inpw(pu8Src);
				/* Host-supplied range: must stay inside Data Flash and fit the response packet. */
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				if (u32srclen > ISP_READ_MAX_LEN || !df_range_ok(u32StartAddress, u32srclen)){
						u32srclen = 0;
				}
				ReadData(u32StartAddress, u32StartAddress + u32srclen, (uint32_t *)u32Data);
			
				pu8Response[3] = 0;
				pu8Response[2] = 0;
			
				for (int i = 0; i * 4 < u32srclen; i++){
						pu8Response[7 + i * 4] = (uint8_t)((u32Data[i] >> 24) & 0xFF); 
						pu8Response[6 + i * 4] = (uint8_t)((u32Data[i] >> 16) & 0xFF);
						pu8Response[5 + i * 4] = (uint8_t)((u32Data[i] >> 8) & 0xFF);  
						pu8Response[4 + i * 4] = (uint8_t)(u32Data[i] & 0xFF);
				}
			
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
        goto out;
    }
		else if((u8Lcmd & 0xF0) == CMD_ERASE_HUB){
				// ERASE 
				aprom_timeout_skip_mask = 0;    /* begin a fresh APROM burn */
				pu8Response[3] = 0;
				int ret = 0;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				for(int i = 0 ; i < MAX_PORT ; i++){
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
						}
				}

				uint8_t magic_type = inpb(pu8Src + 7);
				if (magic_type != 0xFF){
						uint8_t type_mismatch = 0;
						for (int i = 0 ; i < MAX_PORT ; i++){
								if (i != 4 && ((I2C_num >> i) & 0x1) && (port_is_1264[i] != magic_type)){
										type_mismatch = 1;
								}
								else if (i == 4 && (I2C_ext & 0x1) && (port_is_1264[i] != magic_type)){
										type_mismatch = 1;
								}
						}
						if (type_mismatch){
								light_ctrl = 0x7FFF;
								pu8Response[3] = I2C_num;
								pu8Response[2] = I2C_ext;
								goto out;
						}
				}

				for (int j = 0; j < 7; j++)
				{
						I2C_TxData[j] = inpb(pu8Src + j);
				}
				ret = I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0x80, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 7, 0, 1);
				accumulate_i2c_timeouts(&aprom_timeout_skip_mask);
				light_ctrl = 0x7FFF;
				pu8Response[3] = I2C_num;
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_WRITE_HUB){
				//WRITE
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				int ret = 0; 
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				light_ctrl = 0x7FFF;						
				for(int i = 0 ; i < MAX_PORT ; i++){
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
								light_ctrl -= (0x2 << (i * 3));
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
								light_ctrl -= (0x2 << (i * 3));
						}
				}
				uint8_t selected_num = I2C_num;
				uint8_t selected_ext = I2C_ext;
				apply_timeout_skip(selected_num, selected_ext, aprom_timeout_skip_mask, &I2C_num, &I2C_ext);

				unsigned int total_length = 0;
				unsigned int write_addr = 0;
				unsigned int dcount = 0;
				if (inpb(pu8Src) != 0){
						total_length = inpb(pu8Src + 1);
						pu8Src += 2;
				}
				else {
						total_length = inps(pu8Src + 1);
						pu8Src += 3;
				}
				write_addr = inpw(pu8Src);
				pu8Src += 4;

				while(total_length > 0){
						//printf("total_length = %d, head = %d\n", total_length, inpb(pu8Src));
						//CLK_SysTickDelay(i2c_delay);
						dcount = (total_length > 16) ? 16 : total_length;
						I2C_TxData[0] = dcount + 5;
						I2C_TxData[1] = dcount;
						memcpy(&I2C_TxData[2], &write_addr, 4);
						for (int j = 0; j < dcount; j++){
								I2C_TxData[j + 6] = inpb(pu8Src + j);
						}
						//printf("write_addr = %d, dcount = %d\n", write_addr, dcount);
						ret = I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0x81, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, dcount + 6, 0, 1);
						/* Online APROM: allow target Flash processing after each <=16-byte
						 * write, including the final chunk before the USB reply. */
						if (I2C_num || I2C_ext){
								CLK_SysTickDelay(1000);
						}
						accumulate_i2c_timeouts(&aprom_timeout_skip_mask);
						apply_timeout_skip(selected_num, selected_ext, aprom_timeout_skip_mask, &I2C_num, &I2C_ext);
						total_length -= dcount;
						write_addr += dcount;
						pu8Src += dcount;
				}
				
				pu8Response[3] = selected_num;
				pu8Response[2] = selected_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_READ_HUB){
				//READ
				pu8Response[3] = 0;
				int ret = 0; 
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				for(int i = 0 ; i < MAX_PORT ; i++){
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
						}
				}
				unsigned int total_length = 0;
				unsigned int read_addr = 0;
				unsigned int read_length = 0;
				unsigned int dcount = 0;
				if (inpb(pu8Src) != 0){
						total_length = inpb(pu8Src + 1);
						pu8Src += 2;
				}
				else {
						total_length = inps(pu8Src + 1);
						pu8Src += 3;
				}
				read_addr = inpw(pu8Src);
				pu8Src += 4;
				while(total_length > 0){
						dcount = (total_length > 60)? 60 : total_length;
						I2C_TxData[0] = 5;
						I2C_TxData[1] = dcount;
						memcpy(&I2C_TxData[2], &read_addr, 4);
						ret = I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xA1, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 6, 64, 1);
						for (int i = 0 ; i < MAX_PORT ; i++){
								if((i < 4 && (((0x1 << i) & I2C_num) != 0)) || ((i == 4) && ((0x1 & I2C_ext) != 0))){
										for (int j = 0; j < 60; j++){
												pu8Response[j + 4 + read_length] = I2C_RxData[i][4 + j];
										}
										break;
								}
						}
						total_length -= dcount;
						read_addr += dcount;
						read_length += dcount;
						pu8Src += dcount;
				}				
				pu8Response[3] = I2C_num;	
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_VERIFY_CHECKSUM){
				//WRITE
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				int ret = 0; 
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t crc_io_fail = 0;
				uint32_t crc32 = inpw(pu8Src);
				light_ctrl = 0x7FFF;
				for(int i = 0 ; i < MAX_PORT ; i++){
						pu8Response[4 + i] = 0;
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
						}
						for(int j = 0; j < 4; j++){
								I2C_RxData[i][j] = 0;
						}
				}
				{
						uint8_t use_1264 = 0;
						for (int i = 0; i < MAX_PORT; i++){
								if (((i < 4 && (((0x1 << i) & I2C_num) != 0)) || ((i == 4) && ((0x1 & I2C_ext) != 0))) && port_is_1264[i]){
										use_1264 = 1;
										break;
								}
						}

						/* Online writes have no whole-image end marker. Settle the
						 * last APROM write for 200 ms before requesting its CRC. */
						CLK_SysTickDelay(50000);
						CLK_SysTickDelay(50000);
						CLK_SysTickDelay(50000);
						CLK_SysTickDelay(50000);
						if (use_1264){
								/* Keep the existing NUC1264/mixed-device transaction sequence. */
								I2C_WriteMultiBytesOneReg_2(I2C_num, I2C_ext, I2C_PORT, port_boot_addr, 0xA4, I2C_TxData, 0);
								for(int i = 0 ; i < 80; i++){
										CLK_SysTickDelay(50000);
								}
								I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xA4, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 16, 1);
						}
						else{
								uint8_t targets = port_mask(I2C_num, I2C_ext);
								/* NUC1263 only: never let a finished port participate in another
								 * port's SI wait. A zero-byte register write starts CRC. */
								for (int i = 0; i < MAX_PORT; i++){
										uint8_t bit = (uint8_t)(1u << i);
										if (!(targets & bit)) continue;
										if (!crc_start_1263_one(i)){
												crc_io_fail |= bit;
										}
								}
								/* All CRC calculations run concurrently: wait once, not per slot. */
								for (int i = 0; i < 80; i++) CLK_SysTickDelay(50000);
								for (int i = 0; i < MAX_PORT; i++){
										uint8_t bit = (uint8_t)(1u << i);
										if (!(targets & bit) || (crc_io_fail & bit)) continue;
										for (int j = 0; j < 4; j++) I2C_RxData[i][j] = 0xFF;
										uint32_t *received = I2C_ReadMultiBytesOneReg_STOP(
										    (i < 4) ? bit : 0, (i == 4) ? 1 : 0,
										    I2C_PORT, port_boot_addr, 0xA4, I2C_RxData, 4);
										uint8_t read_failed = (g_I2C_i32ErrCode != 0 || received[i] != 4u);
										uint32_t stop_wait = I2C_TIMEOUT / 100u;
										while ((I2C_PORT[i]->CTL0 & I2C_CTL0_STO_Msk) && --stop_wait) {}
										if (read_failed || stop_wait == 0){
												crc_io_fail |= bit;
												I2C_Port_Recover(i);
										}
								}
						}
				}

				for (int i = 0; i < MAX_PORT; i++){
						if((i < 4 && (((0x1 << i) & I2C_num) != 0)) || ((i == 4) && ((0x1 & I2C_ext) != 0))){
								uint32_t result_crc32 = 0;
								result_crc32 += (I2C_RxData[i][3]) << 24; 
								result_crc32 += (I2C_RxData[i][2]) << 16;
								result_crc32 += (I2C_RxData[i][1]) << 8;  
								result_crc32 += (I2C_RxData[i][0]);
								if ((crc_io_fail & (uint8_t)(1u << i)) || result_crc32 != crc32){
										pu8Response[4 + i] = 0x1;
										light_ctrl -= (0x1 << (i * 3));
								}
								else{
										light_ctrl -= (0x4 << (i * 3));
								}
						}
				}
				
				pu8Response[3] = I2C_num;	
				pu8Response[2] = I2C_ext;
				aprom_timeout_skip_mask = 0;    /* verify is the end of the APROM burn */
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_GET_HUBVER){
				// Get Version
				pu8Response[3] = 0;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				for(int i = 0 ; i < MAX_PORT ; i++){
						pu8Response[4 + i] = 0;
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
						}
				}
				int ret = I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xE0, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, 1);
				pu8Response[3] = I2C_num;
				for (int i = 0 ; i < MAX_PORT ; i++){
						pu8Response[4 + i] = I2C_RxData[i][0];
				}
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_GET_FWBUILD){
				// Get LDROM FW 4-byte build date (relay ISPCMD_ISP_VER 0xA5 to the LDROM device).
				// I2C_RxData is pre-filled with 0xFF, so an old LDROM FW without this command
				// leaves the build date as 0xFFFFFFFF, which the tool displays as "unsupported".
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				for(int i = 0 ; i < MAX_PORT ; i++){
						if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
								I2C_num |= (0x01 << i);
						}
						else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
								I2C_ext = 1;
						}
				}
				I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xA5, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 4, 1);
				for (int i = 0 ; i < MAX_PORT ; i++){
						pu8Response[4 + i * 4] = I2C_RxData[i][0];
						pu8Response[5 + i * 4] = I2C_RxData[i][1];
						pu8Response[6 + i * 4] = I2C_RxData[i][2];
						pu8Response[7 + i * 4] = I2C_RxData[i][3];
				}
				pu8Response[3] = I2C_num;
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_GET_HUBBOOT){
				// Get Boot
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				check_boot();
				for (int i = 0 ; i < 4 ; i++){
						uint8_t has_boot = (port_boot_state[i] != 0xFF);
						// Accept any SPD5 hub, Nuvoton (0x0) or non-Nuvoton (0x2), so a
						// DIMM without a Nuvoton device is still reported as present and
						// the Tool can enable it for SPD read/write.
						uint8_t has_spd  = (port_spd_state[i] == 0x0) || (port_spd_state[i] == 0x2);
						if ((((0x1 << i) & u8Lcmd) != 0) && (has_boot || has_spd)){
								pu8Response[3] |= (0x01 << i);
								// Report the real jump-device boot state (APROM 0x0 / LDROM 0x1)
								// when a 0x70 device exists; otherwise report HUB_ONLY (0x2),
								// which allows SPD access but blocks APROM programming.
								pu8Response[4 + i] = has_boot ? port_boot_state[i] : BOOT_HUB_ONLY;
						}
				}	
				uint8_t has_boot_e = (port_boot_state[4] != 0xFF);
				uint8_t has_spd_e  = (port_spd_state[4] == 0x0) || (port_spd_state[4] == 0x2);
				if (((0x1 & u8Lext) != 0) && (has_boot_e || has_spd_e)){
						pu8Response[2] = 1;
						pu8Response[8] = has_boot_e ? port_boot_state[4] : BOOT_HUB_ONLY;
				}
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_JUMP_HUB){
				pu8Response[3] = 0;
				int ret = 0;
				spd_timeout_skip_mask = 0;
				aprom_timeout_skip_mask = 0;
				check_boot();
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				if (inpb(pu8Src) == 0x0){
						for(int i = 0 ; i < MAX_PORT ; i++){
								if (i != 4 && (u8Lcmd & (0x01 << i)) != 0x0 && port_boot_state[i] == 0x1){
										I2C_num |= (0x01 << i);
								}
								else if (i == 4 && u8Lext != 0x0 && port_boot_state[i] == 0x1){
										I2C_ext = 1;
								}
						}
						I2C_TxData[0] = inpb(pu8Src);
						ret = I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xE2, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
				}
				else if (inpb(pu8Src) == 0x1){
						uint8_t sel_addr[MAX_PORT];
						sel_run_target(u8Lcmd, u8Lext, sel_addr, &I2C_num, &I2C_ext);
						/* A/B test: perform the complete target-detect and jump sequence on one
						 * I2C port at a time. This isolates 400 kHz multi-port interaction while
						 * leaving APROM jump, erase, write, and checksum paths unchanged. */
						for (int i = 0; i < MAX_PORT; i++){
								uint8_t bit = (uint8_t)(1u << i);
								uint8_t one_num = (i < 4 && (I2C_num & bit)) ? bit : 0;
								uint8_t one_ext = (i == 4 && (I2C_ext & 0x01)) ? 1 : 0;
								if (one_num == 0 && one_ext == 0){
										continue;
								}

								I2C_RxData[i][0] = 0xFF;
								I2C_Read_Write(one_num, one_ext, sel_addr, 0x3,
														(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, 1);
								if ((i2c_last_fail & bit) || I2C_RxData[i][0] != 0xDA){
										continue;
								}

								I2C_TxData[0] = 0x4c;
								I2C_Read_Write(one_num, one_ext, sel_addr, 0x8,
														(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
								if (i2c_last_fail & bit){
										continue;
								}

								I2C_TxData[0] = 0x4a;
								I2C_Read_Write(one_num, one_ext, sel_addr, 0x8,
														(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
						
				}
				}
				
				for(int i = 0 ; i < 20; i++){
						CLK_SysTickDelay(50000);
				}
				/* Re-probe after the settle interval. The reply carries the observed boot
				 * state, not the pre-jump state cached by the first check_boot(). */
				check_boot();
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				for (int i = 0; i < MAX_PORT; i++){
						if (port_boot_state[i] != 0xFF){
								if (i < 4) pu8Response[3] |= (uint8_t)(1u << i);
								else pu8Response[2] |= 0x01;
						}
						pu8Response[4 + i] = port_boot_state[i];
				}
				(void)ret;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_READ_REG){
				pu8Response[3] = 0 ;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t sel_addr[MAX_PORT];
				sel_map_addr(u8Lcmd, u8Lext, sel_addr, &I2C_num, &I2C_ext);
				uint8_t reg = inpb(pu8Src);
				int ret = I2C_Read_Write(I2C_num, I2C_ext, sel_addr, reg, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, isNuvoton);
				pu8Response[3] = I2C_num;
				for (int i = 0 ; i < MAX_PORT ; i++){		
						pu8Response[4 + i] = I2C_RxData[i][0];
				}				
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_READ_INFO32){
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t offset = 0xFF;
				uint8_t i2c_t = 0;
				uint8_t sel_addr[MAX_PORT];
				sel_spd_target(u8Lcmd, u8Lext, sel_addr, &I2C_num, &I2C_ext);
				for (int i = 0 ; i < MAX_PORT ; i++){
						if ((i != 4 && (I2C_num & (0x01 << i)) != 0x0) || (i == 4 && I2C_ext != 0x0)){
								i2c_t = i;
								break;
						}
				}					
				uint8_t pagecnt = inpb(pu8Src);
				offset = inpb(pu8Src + 1);
				if (offset == 0x0){
						I2C_TxData[0] = pagecnt;
						I2C_Read_Write(I2C_num, I2C_ext, sel_addr, 0x0B, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
						CLK_SysTickDelay(30000);
				}
				uint8_t reg = offset * 32 + 0x80;
        I2C_Read_Write(I2C_num, I2C_ext, sel_addr, reg, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 32, isNuvoton);
        for (int j = 0; j < 32; j++){
            pu8Response[4 + j] = I2C_RxData[i2c_t][j];
        }	

				pu8Response[3] = I2C_num;
				pu8Response[2] = I2C_ext;
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_WRITE_INFO32){
				pu8Response[2] = 0;
				pu8Response[3] = 0;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t offset = 0xFF;
				uint8_t sel_addr[MAX_PORT];
				sel_spd_target(u8Lcmd, u8Lext, sel_addr, &I2C_num, &I2C_ext);
				
				uint8_t pagecnt = inpb(pu8Src);
				offset = inpb(pu8Src + 1);
				if (pagecnt == 0x0 && offset == 0x0){
						spd_timeout_skip_mask = 0;    /* begin a fresh SPD burn */
				}
				uint8_t selected_num = I2C_num;
				uint8_t selected_ext = I2C_ext;
				apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num, &I2C_ext);
										
				uint32_t light = 0x7FFF;
				if ((pagecnt == 0x0) && (offset == 0x0)){			
						for (int i = 0 ; i < MAX_PORT ; i++){
								if (((0x1 << i) & I2C_num) && (i < 4)){
										light -= (0x2 << (i * 3));
								}
								else if ((0x1 & I2C_ext) && (i == 4)){
										light -= (0x2 << (i * 3));
								}
						}
						gpio_led_ctrl(light);
				}
				
				if ((pagecnt == 0x0) && (offset == 0x0)){
						I2C_TxData[0] = 0x0;
						I2C_Read_Write(I2C_num, I2C_ext, sel_addr, 0x0C, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
						accumulate_i2c_timeouts(&spd_timeout_skip_mask);
						apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num, &I2C_ext);
						CLK_SysTickDelay(1000);   /* initial MR12 -> MR13 spacing (1 ms) */
						I2C_TxData[0] = 0x0;
						I2C_Read_Write(I2C_num, I2C_ext, sel_addr, 0x0D, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
						accumulate_i2c_timeouts(&spd_timeout_skip_mask);
						apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num, &I2C_ext);
						CLK_SysTickDelay(1000);   /* initial MR13 -> page-register spacing (1 ms) */
				}
				
				if (offset == 0x0){
						I2C_TxData[0] = pagecnt;
						I2C_Read_Write(I2C_num, I2C_ext, sel_addr, 0x0B, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
						accumulate_i2c_timeouts(&spd_timeout_skip_mask);
						apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num, &I2C_ext);
						CLK_SysTickDelay(6000);
				}
				
				uint8_t I2C_num_2 = 0;
				uint8_t I2C_ext_2 = 0;

				I2C_num_2 = I2C_num;
				I2C_ext_2 = I2C_ext;
				
				uint8_t reg = offset * 32 + 0x80;
				for (int j = 0; j < 16; j++){
						I2C_TxData[j] = inpb(pu8Src + 2 + j);
				}
				int ret = I2C_Read_Write(I2C_num_2, I2C_ext_2, sel_addr, reg, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 16, 0, isNuvoton);
				accumulate_i2c_timeouts(&spd_timeout_skip_mask);
				apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num_2, &I2C_ext_2);

				CLK_SysTickDelay(20000);
				
				for (int j = 0; j < 16; j++){
						I2C_TxData[j] = inpb(pu8Src + 18 + j);
				}
				int ret2 = I2C_Read_Write(I2C_num_2, I2C_ext_2, sel_addr, reg + 16, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 16, 0, isNuvoton);
				accumulate_i2c_timeouts(&spd_timeout_skip_mask);
				apply_timeout_skip(selected_num, selected_ext, spd_timeout_skip_mask, &I2C_num_2, &I2C_ext_2);
				if (pagecnt == 0x7 && offset == 0x3){
						/* Settle the final SPD write before replying: the next Tool
						 * command may reset the page or begin read-back verification. */
						CLK_SysTickDelay(50000);
						CLK_SysTickDelay(50000);
				}
				else {
						CLK_SysTickDelay(20000);   /* normal NVM block-write spacing */
				}
				
				light = 0x7FFF;
				if ((pagecnt == 0x7) && (offset == 0x3)){	
						for(int i = 0; i < MAX_PORT ; i++){
								if (i < 4 && port_boot_state[i] == 0x0 && (I2C_num & (0x1 << i))){
										light -= (0x4 << (i * 3)); // PASS ON
								}
								else if (i == 4 && port_boot_state[i] == 0x0 && (I2C_ext & 0x1)){
										light -= (0x4 << (i * 3)); // PASS ON
								}
						}
						gpio_led_ctrl(light);
			  }
				
				pu8Response[3] = selected_num;
				pu8Response[2] = selected_ext;
				if (pagecnt == 0x7 && offset == 0x3){
						spd_timeout_skip_mask = 0;    /* burn complete; do not retain state */
				}
				goto out;
		}
		else if((u8Lcmd & 0xF0) == CMD_WRITE_REG){
				pu8Response[2] = 0;	
				pu8Response[3] = 0 ;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t sel_addr[MAX_PORT];
				sel_map_addr(u8Lcmd, u8Lext, sel_addr, &I2C_num, &I2C_ext);
				uint8_t reg = inpb(pu8Src);
				I2C_TxData[0] = inpb(pu8Src + 1);
				uint8_t two_b = inpb(pu8Src + 2);
				I2C_TxData[1] = inpb(pu8Src + 3);
				if(two_b != 0){
						int ret = I2C_Read_Write(I2C_num, I2C_ext, sel_addr, reg, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 2, 0, isNuvoton);
				}
				else{
				    int ret = I2C_Read_Write(I2C_num, I2C_ext, sel_addr, reg, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
				}
				pu8Response[3] = I2C_num;			
				pu8Response[2] = I2C_ext;
				goto out;
		}

out:
    u16Lcksum = Checksum(pu8Buffer, u8len);
		pu8Response[1] = (uint8_t)((u16Lcksum >> 8) & 0xFF);  
		pu8Response[0] = (uint8_t)(u16Lcksum & 0xFF);
    return light_ctrl;
}

void check_boot(void){
		uint8_t res = 0;
		uint8_t addr_g[5] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF};
		for (int i = 0; i < MAX_PORT; i++){
				port_boot_state[i] = 0xFF;
			  port_spd_state[i] = 0xFF;
				port_is_1264[i] = 0;
				uint8_t already_find = 0;
				int ii = (i < 4) ? (0x1 << i) : 0;
				int iix = (i < 4) ? 0 : 1;

				for (uint8_t addr = 0x70; addr <= 0x77 && already_find == 0; addr++) {
						for (uint8_t retry = 0; retry < CHECK_RETRY; retry++) {
								uint8_t ret = i2c_address_acknowledged(i, addr);
								if (!ret){
										continue;   // I2C NACK -> Re-try Read
								}
								I2C_RxData[i][0] = 0xFF;
								addr_g[i] = addr;
								int ret3 = I2C_Read_Write(ii, iix, addr_g, 0x00, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 4, 1);
								if (i2c_last_fail & (uint8_t)(1u << i)){
										port_boot_state[i] = BOOT_SCAN_ERROR;
										continue;
								}
								if (I2C_RxData[i][0] == 0x52){
										port_boot_addr[i] = addr;
										port_boot_state[i] = 0x0; // APROM
										isNuvoton = 1;
										already_find = 1;
										break;   // got a definitive NVT local-device answer, stop retrying this addr
								}
						}
				}

				// [C] LDROM probe @0x70 (only if [B] above did not already find it).
				for (uint8_t addr = 0x70; addr <= 0x77 && already_find == 0; addr++) {
						for (uint8_t retry = 0; retry < CHECK_RETRY; retry++) {
								uint8_t ret = i2c_address_acknowledged(i, addr);
								if (!ret){
										continue;   // I2C NACK -> Re-try Read
								}
								I2C_RxData[i][0] = 0xFF;
								addr_g[i] = addr;
								int ret2 = I2C_Read_Write(ii, iix, addr_g, 0xE0, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, 1);
								if (i2c_last_fail & (uint8_t)(1u << i)){
										port_boot_state[i] = BOOT_SCAN_ERROR;
										continue;
								}
								if (I2C_RxData[i][0] == 0xB0 || I2C_RxData[i][0] == 0xB1 || I2C_RxData[i][0] == 0xB2 || I2C_RxData[i][0] == 0xB3){
										port_boot_addr[i] = addr;
										port_boot_state[i] = 0x1; // LDROM
										port_is_1264[i] = (I2C_RxData[i][0] == 0xB3) ? 1 : 0; // 0xB3=1264, 0xB1/0xB2=1263
										isNuvoton = 1;
										already_find = 1;
										break;   // got a definitive LDROM marker, stop retrying this addr
								}
						}
				}

				uint8_t spd_done = 0;
				for (uint8_t addr = 0x50; addr <= 0x57 && spd_done == 0; addr++) {
						for (uint8_t retry = 0; retry < CHECK_RETRY; retry++) {
								uint8_t ret = i2c_address_acknowledged(i, addr);
								if (!ret){
										continue;   // I2C NACK -> Re-try Read
								}
								I2C_RxData[i][0] = 0xFF;
								addr_g[i] = addr;
								int ret3 = I2C_Read_Write(ii, iix, addr_g, 0x00, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 4, 1);
								if (!(i2c_last_fail & (uint8_t)(1u << i)) && I2C_RxData[i][0] == 0x51){
										port_spd_addr[i] = addr;
										if (I2C_RxData[i][3] == 0xDA){
												port_spd_state[i] = 0x0;   // Nuvoton SPD Hub (#NUC1263, routable target)
												isNuvotonSPD = 1;
										}
										else {
												port_spd_state[i] = 0x2;   // non-Nuvoton SPD (not a target)
												isNuvotonSPD = 0;
										}
										spd_done = 1;   // SPD hub identified; stop SPD scan
										break;   // got a definitive 0x51 answer, stop retrying this addr
								}
						}
				}
		}
}

void check_boot_ldrom(void){  // assume both APROM & LDROM available
		uint8_t res = 0;
		uint8_t addr_g[5] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF};
		for (int i = 0; i < MAX_PORT; i++){
				port_boot_state[i] = 0xFF;
				port_is_1264[i] = 0;
				uint8_t already_find = 0;
				for (uint8_t addr = 0x70; addr <= 0x73 && already_find == 0; addr++) {
						int ii = (i < 4) ? (0x1 << i) : 0;
						int iix = (i < 4) ? 0 : 1;
						uint8_t ret = i2c_address_acknowledged(i, addr);
						if (ret){
								I2C_RxData[i][0] = 0xFF;
								addr_g[i] = addr;
								int ret2 = I2C_Read_Write(ii, iix, addr_g, 0xE0, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, 1);
								if (I2C_RxData[i][0] == 0xB0 || I2C_RxData[i][0] == 0xB1 || I2C_RxData[i][0] == 0xB2 || I2C_RxData[i][0] == 0xB3){
										port_boot_addr[i] = addr;
										port_boot_state[i] = 0x1; // LDROM
										port_is_1264[i] = (I2C_RxData[i][0] == 0xB3) ? 1 : 0; // 0xB3=1264, 0xB1/0xB2=1263
										isNuvoton = 1;
										already_find = 1;
								}	
						}	
				}
		}
}

int offline_operation(int port, int cmd){
		uint8_t TxData[64] = {0xFF};
		uint8_t RxData[64] = {0xFF};
		uint32_t data[64] = {0xFF};
		char str_buffer[72] = {0};
		uint32_t bin_len = 0;
		uint32_t bin_written = 0;
		uint32_t bin_crc32 = 0;
		uint32_t dcount = 0;
		uint16_t verify = 0;
		uint16_t u16Lcksum = 0;
		int ret = 0; 
		
		gpio_led_ctrl(0x7FFF); // ALL OFF
		I2C_Cmd_Begin();
		/* A newly selected standalone offline operation abandons any interrupted
		 * online burn. Offline wr_fail/wr_cnt are local and already start fresh. */
		clear_burn_timeout_masks();
		
		int lcd_order = 0;
		/* cmd 2 (bin info) and cmd 7 (I2C clock) do not use the I2C bus: skip the scan. */
		if (cmd != 2 && cmd != 7){
				check_boot();
		}
		
		uint8_t I2C_num_base = 0;
		uint8_t I2C_ext_base = 0;
		if (port == 1){
				I2C_ext_base = 0x1;
		}
		else if (port - 1 < MAX_PORT){
				I2C_num_base = (0x1 << (port - 2));
		}
		else if (port >= MAX_PORT + 1){  // ALL
				I2C_num_base = 0xF;
				I2C_ext_base = 0x1;
		}
		
		if (cmd == 1){
				// check offline data exist
				ssd1306_Fill(Black);
				SYS_UnlockReg();
				FMC_Open(); 
				FMC_ENABLE_AP_UPDATE();
			
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				g_u32DataFlashAddr += 0x400;
				FMC_Read_User(g_u32DataFlashAddr, &bin_len);
				g_u32DataFlashAddr += 4;
				FMC_Read_User(g_u32DataFlashAddr, &bin_crc32);
				g_u32DataFlashAddr += 4;
			
				bin_written = 0;
				if (bin_len == 0 || bin_len == 0xFFFFFFFF){
						sprintf(str_buffer,  "No Bin in Flash");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
					
						FMC_DISABLE_AP_UPDATE(); 
						FMC_Close(); 
						SYS_LockReg();
						return 0;
				}
				
				// [Gate 0] Validate the offline data BEFORE touching any DIMM: bin length inside
				// Data Flash and stored CRC32 matches the stored bin. SPD is optional: a blank SPD
				// (offline data holds APROM only) just skips the SPD stage after the APROM program.
				// An interrupted/corrupted Tool write would otherwise erase the DIMM APROM
				// and then fail verify, leaving the DIMM without a valid image.
				uint8_t spd_present = 0;
				{
						const char *gate0_err = NULL;
						uint32_t spd_word = 0xFFFFFFFF;
						FMC_Read_User(g_u32DataFlashAddr - DF_BIN_BODY_OFFSET, &spd_word);
						spd_present = (spd_word != 0xFFFFFFFF);
						if (g_u32DataFlashSize < DF_BIN_BODY_OFFSET ||
								bin_len > g_u32DataFlashSize - DF_BIN_BODY_OFFSET ||
								bin_len != OFFLINE_APROM_MAX_SIZE){
								gate0_err = "Bin length invalid";
						}
						else if (df_crc32(g_u32DataFlashAddr, bin_len) != bin_crc32){
								gate0_err = "Bin CRC32 error";
						}
						if (gate0_err != NULL){
								ssd1306_Fill(Black);
								sprintf(str_buffer,  "Offline data invalid");
								ssd1306_SetCursor(2, 0);
								ssd1306_WriteString(str_buffer, Font_6x8, White);
								sprintf(str_buffer,  "%s", gate0_err);
								ssd1306_SetCursor(2, 0 + 8 * 2);
								ssd1306_WriteString(str_buffer, Font_6x8, White);
								sprintf(str_buffer,  "Input to continue...");
								ssd1306_SetCursor(2, 0 + 8 * 4);
								ssd1306_WriteString(str_buffer, Font_6x8, White);
								ssd1306_UpdateScreen();
								FMC_DISABLE_AP_UPDATE();
								FMC_Close();
								SYS_LockReg();
								return 0;
						}
				}
				
				// [Gate 1] Validate the stored APROM magic (bin offset 0xFFF0) BEFORE
				// any jump to LDROM. g_u32DataFlashAddr now points at the bin body
				// start (DataFlash base + 0x400 SPD + 8-byte len/crc header). A bin
				// that is too short, or whose magic is neither NUC1263 nor NUC1264,
				// is not a valid image -> refuse without even jumping to LDROM.
				uint32_t aprom_magic = 0xFFFFFFFF;
				int magic_is_1264 = -1;   // -1 = invalid, 1 = NUC1264, 0 = NUC1263
				if (bin_len >= (APROM_MAGIC_OFFSET + 4)){
						FMC_Read_User(g_u32DataFlashAddr + APROM_MAGIC_OFFSET, &aprom_magic);
						if (aprom_magic == APROM_MAGIC_NUC1264){
								magic_is_1264 = 1;
						}
						else if (aprom_magic == APROM_MAGIC_NUC1263){
								magic_is_1264 = 0;
						}
				}
				if (magic_is_1264 < 0){
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "Invalid APROM image");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "magic 0xFFF0 bad");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 4);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				
				check_boot();
				
				// Selected ports seen right before the jump: every one of them gets a PASS/FAIL LED
				// at the end of this flow (a port that cannot be brought to LDROM/APROM shows FAIL).
				uint8_t present0 = sel_present_mask(I2C_num_base, I2C_ext_base);
				
				// Enter LDROM one selected port at a time, matching online CMD_JUMP_HUB.
				// The complete selected set must be Nuvoton-capable and reach LDROM before
				// Offline erases any APROM; do not continue with a partially-jumped set.
				uint8_t expected_mask = port_mask(I2C_num_base, I2C_ext_base);
				uint8_t ldrom_mask = 0;
				for (int i = 0; i < MAX_PORT; i++){
						if (port_boot_state[i] == 0x1){
								ldrom_mask |= (uint8_t)(1u << i);
						}
				}
				ldrom_mask &= expected_mask;
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t jmp_addr[MAX_PORT];
				sel_run_target(I2C_num_base, I2C_ext_base, jmp_addr, &I2C_num, &I2C_ext);
				uint8_t target_mask = (uint8_t)(port_mask(I2C_num, I2C_ext) | ldrom_mask);
				uint8_t I2C_num_2 = 0;
				uint8_t I2C_ext_2 = 0;
				// Selected slots that are empty or not a Nuvoton DIMM are skipped (not an error);
				// only if no selected slot is usable is the whole operation refused.
				uint8_t skip_mask = (uint8_t)(expected_mask & ~target_mask);
				uint8_t jump_fail = 0;
				if (target_mask == 0){
						led_show_result(0, present0);
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "No Nuvoton DIMM");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "to program");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 4);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				// Narrow the working set to the usable slots; skipped slots stay dark.
				expected_mask = target_mask;
				I2C_num_base &= (uint8_t)(target_mask & 0x0F);
				I2C_ext_base &= (uint8_t)((target_mask & 0x10) ? 1 : 0);
				present0 &= target_mask;
				for (int i = 0; i < MAX_PORT; i++){
						uint8_t bit = (uint8_t)(1u << i);
						if ((ldrom_mask & bit) && (expected_mask & bit)){
								if (i < 4) I2C_num_2 |= bit;
								else I2C_ext_2 = 1;
								continue;
						}
						uint8_t one_num = (i < 4 && (I2C_num & bit)) ? bit : 0;
						uint8_t one_ext = (i == 4 && (I2C_ext & 0x01)) ? 1 : 0;
						if (one_num == 0 && one_ext == 0){
								continue;
						}

						I2C_RxData[i][0] = 0xFF;
						I2C_Read_Write(one_num, one_ext, jmp_addr, 0x3,
												(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, 1);
						if ((i2c_last_fail & bit) || I2C_RxData[i][0] != 0xDA){
								jump_fail |= bit;
								continue;
						}

						I2C_TxData[0] = 0x4C;
						I2C_Read_Write(one_num, one_ext, jmp_addr, 0x8,
												(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
						if (i2c_last_fail & bit){
								jump_fail |= bit;
								continue;
						}

						I2C_TxData[0] = 0x4A;
						I2C_Read_Write(one_num, one_ext, jmp_addr, 0x8,
												(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
						if (i2c_last_fail & bit){
								jump_fail |= bit;
								continue;
						}
						if (i < 4) I2C_num_2 |= bit;
						else I2C_ext_2 = 1;
				}
				if (jump_fail){
						led_show_result(0, present0);
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}

				uint8_t all_ldrom = 0;
				for (uint32_t wait_ms = 0; wait_ms < 30000; wait_ms += 500){
						for (int i = 0; i < 10; i++) CLK_SysTickDelay(50000);
						check_boot();
						I2C_num_2 = 0;
						I2C_ext_2 = 0;
						for (int i = 0; i < MAX_PORT; i++){
								if (port_boot_state[i] == 0x1){
										if (i < 4) I2C_num_2 |= (uint8_t)(1u << i);
										else I2C_ext_2 = 1;
								}
						}
						I2C_num_2 &= I2C_num_base;
						I2C_ext_2 &= I2C_ext_base;
						if (port_mask(I2C_num_2, I2C_ext_2) == expected_mask){
								all_ldrom = 1;
								break;
						}
				}
				if (!all_ldrom){
						led_show_result(0, present0);
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				if (I2C_num_2 != 0 || I2C_ext_2 != 0){
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jumped");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
				}
				else {
						led_show_result(0, present0);   // no port reached LDROM: FAIL on every selected port
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				ssd1306_UpdateScreen();
				// write APROM				
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				g_u32DataFlashAddr += 0x400;
				FMC_Read_User(g_u32DataFlashAddr, &bin_len);
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Start Erase ...");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				I2C_num = 0;
				I2C_ext = 0;
				for (int i = 0 ; i < MAX_PORT ; i++){
						if ((port_boot_state[i] == 0x1) && (i < 4)){
								I2C_num += (0x1 << i);
						}
						else if ((port_boot_state[i] == 0x1) && (i == 4)){
								I2C_ext = 0x1;
						}
				}
				I2C_num = I2C_num & I2C_num_base;
				I2C_ext = I2C_ext & I2C_ext_base;
				// [Gate 2] The chip type is now known from LDROM (check_boot set
				// port_is_1264). Every selected port that jumped to LDROM must match
				// the stored bin's magic type; otherwise erasing/programming with the
				// wrong page size would corrupt the device. Ports of the other type are NOT
				// erased/programmed: they are skipped and sent back to their untouched APROM,
				// the remaining matching ports continue. Only if none match is the run refused.
				uint8_t type_skip = 0;
				for (int i = 0 ; i < MAX_PORT ; i++){
						if (port_boot_state[i] != 0x1){
								continue;
						}
						if ((i < 4) && !((I2C_num_base >> i) & 0x1)){
								continue;
						}
						if ((i == 4) && !(I2C_ext_base & 0x1)){
								continue;
						}
						if (port_is_1264[i] != magic_is_1264){
								type_skip |= (uint8_t)(1u << i);
						}
				}
				if (type_skip){
						I2C_TxData[0] = 0x0;
						I2C_Read_Write((uint8_t)(type_skip & 0x0F), (type_skip & 0x10) ? 1 : 0, port_boot_addr, 0xE2,
												(uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);
						skip_mask |= type_skip;
						expected_mask &= (uint8_t)~type_skip;
						I2C_num_base &= (uint8_t)~(type_skip & 0x0F);
						if (type_skip & 0x10) I2C_ext_base = 0;
						present0 &= (uint8_t)~type_skip;
						I2C_num &= I2C_num_base;
						I2C_ext &= I2C_ext_base;
				}
				if (expected_mask == 0){
						led_show_result(0, (uint8_t)(skip_mask & 0x1F));
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "APROM type mismatch");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  magic_is_1264 ? "bin=NUC1264" : "bin=NUC1263");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 4);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				// NUC1264 flash page = 512 bytes, NUC1263 = 2048 bytes. Pick the page
				// size from the (now matched) image type and round the page count up.
				uint32_t erase_page = magic_is_1264 ? 512 : 2048;
				uint32_t erase_pcount = (bin_len + erase_page - 1) / erase_page;
				uint8_t temp[7] = {6, 200, 0, 0, 0, 0, 0};
				temp[1] = erase_pcount & 0xFF;
				temp[2] = (erase_pcount >> 8 ) & 0xFF;
				memcpy(I2C_TxData, temp, 7);
				I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0x80, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 7, 0, 1);

				g_u32DataFlashAddr += 8;
				
				for(int i = 0 ; i < 20; i++){
						CLK_SysTickDelay(50000);
				}	

				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Erase Done.");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "Start Program ...");
				ssd1306_SetCursor(2, 8 * 2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				bin_written = 0;
				
				int progress = 0;
				while (bin_written < bin_len){
						dcount = (16 < bin_len - bin_written)? 16: bin_len - bin_written;
						FMC_Proc(FMC_ISPCMD_READ, g_u32DataFlashAddr + bin_written, g_u32DataFlashAddr + bin_written + dcount, data);
						I2C_TxData[0] = dcount + 5;
						I2C_TxData[1] = dcount;
						I2C_num = 0;
						memcpy(&I2C_TxData[2], &bin_written, 4);
						memcpy(&I2C_TxData[6], data, dcount);
						for (int i = 0 ; i < MAX_PORT ; i++){
								if ((port_boot_state[i] == 0x1) && (i < 4)){
										I2C_num += (0x1 << i);
								}
								else if ((port_boot_state[i] == 0x1) && (i == 4)){
										I2C_ext = 0x1;
								}
						}
						I2C_num = I2C_num & I2C_num_base;
						I2C_ext = I2C_ext & I2C_ext_base;
						
						uint32_t light = 0x7FFF;
						for (int i = 0 ; i < MAX_PORT ; i++){
								if (((0x1 << i) & I2C_num) && (i < 4)){
										light -= (0x2 << (i * 3));
								}
								else if ((0x1 & I2C_ext) && (i == 4)){
										light -= (0x2 << (i * 3));
								}
						}
						gpio_led_ctrl(light);
						
						I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0x81, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, dcount + 6, 0, 1);
						bin_written += dcount;
						if (bin_written >= bin_len * progress / 10){
								sprintf(str_buffer,  "Progress: %d %%", progress * 10);
								ssd1306_SetCursor(2, 8 * 4);
								ssd1306_WriteString(str_buffer, Font_6x8, White);
								ssd1306_UpdateScreen();
								progress ++;
						}
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Program Done.");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "Start Verify ...");
				ssd1306_SetCursor(2, 0 + 8 * 2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				for(int i = 0 ; i < 20; i++){
						CLK_SysTickDelay(50000);
				}	
				
				bin_written = 0;
				progress = 0;
				
				verify = 0;

				I2C_num = 0;
				I2C_ext = 0;
				for(int i = 0 ; i < MAX_PORT ; i++){											
						if ((port_boot_state[i] == 0x1) && (i < 4)){
								I2C_num += (0x1 << i);
						}
						else if ((port_boot_state[i] == 0x1) && (i == 4)){
								I2C_ext = 0x1;
						}
						for(int j = 0; j < 4; j++){
								I2C_RxData[i][j] = 0;
						}
				}
				
				I2C_num = I2C_num & I2C_num_base;
				I2C_ext = I2C_ext & I2C_ext_base;
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Verifying .");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				I2C_WriteMultiBytesOneReg_2(I2C_num, I2C_ext, I2C_PORT, port_boot_addr, 0xA4, I2C_TxData, 0);
				for(int i = 0 ; i < 40; i++){
						CLK_SysTickDelay(50000);
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Verifying ..");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				{
						uint8_t use_1264 = 0;
						for (int i = 0; i < MAX_PORT; i++){
								if (((i < 4 && (((0x1 << i) & I2C_num) != 0)) || ((i == 4) && ((0x1 & I2C_ext) != 0))) && port_is_1264[i]){
										use_1264 = 1;
										break;
								}
						}
						if (use_1264){
								I2C_Read_Write(I2C_num, I2C_ext, port_boot_addr, 0xA4, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 16, 1);
						}
						else{
								I2C_ReadMultiBytesOneReg_STOP(I2C_num, I2C_ext, I2C_PORT, port_boot_addr, 0xA4, I2C_RxData, 4);
						}
				}
				for (int i = 0; i < MAX_PORT; i++){
						if((i < 4 && (((0x1 << i) & I2C_num) != 0)) || ((i == 4) && ((0x1 & I2C_ext) != 0))){
								uint32_t result_crc32 = 0;
								result_crc32 += (I2C_RxData[i][3]) << 24; 
								result_crc32 += (I2C_RxData[i][2]) << 16;
								result_crc32 += (I2C_RxData[i][1]) << 8;  
								result_crc32 += (I2C_RxData[i][0]);
								if (result_crc32 != bin_crc32){
										verify |= (0x1 << i);						
								}
						}
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Verifying ...");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				// LED: only the ports that were just programmed get PASS/FAIL (APROM verify result);
				// a selected port that never reached LDROM, or whose CRC32 differs, shows FAIL.
				uint32_t light = 0x7FFF;
				{
						uint8_t prog_mask = port_mask(I2C_num, I2C_ext);
						uint8_t ver_fail = (uint8_t)(verify & 0x1F);
						led_show_result((uint8_t)(prog_mask & ~ver_fail), (uint8_t)((present0 & ~prog_mask) | ver_fail));
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "Verify Done: %d", verify);
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				if (verify == 0) {
						sprintf(str_buffer,  "continue...");
				} else {
						sprintf(str_buffer,  "Input to continue...");
				}
				ssd1306_SetCursor(2, 0 + 8 * 2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				
				ssd1306_UpdateScreen();

				if (verify != 0) {
						FMC_DISABLE_AP_UPDATE(); 
						FMC_Close(); 
						SYS_LockReg();
						return 0;
				}	

				uint8_t programmed_mask = port_mask(I2C_num, I2C_ext);
				I2C_num_2 = I2C_num;
				I2C_ext_2 = I2C_ext;
				I2C_TxData[0] = 0x0;
				ret = I2C_Read_Write(I2C_num_2, I2C_ext_2, port_boot_addr, 0xE2, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);

				// Poll up to 30 s, as Online does. A NUC1263 may return only through its
				// Nuvoton SPD5 hub @0x50, so that indication also counts as APROM-ready.
				uint8_t aprom_ready_mask = 0;
				for (uint32_t wait_ms = 0; wait_ms < 30000; wait_ms += 500){
						for (int i = 0; i < 10; i++) CLK_SysTickDelay(50000);
						check_boot();
						aprom_ready_mask = 0;
						for (int i = 0; i < MAX_PORT; i++){
								if (port_boot_state[i] == 0x0 ||
											(port_boot_state[i] != 0x1 && port_spd_state[i] == 0x0)){
										aprom_ready_mask |= (uint8_t)(1u << i);
								}
						}
						aprom_ready_mask &= programmed_mask;
						if (aprom_ready_mask == programmed_mask) break;
				}
				I2C_num_2 = aprom_ready_mask & 0x0F;
				I2C_ext_2 = (aprom_ready_mask & 0x10) ? 1 : 0;
				if (programmed_mask == 0 || aprom_ready_mask != programmed_mask){
						led_show_result(0, present0);
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				if (I2C_num_2 != 0 || I2C_ext_2 != 0){
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jumped");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
				}
				else {
						led_show_result(0, present0);   // APROM is programmed but no port came back: SPD not written -> FAIL
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				ssd1306_UpdateScreen();
				
				// APROM-only offline data (no SPD stored): the DIMM is already back in APROM, so
				// finish here. Ports that came back show PASS (APROM verified), the rest FAIL.
				if (!spd_present){
						uint8_t back_mask = port_mask(I2C_num_2, I2C_ext_2);
						led_show_result(back_mask, (uint8_t)(present0 & ~back_mask));
						ssd1306_Fill(Black);
						char wrote_list[40];
						char skip_list[40];
						slot_list(wrote_list, sizeof(wrote_list), back_mask);
						slot_list(skip_list, sizeof(skip_list), skip_mask);
						sprintf(str_buffer,  (present0 & ~back_mask) ? "APROM done, jump FAIL" : "APROM Verify PASS");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "No SPD, write skipped");
						ssd1306_SetCursor(2, 8 * 1);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Wrote SLOT:%s", wrote_list);
						ssd1306_SetCursor(2, 8 * 3);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						int a_row = 4;
						if (skip_mask){
								sprintf(str_buffer,  "Skip SLOT:%s", skip_list);
								ssd1306_SetCursor(2, 8 * a_row);
								ssd1306_WriteString(str_buffer, Font_6x8, White);
								a_row++;
						}
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 8 * (a_row + 1));
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				// The DIMM has just rebooted from the new APROM: its ISP address (0x70) answers before its
				// SPD hub (0x50) is ready. Wait (max 5 s) until every programmed port shows its SPD hub, then
				// refresh the port states so the SPD stage below targets the hub address, as SPD-only does.
				for (uint32_t wait_ms = 0; wait_ms < 5000; wait_ms += 500){
						for (int i = 0; i < 10; i++) CLK_SysTickDelay(50000);
						check_boot();
						uint8_t hub_mask = 0;
						for (int i = 0; i < MAX_PORT; i++){
								if (port_spd_state[i] == 0x0 || port_spd_state[i] == 0x2){
										hub_mask |= (uint8_t)(1u << i);
								}
						}
						if ((hub_mask & programmed_mask) == programmed_mask) break;
				}
				// write SPD
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				bin_written = 0x0;
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "SPD Writing...");
				ssd1306_SetCursor(2, 0 + 8 * 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
	
				uint8_t spd_addr[MAX_PORT];
				I2C_num = 0;
				I2C_ext = 0;
				sel_spd_target(I2C_num_base, I2C_ext_base, spd_addr, &I2C_num, &I2C_ext);
				
				char no_spd_list[40] = {0};
				uint8_t no_spd_cnt = 0;
				uint8_t no_spd_mask = 0;
				uint8_t has_spd_mask = 0;
				for (int i = 0 ; i < MAX_PORT ; i++){
						uint8_t selected = (i != 4) ? ((I2C_num_base & (0x1 << i)) != 0) : (I2C_ext_base != 0);
						uint8_t has_spd  = (port_spd_state[i] == 0x0) || (port_spd_state[i] == 0x2);
						if (has_spd){
								has_spd_mask |= (uint8_t)(0x1 << i);
						}
						if (selected && !has_spd){
								no_spd_mask |= (uint8_t)(0x1 << i);
								no_spd_cnt++;
						}
				}
				slot_list(no_spd_list, sizeof(no_spd_list), no_spd_mask);
				
				uint8_t wr_fail = 0;   // ports that stopped answering (SPD_DEAD_LIMIT failed transfers in a row): not written again, reported FAIL
				uint8_t wr_cnt[MAX_PORT] = {0};
				light = 0x7FFF;
				for (int i = 0 ; i < MAX_PORT ; i++){
						if (((0x1 << i) & I2C_num) && (i < 4)){
								light -= (0x2 << (i * 3));
						}
						else if ((0x1 & I2C_ext) && (i == 4)){
								light -= (0x2 << (i * 3));
						}
				}
				gpio_led_ctrl(light);
				
				CLK_SysTickDelay(500);
				
				unsigned int offset = 0;
				while (bin_written < 1024){
						dcount = (32 < 1024 - bin_written)? 32: 1024 - bin_written;
						FMC_Proc(FMC_ISPCMD_READ, g_u32DataFlashAddr + bin_written, g_u32DataFlashAddr + bin_written + dcount, data);
						
						CLK_SysTickDelay(3000);
					
						if (offset % 4 == 0x0){
								I2C_TxData[0] = offset / 4;
								spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, 0x0B, 1);
								CLK_SysTickDelay(10000);
						}
						
						if (offset == 0x0){
								uint8_t active_mask = (uint8_t)(port_mask(I2C_num, I2C_ext) & ~wr_fail);
								(void)spd_clear_write_protect((uint8_t)(active_mask & 0x0F),
								                                         (uint8_t)((active_mask >> 4) & 0x01), spd_addr);
						}

						uint8_t oo = (offset % 4);
						uint8_t reg = oo * 32 + 0x80;

						for (int j = 0; j < 4; j++){
						    I2C_TxData[4 * j] = (uint8_t)(data[j] & 0xFF);
						    I2C_TxData[4 * j + 1] = (uint8_t)((data[j] >> 8) & 0xFF);
						    I2C_TxData[4 * j + 2] = (uint8_t)((data[j] >> 16) & 0xFF);
						    I2C_TxData[4 * j + 3] = (uint8_t)((data[j] >> 24) & 0xFF);
						}
						spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, reg, 16);
						
						CLK_SysTickDelay(20000);
						
						for (int j = 0; j < 4; j++){
						    I2C_TxData[4 * j] = (uint8_t)(data[j + 4] & 0xFF);
						    I2C_TxData[4 * j + 1] = (uint8_t)((data[j + 4] >> 8) & 0xFF);
						    I2C_TxData[4 * j + 2] = (uint8_t)((data[j + 4] >> 16) & 0xFF);
						    I2C_TxData[4 * j + 3] = (uint8_t)((data[j + 4] >> 24) & 0xFF);
						}
						spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, reg + 16, 16);
						
						CLK_SysTickDelay(40000);   // online spaces blocks by >= 35 ms (20 ms + USB round trip)
						
						bin_written += dcount;
						offset ++;
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "SPD Verifying...");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				// PASS only when the block writes were accepted AND the SPD read back from the
				// DIMM equals the Data Flash image; anything else (refused write, mismatch,
				// no SPD hub, port lost after the jump) shows FAIL.
				uint8_t spd_fail = spd_verify_and_light(present0, (uint8_t)(port_mask(I2C_num, I2C_ext) & has_spd_mask), wr_fail, spd_addr, g_u32DataFlashAddr);
				char fail_list[40];
				slot_list(fail_list, sizeof(fail_list), (uint8_t)(spd_fail & ~no_spd_mask));
				char wrote_list[40];
				char skip_list[40];
				slot_list(wrote_list, sizeof(wrote_list), (uint8_t)(programmed_mask & ~spd_fail));
				slot_list(skip_list, sizeof(skip_list), skip_mask);
				
				ssd1306_Fill(Black);
				int row = 0;
				sprintf(str_buffer,  spd_fail ? "SPD Write FAIL" : "SPD Verify PASS");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				row += 1;
				sprintf(str_buffer,  "Wrote SLOT:%s", wrote_list);
				ssd1306_SetCursor(2, 8 * row);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				row += 1;
				if (skip_mask){
						sprintf(str_buffer,  "Skip SLOT:%s", skip_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				if (fail_list[0] != 0){
						sprintf(str_buffer,  "FAIL SLOT:%s", fail_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				if (no_spd_cnt > 0){
						sprintf(str_buffer,  "No SPD Hub SLOT:%s", no_spd_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				sprintf(str_buffer,  "Input to continue...");
				ssd1306_SetCursor(2, 8 * row);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
		}
		else if (cmd == 7) {  // I2C clock setting (volatile); port (target_i2c) selects the clock: 1=100k 2=200k 3=400k
				static const uint32_t clk_list[3] = {100000, 200000, 400000};
				uint32_t next_clk = (port >= 1 && port <= 3) ? clk_list[port - 1] : I2C_CLK_DEFAULT;
				Apply_I2C_Clock(next_clk);
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "I2C CLOCK set to");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "%d kHz", (int)(next_clk / 1000));
				ssd1306_SetCursor(2, 0 + 8 * 2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "Input to continue...");
				ssd1306_SetCursor(2, 0 + 8 * 4);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
		}
		else if (cmd == 2) {  // bin information
				ssd1306_Fill(Black);
				SYS_UnlockReg();
				FMC_Open(); 
				FMC_ENABLE_AP_UPDATE();
			
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				g_u32DataFlashAddr += 0x400;
			
				FMC_Read_User(g_u32DataFlashAddr, &bin_len);
				g_u32DataFlashAddr += 4;
			
				FMC_Read_User(g_u32DataFlashAddr, &bin_crc32);
				g_u32DataFlashAddr += 4;
			
				bin_written = 0;
				if (bin_len == 0 || bin_len == 0xFFFFFFFF || g_u32DataFlashSize < DF_BIN_BODY_OFFSET || bin_len > g_u32DataFlashSize - DF_BIN_BODY_OFFSET){
						sprintf(str_buffer,  "No Bin in Flash");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
					
						FMC_DISABLE_AP_UPDATE(); 
						FMC_Close(); 
						SYS_LockReg();
						return 0;
				}
				
				while (bin_written < bin_len){
						dcount = (32 < bin_len - bin_written)? 32: bin_len - bin_written;
						FMC_Proc(FMC_ISPCMD_READ, g_u32DataFlashAddr + bin_written, g_u32DataFlashAddr + bin_written + dcount, data);
						memcpy(&TxData[0], data, dcount);
						u16Lcksum += Checksum(TxData, dcount);
						bin_written += dcount;
				}
				
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
				
				if (bin_len > 1024 && bin_len % 1024 == 0){
						sprintf(str_buffer,  "File Size: %d KB", (bin_len / 1024));
				}
				else if (bin_len > 1024 ){
						sprintf(str_buffer,  "File Size: %d KB % d B", (bin_len / 1024), (bin_len % 1024));
				}
				else {
						sprintf(str_buffer,  "File Size: %d B", bin_len);
				}
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "Checksum: 0x%04X", u16Lcksum & 0xFFFF);
				ssd1306_SetCursor(2, 0 + 8 * 2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "CRC32: 0x%08X", bin_crc32);
				ssd1306_SetCursor(2, 0 + 8 * 4);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				sprintf(str_buffer,  "Input to continue...");
				ssd1306_SetCursor(2, 0 + 8 * 6);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
		} 
		else if (cmd == 3) {  // spd information
				if (view_mode == 0){ 
						view_mode = 1;
				}
				else {
						return 0; 
				}
				uint8_t ii = (port == 1) ? 4 : port - 2;
				uint8_t spd_num = 0, spd_ext = 0;
				uint8_t spd_addr[MAX_PORT];
				sel_spd_target(I2C_num_base, I2C_ext_base, spd_addr, &spd_num, &spd_ext);
				if (port_spd_state[ii] == 0x0 || port_spd_state[ii] == 0x2){	
						for (int pagecnt = 0; pagecnt < 8; pagecnt++){
								I2C_TxData[0] = pagecnt;
								I2C_Read_Write(spd_num, spd_ext, spd_addr, 0x0B, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, isNuvoton);
								CLK_SysTickDelay(6000);
								for (int offset = 0; offset < 4; offset++){
										uint8_t reg = offset * 32 + 0x80;
										for (int j = 0; j < 32; j++){
												I2C_Read_Write(spd_num, spd_ext, spd_addr, reg + j, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, isNuvoton);
												st[pagecnt * 128 + offset * 32 + j] = I2C_RxData[ii][0];
										}
								}
						}		
						ssd1306_Fill(Black);
						ssd1306_SetCursor(2, 0);
						char str_buffer[64] = {0};
						int ord = (view_mode - 1) * 32;
						sprintf(str_buffer,  "View Mode: block %2d", (view_mode - 1)/2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						for (int i = 0; i < 5; i ++){
								ssd1306_SetCursor(2, 16 + i * 8);
								if (i != 4) sprintf(str_buffer, "%02X %02X %02X %02X %02X %02X %02X",st[ord],st[ord+1],st[ord+2],st[ord+3],st[ord+4],st[ord+5],st[ord+6]);
								else sprintf(str_buffer, "%02X %02X %02X %02X <- %02X ->",st[ord],st[ord+1],st[ord+2],st[ord+3], view_mode - 1);
								ord += 7;
								ssd1306_WriteString(str_buffer, Font_6x8, White);
						}
						ssd1306_UpdateScreen();
				}
				else {
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "SLOT info not find!");
						ssd1306_SetCursor(2, 8);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 3);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						return 0;
				}
				return 1;
		} 
		else if (cmd == 4) {  // spd information			
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "DIMM Info: SLOT %d", port - 1);
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				uint8_t ii = (port == 1) ? 4 : port - 2;
				// DIMM-info registers (21..25) live on the Nuvoton device: the 0x70
				// lighting/ISP device when present, otherwise the Nuvoton SPD5 hub @0x50
				// (NUC1263). Route via sel_map_addr, mirroring the online CMD_READ_REG
				// path, and accept the port when either device is present.
				uint8_t info_num = 0, info_ext = 0;
				uint8_t info_addr[MAX_PORT];
				sel_map_addr(I2C_num_base, I2C_ext_base, info_addr, &info_num, &info_ext);
				if (port_boot_state[ii] == 0x0 || port_spd_state[ii] == 0x0){	
						const char *word;
						for (int i = 0; i < 5; i++){
								I2C_RxData[ii][0] = 0xFF;
								int ret = I2C_Read_Write(info_num, info_ext, info_addr, i + 21, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 0, 1, isNuvoton);
								if (ret != -1){
										switch (i) {
											case 0: word = "CUSTOMER ID:"; break;
											case 1: word = "CHIP ID:    "; break;
											case 2: word = "LED ID:     "; break;
											case 3: word = "PROJECT ID: "; break;
											case 4: word = "FT ID:      "; break;
										}
										sprintf(str_buffer,  "%s 0x%02X", word, I2C_RxData[ii][0]);
										ssd1306_SetCursor(2, 8 + i * 8);
										ssd1306_WriteString(str_buffer, Font_6x8, White);
								}			
						}
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 8 + 5 * 8);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
				}
				else {
						sprintf(str_buffer,  "SLOT info not find!");
						ssd1306_SetCursor(2, 8);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 3);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
				}				
		}
		else if (cmd == 5) {  // bin information (spd
				ssd1306_Fill(Black);
				SYS_UnlockReg();
				FMC_Open(); 
				FMC_ENABLE_AP_UPDATE();
			
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				
				bin_written = 0;
				
				while (bin_written < 1024){
						dcount = 32;
						FMC_Proc(FMC_ISPCMD_READ, g_u32DataFlashAddr + bin_written, g_u32DataFlashAddr + bin_written + dcount, data);
						for (int i = 0; i * 4 < 32; i++) {
								st[bin_written + i * 4] = (uint8_t)(data[i] & 0xFF);
								st[bin_written + i * 4 + 1] = (uint8_t)((data[i] >> 8) & 0xFF);
								st[bin_written + i * 4 + 2] = (uint8_t)((data[i] >> 16) & 0xFF);
								st[bin_written + i * 4 + 3] = (uint8_t)((data[i] >> 24) & 0xFF);
						}
						bin_written += dcount;
				}
				
				if (view_mode == 0){ 
					view_mode = 1;
				}
				else {
					return 0; 
				}
				
				ssd1306_Fill(Black);
				ssd1306_SetCursor(2, 0);
				char str_buffer[64] = {0};
				int ord = (view_mode - 1) * 32;
				sprintf(str_buffer,  "View Mode: block %2d", (view_mode - 1)/2);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				for (int i = 0; i < 5; i ++){
						ssd1306_SetCursor(2, 16 + i * 8);
						if (i != 4) sprintf(str_buffer, "%02X %02X %02X %02X %02X %02X %02X",st[ord],st[ord+1],st[ord+2],st[ord+3],st[ord+4],st[ord+5],st[ord+6]);
						else sprintf(str_buffer, "%02X %02X %02X %02X <- %02X ->",st[ord],st[ord+1],st[ord+2],st[ord+3], view_mode - 1);
						ord += 7;
						ssd1306_WriteString(str_buffer, Font_6x8, White);
				}
				ssd1306_UpdateScreen();

				return 1;
				
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
		}
		else if (cmd == 6){
				// SPD-only write: only the SPD image at the Data Flash base is needed (no APROM
				// bin). Refuse a blank (erased) SPD image like Gate 0 of the APROM+SPD flow.
				ssd1306_Fill(Black);
				SYS_UnlockReg();
				FMC_Open(); 
				FMC_ENABLE_AP_UPDATE();
			
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				uint32_t spd_word = 0xFFFFFFFF;
				if (g_u32DataFlashSize >= 1024){
						FMC_Read_User(g_u32DataFlashAddr, &spd_word);
				}
			
				bin_written = 0;
				if (g_u32DataFlashSize < 1024 || spd_word == 0xFFFFFFFF){
						sprintf(str_buffer,  "No SPD in Flash");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
					
						FMC_DISABLE_AP_UPDATE(); 
						FMC_Close(); 
						SYS_LockReg();
						return 0;
				}
				
				// Selected ports seen by the check_boot() at the top of this function: they
				// all get a PASS/FAIL LED at the end (an unreachable one shows FAIL).
				uint8_t present0 = sel_present_mask(I2C_num_base, I2C_ext_base);
				
				// Selected slots where nothing answered (empty) are skipped; only if no selected
				// slot answers is the run refused.
				uint8_t skip_mask = (uint8_t)(port_mask(I2C_num_base, I2C_ext_base) & ~present0);
				if (present0 == 0){
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "No DIMM found");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE();
						FMC_Close();
						SYS_LockReg();
						return 0;
				}
				I2C_num_base &= (uint8_t)(present0 & 0x0F);
				I2C_ext_base &= (uint8_t)((present0 & 0x10) ? 1 : 0);
				
				check_boot_ldrom();
				
				uint8_t I2C_num_2 = 0;
				uint8_t I2C_ext_2 = 0;
				for (int i = 0 ; i < MAX_PORT ; i++){
						if ((port_boot_state[i] == 0x1) && (i < 4)){
								I2C_num_2 += (0x1 << i);
						}
						else if ((port_boot_state[i] == 0x1) && (i == 4)){
								I2C_ext_2 = 0x1;
						}
				}				
				I2C_num_2 = I2C_num_2 & I2C_num_base;
				I2C_ext_2 = I2C_ext_2 & I2C_ext_base;
				I2C_TxData[0] = 0x0;
				ret = I2C_Read_Write(I2C_num_2, I2C_ext_2, port_boot_addr, 0xE2, (uint8_t *)I2C_TxData, (uint8_t **)I2C_RxData, 1, 0, 1);

				uint8_t expected_mask = port_mask(I2C_num_base, I2C_ext_base);
				uint8_t ready_mask = 0;
				for (uint32_t wait_ms = 0; wait_ms < 30000; wait_ms += 500){
						for (int i = 0; i < 10; i++) CLK_SysTickDelay(50000);
						check_boot();
						ready_mask = 0;
						// A NUC1263 may return through its Nuvoton SPD5 hub @0x50;
						// a third-party SPD hub is also valid for SPD-only programming.
						for (int i = 0; i < MAX_PORT; i++){
								if (port_boot_state[i] == 0x0 ||
										(port_boot_state[i] != 0x1 &&
										 (port_spd_state[i] == 0x0 || port_spd_state[i] == 0x2))){
										ready_mask |= (uint8_t)(1u << i);
								}
						}
						ready_mask &= expected_mask;
						if (ready_mask == expected_mask) break;
				}
				I2C_num_2 = ready_mask & 0x0F;
				I2C_ext_2 = (ready_mask & 0x10) ? 1 : 0;
				if (expected_mask != 0 && ready_mask == expected_mask){
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jumped");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
				}
				else {
						led_show_result(0, present0);   // no port reached APROM: FAIL on every selected port
						ssd1306_Fill(Black);
						sprintf(str_buffer,  "PORT jump failed");
						ssd1306_SetCursor(2, 0);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						sprintf(str_buffer,  "Input to continue...");
						ssd1306_SetCursor(2, 0 + 8 * 2);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						ssd1306_UpdateScreen();
						FMC_DISABLE_AP_UPDATE(); 
						FMC_Close(); 
						SYS_LockReg();
						return 0;
				}
				ssd1306_UpdateScreen();
				// write SPD
				g_u32ApromSize = GetApromSize();
				GetDataFlashInfo(&g_u32DataFlashAddr, &g_u32DataFlashSize);
				bin_written = 0x0;
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "SPD Writing...");
				ssd1306_SetCursor(2, 0 + 8 * 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
	
				// Route the SPD write to the same target the offline SPD read (cmd==3)
				// uses: a NUC1263 exposes SPD only via its SPD5 hub @0x50, so sel_spd_target
				// selects any SPD hub (Nuvoton or not) or a Nuvoton APROM device and
				// addresses it, keeping read-back and write on the same address.
				uint8_t I2C_num = 0;
				uint8_t I2C_ext = 0;
				uint8_t spd_addr[MAX_PORT];
				sel_spd_target(I2C_num_base, I2C_ext_base, spd_addr, &I2C_num, &I2C_ext);
				
				// Collect every SELECTED slot with no SPD5 hub (@0x50-0x57); the SPD5 block
				// write below cannot reach such a slot. It shows FAIL on its LED and is also
				// listed on the OLED with the reason.
				char no_spd_list[40] = {0};
				uint8_t no_spd_cnt = 0;
				uint8_t no_spd_mask = 0;
				uint8_t has_spd_mask = 0;
				for (int i = 0 ; i < MAX_PORT ; i++){
						uint8_t selected = (i != 4) ? ((I2C_num_base & (0x1 << i)) != 0) : (I2C_ext_base != 0);
						uint8_t has_spd  = (port_spd_state[i] == 0x0) || (port_spd_state[i] == 0x2);
						if (has_spd){
								has_spd_mask |= (uint8_t)(0x1 << i);
						}
						if (selected && !has_spd){
								no_spd_mask |= (uint8_t)(0x1 << i);
								no_spd_cnt++;
						}
				}
				slot_list(no_spd_list, sizeof(no_spd_list), no_spd_mask);
				
				uint8_t wr_fail = 0;   // ports that stopped answering (SPD_DEAD_LIMIT failed transfers in a row): not written again, reported FAIL
				uint8_t wr_cnt[MAX_PORT] = {0};
				uint32_t light = 0x7FFF;
				for (int i = 0 ; i < MAX_PORT ; i++){
						if (((0x1 << i) & I2C_num) && (i < 4)){
								light -= (0x2 << (i * 3));
						}
						else if ((0x1 & I2C_ext) && (i == 4)){
								light -= (0x2 << (i * 3));
						}
				}
				gpio_led_ctrl(light);
				
				CLK_SysTickDelay(500);
				
				unsigned int offset = 0;
				while (bin_written < 1024){
						dcount = (32 < 1024 - bin_written)? 32: 1024 - bin_written;
						FMC_Proc(FMC_ISPCMD_READ, g_u32DataFlashAddr + bin_written, g_u32DataFlashAddr + bin_written + dcount, data);
						
						CLK_SysTickDelay(3000);
					
						if (offset % 4 == 0x0){
								I2C_TxData[0] = offset / 4;
								spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, 0x0B, 1);
								CLK_SysTickDelay(10000);
						}
						
						if (offset == 0x0){
								uint8_t active_mask = (uint8_t)(port_mask(I2C_num, I2C_ext) & ~wr_fail);
								(void)spd_clear_write_protect((uint8_t)(active_mask & 0x0F),
								                                         (uint8_t)((active_mask >> 4) & 0x01), spd_addr);
						}

						uint8_t oo = (offset % 4);
						uint8_t reg = oo * 32 + 0x80;

						for (int j = 0; j < 4; j++){
						    I2C_TxData[4 * j] = (uint8_t)(data[j] & 0xFF);
						    I2C_TxData[4 * j + 1] = (uint8_t)((data[j] >> 8) & 0xFF);
						    I2C_TxData[4 * j + 2] = (uint8_t)((data[j] >> 16) & 0xFF);
						    I2C_TxData[4 * j + 3] = (uint8_t)((data[j] >> 24) & 0xFF);
						}
						spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, reg, 16);
						
						CLK_SysTickDelay(20000);
						
						for (int j = 0; j < 4; j++){
						    I2C_TxData[4 * j] = (uint8_t)(data[j + 4] & 0xFF);
						    I2C_TxData[4 * j + 1] = (uint8_t)((data[j + 4] >> 8) & 0xFF);
						    I2C_TxData[4 * j + 2] = (uint8_t)((data[j + 4] >> 16) & 0xFF);
						    I2C_TxData[4 * j + 3] = (uint8_t)((data[j + 4] >> 24) & 0xFF);
						}
						spd_wr(&wr_fail, wr_cnt, I2C_num, I2C_ext, spd_addr, reg + 16, 16);

						CLK_SysTickDelay(40000);   // online spaces blocks by >= 35 ms (20 ms + USB round trip)
						
						bin_written += dcount;
						offset ++;
				}
				
				ssd1306_Fill(Black);
				sprintf(str_buffer,  "SPD Verifying...");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				// PASS only when the block writes were accepted AND the SPD read back from the
				// DIMM equals the Data Flash image; anything else (refused write, mismatch,
				// no SPD hub, port lost after the jump) shows FAIL.
				uint8_t spd_fail = spd_verify_and_light(present0, (uint8_t)(port_mask(I2C_num, I2C_ext) & has_spd_mask), wr_fail, spd_addr, g_u32DataFlashAddr);
				char fail_list[40];
				slot_list(fail_list, sizeof(fail_list), (uint8_t)(spd_fail & ~no_spd_mask));
				char wrote_list[40];
				char skip_list[40];
				slot_list(wrote_list, sizeof(wrote_list), (uint8_t)(port_mask(I2C_num, I2C_ext) & has_spd_mask & ~spd_fail));
				slot_list(skip_list, sizeof(skip_list), skip_mask);
				
				ssd1306_Fill(Black);
				int row = 0;
				sprintf(str_buffer,  spd_fail ? "SPD Write FAIL" : "SPD Verify PASS");
				ssd1306_SetCursor(2, 0);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				row += 1;
				sprintf(str_buffer,  "Wrote SLOT:%s", wrote_list);
				ssd1306_SetCursor(2, 8 * row);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				row += 1;
				if (skip_mask){
						sprintf(str_buffer,  "Skip SLOT:%s", skip_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				if (fail_list[0] != 0){
						sprintf(str_buffer,  "FAIL SLOT:%s", fail_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				if (no_spd_cnt > 0){
						sprintf(str_buffer,  "No SPD Hub SLOT:%s", no_spd_list);
						ssd1306_SetCursor(2, 8 * row);
						ssd1306_WriteString(str_buffer, Font_6x8, White);
						row += 1;
				}
				sprintf(str_buffer,  "Input to continue...");
				ssd1306_SetCursor(2, 8 * row);
				ssd1306_WriteString(str_buffer, Font_6x8, White);
				ssd1306_UpdateScreen();
				
				FMC_DISABLE_AP_UPDATE(); 
				FMC_Close(); 
				SYS_LockReg();
		}
		return 0;
}

void gpio_led_ctrl(uint32_t light){
		PB7 = light & 0x1 ? 1 : 0;    
		PB8 = light & 0x2 ? 1 : 0;     
		PB9 = light & 0x4 ? 1 : 0;  
		PF6 = light & 0x8 ? 1 : 0;     
		PA8 = light & 0x10 ? 1 : 0;   
		PA9 = light & 0x20 ? 1 : 0;
		PA3 = light & 0x40 ? 1 : 0;   
		PA4 = light & 0x80 ? 1 : 0;   
		PA5 = light & 0x100 ? 1 : 0; 
		PA0 = light & 0x200 ? 1 : 0;  
		PA1 = light & 0x400 ? 1 : 0;  
		PA2 = light & 0x800 ? 1 : 0; 
		PE5 = light & 0x1000 ? 1 : 0; 
		PE6 = light & 0x2000 ? 1 : 0; 
		PE7 = light & 0x4000 ? 1 : 0;
}

void debug(unsigned int a, unsigned int b, unsigned int c){
		char str_buffer[16] = {0};
		char str_buffer2[16] = {0};
		char str_buffer3[64] = {0};
		
		sprintf(str_buffer,  "A : %02u", a);
		sprintf(str_buffer2,  "B : %02u", b);
		sprintf(str_buffer3,  "C : %02u", c);
		ssd1306_Fill(Black);
		ssd1306_SetCursor(2, 0);
		ssd1306_WriteString(str_buffer, Font_6x8, White);
		ssd1306_SetCursor(2, 8);
		ssd1306_WriteString(str_buffer2, Font_6x8, White);
		ssd1306_SetCursor(2, 16);
		ssd1306_WriteString(str_buffer3, Font_6x8, White);
		
		ssd1306_UpdateScreen();
}

