/* Pins of board V. test/check_pins.py compares every line with hardware/pins.py, which the schematic is made from. */
#ifndef PINS_H
#define PINS_H
#include "stm32g4xx.h"

typedef struct { GPIO_TypeDef *port; uint8_t bit; } pin_t;
#define PIN(name, letter, number) static const pin_t name = { GPIO##letter, number }

PIN(APPS1_AD, C, 0);  PIN(APPS1_VS, C, 1);  PIN(APPS2_AD, C, 2);  PIN(APPS2_VS, C, 3);
PIN(BP1_AD, A, 0);    PIN(BP2_AD, A, 1);    PIN(BPREF_AD, A, 2);  PIN(HV_AD, A, 3);
PIN(THR_DAC, A, 4);   PIN(THR_RB, A, 5);    PIN(NTC1_AD, A, 6);   PIN(NTC2_AD, A, 7);
PIN(V12_AD, C, 4);    PIN(IS_PUMP_AD, C, 5); PIN(IS_FAN_AD, B, 0); PIN(IS_BB_AD, B, 1); PIN(IS_SP_AD, B, 2);
PIN(PUMP_EN, E, 7);   PIN(FAN_EN, E, 8);    PIN(BRK_MCU, E, 9);   PIN(BUZZ_EN, E, 15); PIN(SP1_EN, B, 10); PIN(SP2_EN, B, 11);
PIN(SNS_EN, B, 12);   PIN(SNS_SEL, B, 13);  PIN(PACK_AD, B, 14);   PIN(START_LED, A, 9);
PIN(SD_DET, E, 10);   PIN(SD_CS, E, 11);    PIN(SD_SCK, E, 12);   PIN(SD_MISO, E, 13); PIN(SD_MOSI, E, 14);
PIN(SDC3_IN, B, 15); PIN(SDC2_IN, D, 8); PIN(SDC1_IN, D, 9); PIN(BMS_IN, D, 10); PIN(RESET_IN, D, 11); PIN(IMD_IN, D, 12); PIN(SDC5_IN, D, 13); PIN(BSPD_IN, D, 14); PIN(SDC4_IN, D, 15);
PIN(WS_FL, C, 6);     PIN(WS_FR, C, 7);     PIN(WS_RL, C, 8);     PIN(WS_RR, C, 9);
PIN(START_IN, A, 8);  PIN(TSTAT_IN, A, 10); PIN(TRUN_IN, D, 7);  PIN(KEY_EN, D, 6); PIN(USB_DM, A, 11);   PIN(USB_DP, A, 12);   PIN(LEDBAR, A, 15);
PIN(DISP_TX, C, 10);  PIN(DISP_RX, C, 11);  PIN(BRK_SENSE, E, 3);
PIN(CAN1_RX, D, 0);   PIN(CAN1_TX, D, 1);   PIN(CAN1_STB, D, 2);
PIN(CAN2_RX, B, 5);   PIN(CAN2_TX, B, 6);   PIN(CAN2_STB, B, 7);
PIN(LED_HB, B, 9);    PIN(LED_R2D, C, 12);  PIN(LED_CAN1, E, 0);  PIN(LED_CAN2, E, 1);  PIN(LED_FAULT, E, 2);
#endif
