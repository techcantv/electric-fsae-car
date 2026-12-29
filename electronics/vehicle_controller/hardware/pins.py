"""STM32G473VET6 (LQFP100) pin plan: the one table the schematic is wired from and the firmware's pins are checked against.

Source: DS12712 Rev 5 (docs/datasheets/STM32G473), table 12 (pin numbers, ADC inputs) and table 13 (alternate functions).
Rules kept: the two accelerator sensors use different converters (ADC1, ADC2); the sensor and its own supply are read by
the same converter; every shutdown sense line is an input with a clamp in front.
"""
# net: (port, LQFP100 pin, function)
PINS = {
    "APPS1_AD": ("PC0", 15, "ADC1_IN6"), "APPS1_VS": ("PC1", 16, "ADC1_IN7"),
    "APPS2_AD": ("PC2", 17, "ADC2_IN8"), "APPS2_VS": ("PC3", 18, "ADC2_IN9"),
    "BP1_AD": ("PA0", 20, "ADC1_IN1"), "BP2_AD": ("PA1", 21, "ADC1_IN2"), "BPREF_AD": ("PA2", 22, "ADC1_IN3"),
    "HV_AD": ("PA3", 25, "ADC1_IN4 / TIM15_CH2 AF9"),
    "THR_DAC": ("PA4", 26, "DAC1_OUT1"), "THR_RB": ("PA5", 27, "ADC2_IN13"),
    "NTC1_AD": ("PA6", 28, "ADC2_IN3"), "NTC2_AD": ("PA7", 29, "ADC2_IN4"), "V12_AD": ("PC4", 30, "ADC2_IN5"),
    "IS_PUMP_AD": ("PC5", 31, "ADC2_IN11"), "IS_FAN_AD": ("PB0", 32, "ADC1_IN15"), "IS_BB_AD": ("PB1", 33, "ADC1_IN12"),
    "IS_SP_AD": ("PB2", 34, "ADC2_IN12"),
    "PUMP_EN": ("PE7", 38, "out"), "FAN_EN": ("PE8", 39, "out"), "BRK_MCU": ("PE9", 40, "out"), "SD_DET": ("PE10", 41, "in"),
    "SD_CS": ("PE11", 42, "out"), "SD_SCK": ("PE12", 43, "SPI4_SCK AF5"), "SD_MISO": ("PE13", 44, "SPI4_MISO AF5"),
    "SD_MOSI": ("PE14", 45, "SPI4_MOSI AF5"), "BUZZ_EN": ("PE15", 46, "out"), "SP1_EN": ("PB10", 47, "out"),
    "SP2_EN": ("PB11", 50, "out"), "SNS_EN": ("PB12", 51, "out"), "SNS_SEL": ("PB13", 52, "out"), "PACK_AD": ("PB14", 53, "ADC1_IN5"),
    # in the order of the shutdown board connector, so that nine lines run side by side
    "SDC3_IN": ("PB15", 54, "in"), "SDC2_IN": ("PD8", 55, "in"), "SDC1_IN": ("PD9", 56, "in"), "BMS_IN": ("PD10", 57, "in"),
    "RESET_IN": ("PD11", 58, "in"), "IMD_IN": ("PD12", 59, "in"), "SDC5_IN": ("PD13", 60, "in"), "BSPD_IN": ("PD14", 61, "in"), "SDC4_IN": ("PD15", 62, "in"),
    "WS_FL": ("PC6", 65, "TIM3_CH1 AF2"), "WS_FR": ("PC7", 66, "TIM3_CH2 AF2"), "WS_RL": ("PC8", 67, "TIM3_CH3 AF2"),
    "WS_RR": ("PC9", 68, "TIM3_CH4 AF2"),
    "START_IN": ("PA8", 69, "in"), "START_LED": ("PA9", 70, "out"), "TSTAT_IN": ("PA10", 71, "in"),
    "USB_DM": ("PA11", 72, "USB_DM"), "USB_DP": ("PA12", 73, "USB_DP"),
    "SWDIO": ("PA13", 76, "SWDIO"), "SWCLK": ("PA14", 77, "SWCLK"), "LEDBAR": ("PA15", 78, "TIM2_CH1 AF1"),
    "DISP_TX": ("PC10", 79, "USART3_TX AF7"), "DISP_RX": ("PC11", 80, "USART3_RX AF7"), "LED_R2D": ("PC12", 81, "out"),
    "CAN1_RX": ("PD0", 82, "FDCAN1_RX AF9"), "CAN1_TX": ("PD1", 83, "FDCAN1_TX AF9"), "CAN1_STB": ("PD2", 84, "out"),
    "KEY_EN": ("PD6", 88, "out"), "TRUN_IN": ("PD7", 89, "in"), "SWO": ("PB3", 90, "SWO"),
    "CAN2_RX": ("PB5", 92, "FDCAN2_RX AF9"), "CAN2_TX": ("PB6", 93, "FDCAN2_TX AF9"), "CAN2_STB": ("PB7", 94, "out"),
    "BOOT0": ("PB8", 95, "BOOT0"), "LED_HB": ("PB9", 96, "out"), "LED_CAN1": ("PE0", 97, "out"), "LED_CAN2": ("PE1", 98, "out"),
    "LED_FAULT": ("PE2", 1, "out"), "BRK_SENSE": ("PE3", 2, "in, 5 V tolerant"),
    "OSC_IN": ("PF0", 12, "OSC_IN"), "OSC_OUT": ("PF1", 13, "OSC_OUT"), "NRST": ("PG10", 14, "NRST"),
}
