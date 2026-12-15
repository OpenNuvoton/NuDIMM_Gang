#include <stdio.h>
#include "NuMicro.h"
#include "i2c_transfer.h"
#include "isp_user.h"

//#define verC

I2C_T* i2c_f[5] = {I2C0, I2C1, I2C2, I2C4, I2C3};

/* Ports that failed (NACK, arbitration lost, timeout) in the last I2C_Read_Write() call. */
uint8_t i2c_last_fail = 0;
/* Ports that specifically timed out in the last I2C_Read_Write() call. */
uint8_t i2c_last_timeout = 0;

void I2C_Cmd_Begin(void)
{
		i2c_last_fail = 0;
		i2c_last_timeout = 0;
}

/* Release a port whose transfer timed out (SI never set, no STOP sent): send STOP and wait a
 * bounded time for it, so a bus held low cannot stall the firmware. */
void I2C_Port_Recover(int port)
{
		I2C_T *p = i2c_f[port];
		uint32_t t = I2C_TIMEOUT / 100u;
		I2C_SET_CONTROL_REG(p, I2C_CTL_STO_SI);
		while ((p->CTL0 & I2C_CTL0_STO_Msk) && --t) {}
}

/* One register transfer on every port in 'act' (bit i = port index, same order as i2c_f[]).
 *   is_read == 0: write wlen bytes of tx[] to register reg
 *   is_read == 1: set register reg, repeated START, read rlen bytes into rx[port][]
 * Replaces I2C_WriteMultiBytesOneReg_2 / I2C_ReadMultiBytesOneReg_2 of i2c.c with the same bus
 * sequence, but every port is serviced on its own: a port that finished or failed is dropped from
 * the wait, and a port that does not answer within I2C_STEP_TIMEOUT is released with STOP.
 * Returns the mask of failed ports; *to_mask receives those that timed out. */
static uint8_t i2c_xfer(uint8_t act, uint8_t sla[5], uint8_t reg, const uint8_t *tx, uint32_t wlen,
												uint8_t **rx, uint32_t rlen, int is_read, uint8_t *to_mask)
{
		uint8_t busy = act, fail = 0;
		uint32_t txlen[5] = {0, 0, 0, 0, 0};
		uint32_t rxlen[5] = {0, 0, 0, 0, 0};
		uint32_t t = I2C_STEP_TIMEOUT;

		*to_mask = 0;
		for (int i = 0; i < 5; i++){
				if (act & (0x1 << i)) I2C_START(i2c_f[i]);
		}

		while (busy){
				uint8_t progressed = 0;
				for (int i = 0; i < 5; i++){
						uint8_t bit = (uint8_t)(0x1 << i);
						I2C_T *p = i2c_f[i];
						uint32_t ctrl = I2C_CTL_SI;
						if (!(busy & bit) || !(p->CTL0 & I2C_CTL0_SI_Msk)){
								continue;
						}
						progressed = 1;
						switch (I2C_GET_STATUS(p)){
						case 0x08u:                                   /* START sent: SLA+W */
								I2C_SET_DATA(p, (uint8_t)(sla[i] << 1u));
								ctrl = I2C_CTL_SI;
								break;
						case 0x18u:                                   /* SLA+W ACK: register address */
								I2C_SET_DATA(p, reg);
								ctrl = I2C_CTL_SI;
								break;
						case 0x28u:                                   /* data/register byte ACK */
								if (is_read){
										ctrl = I2C_CTL_STA_SI;            /* repeated START */
								}
								else if (txlen[i] < wlen){
										I2C_SET_DATA(p, tx[txlen[i]++]);
										ctrl = I2C_CTL_SI;
								}
								else {
										ctrl = I2C_CTL_STO_SI;
										busy &= (uint8_t)~bit;
								}
								break;
						case 0x10u:                                   /* repeated START: SLA+R */
								I2C_SET_DATA(p, (uint8_t)((sla[i] << 1u) | 0x01u));
								ctrl = I2C_CTL_SI;
								break;
						case 0x40u:                                   /* SLA+R ACK */
								ctrl = I2C_CTL_SI_AA;
								break;
						case 0x50u:                                   /* data received, ACK sent */
								rx[i][rxlen[i]++] = (uint8_t)I2C_GET_DATA(p);
								ctrl = (rxlen[i] < (rlen - 1u)) ? I2C_CTL_SI_AA : I2C_CTL_SI;
								break;
						case 0x58u:                                   /* last data received, NACK sent */
								rx[i][rxlen[i]++] = (uint8_t)I2C_GET_DATA(p);
								ctrl = I2C_CTL_STO_SI;
								busy &= (uint8_t)~bit;
								break;
						default:                                      /* NACK (0x20/0x30/0x48), arbitration lost, ... */
								ctrl = I2C_CTL_STO_SI;
								busy &= (uint8_t)~bit;
								fail |= bit;
								break;
						}
						I2C_SET_CONTROL_REG(p, ctrl);
				}
				if (progressed){
						t = I2C_STEP_TIMEOUT;
				}
				else if (--t == 0){
						/* nobody answered: release every port that is still waiting */
						for (int i = 0; i < 5; i++){
								if (busy & (0x1 << i)){
										I2C_Port_Recover(i);
										fail |= (uint8_t)(0x1 << i);
										*to_mask |= (uint8_t)(0x1 << i);
								}
						}
						busy = 0;
						g_I2C_i32ErrCode = I2C_ERR_TIMEOUT;
				}
		}
		return fail;
}

