int32_t I2C_Read_Write(int I2c_num, int I2c_ext, uint8_t u8SlvAddr[4], uint8_t u8DataAddr, uint8_t *I2C_TxData, uint8_t **I2C_RxData, int tx_length, int rx_length, int need_stop);
uint8_t i2c_address_acknowledged(int I2c_num, uint8_t u8SlaveAddr);

/* Longest time (in polling-loop passes, roughly 0.1 to 0.3 s) one I2C transfer may make no progress
 * before the stuck ports are released with STOP. Replaces the ~1 s-per-step I2C_TIMEOUT of i2c.c. */
#define I2C_STEP_TIMEOUT   (SystemCoreClock / 50u)

extern uint8_t i2c_last_fail;   /* ports that failed in the last I2C_Read_Write(): bit i = port i, bit 4 = ext */
extern uint8_t i2c_last_timeout; /* ports that timed out (not merely NACKed) in the last transfer */
void I2C_Cmd_Begin(void);       /* call at the start of every firmware command */
void I2C_Port_Recover(int port);