int32_t I2C_Read_Write(int I2c_num, int I2c_ext, uint8_t u8SlvAddr[5], uint8_t u8DataAddr, uint8_t *I2C_TxData, uint8_t **I2C_RxData, int tx_length, int rx_length, int need_stop)
{
		uint8_t act, fail = 0, to = 0;

		i2c_last_fail = 0;
		i2c_last_timeout = 0;
		g_I2C_i32ErrCode = 0;
		if (I2c_num == 0 && I2c_ext == 0){
		    return 0;
		}
		act = (uint8_t)((I2c_num & 0x0F) | ((I2c_ext & 0x1) ? 0x10 : 0x00));
		if (act == 0){
				return 0;
		}
		if (tx_length != 0){
				fail |= i2c_xfer(act, u8SlvAddr, u8DataAddr, I2C_TxData, (uint32_t)tx_length, I2C_RxData, 0, 0, &to);
				i2c_last_timeout |= to;
				act &= (uint8_t)~fail;                /* do not read from a port whose write failed */
		}
		if (rx_length != 0 && act != 0){
				fail |= i2c_xfer(act, u8SlvAddr, u8DataAddr, I2C_TxData, 0, I2C_RxData, (uint32_t)rx_length, 1, &to);
				i2c_last_timeout |= to;
		}
		i2c_last_fail = fail;
		return 0;
}

uint8_t i2c_address_acknowledged(int I2c_num, uint8_t u8SlaveAddr) {
    uint8_t u8Err = 0u;
    uint32_t u32TimeOutCount = 0u;

    g_I2C_i32ErrCode = 0;
		I2C_T * I2C_PORT[5] = {I2C0, I2C1, I2C2, I2C4, I2C3};
    I2C_START(I2C_PORT[I2c_num]); // Send START
    while (1) {
        u32TimeOutCount = I2C_TIMEOUT / 10000;
        I2C_WAIT_READY(I2C_PORT[I2c_num]) {
            if(--u32TimeOutCount == 0) {
                g_I2C_i32ErrCode = I2C_ERR_TIMEOUT;
                u8Err = 1u;
                break;
            }
        }
        switch(I2C_GET_STATUS(I2C_PORT[I2c_num])) {
            case 0x08u:
                I2C_SET_DATA(I2C_PORT[I2c_num], (uint8_t)(u8SlaveAddr << 1u)); // Send slave address
                I2C_SET_CONTROL_REG(I2C_PORT[I2c_num], I2C_CTL_SI); // Clear SI
                break;
            case 0x18u: // Slave Address ACK
                I2C_SET_CONTROL_REG(I2C_PORT[I2c_num], I2C_CTL_STO_SI); // Send STOP
                if (g_I2C_i32ErrCode == 0) {
                    return 1; // Address acknowledged and no error
                }
								break;
            case 0x20u: // Slave Address NACK
                I2C_SET_CONTROL_REG(I2C_PORT[I2c_num], I2C_CTL_STO_SI); // Send STOP
                return 0; // Address not acknowledged
            default:
                I2C_SET_CONTROL_REG(I2C_PORT[I2c_num], I2C_CTL_STO_SI); // Send STOP in other cases
                return 0;
        }
				if (u8Err || g_I2C_i32ErrCode != 0) {
						/* A timeout exits before the ACK/NACK cases can issue STOP.
						 * Release this controller before check_boot retries the probe. */
						I2C_Port_Recover(I2c_num);
						break; // If any error occurred, exit loop
				}
    }
    return 0; // Default return
}