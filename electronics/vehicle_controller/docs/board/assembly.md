# FSAE EV vehicle controller and dash board assembly guide

Board rev A · 2026-12-28 · what the fab places, what you solder, how the board goes into its box

## 1. Summary

| | |
|---|---|
| Board | 120 x 100 mm, 4 layers, 1.6 mm |
| Assembly sides | top |
| Placed by the fab | 69 lines |
| Hand-soldered | 17 lines |
| Not populated (DNP) | 1 lines |
| Mechanical (holes, fiducials) | 3 lines |
| DFA findings | 0 high, 46 medium, 16 low |

## 2. Placed by the assembler

| Refs | Qty | Value | MPN | LCSC | Footprint | Notes |
|---|---|---|---|---|---|---|
| C1, C6, C9, C11, C20, C23, C26, C30, C34, C37, C42, C59, C73, C74, C75, C76, C77, C78, C79, C80, C81, C82, C86, C87, C90, C91, C92, C94, C95, C101, C102, C108 | 32 | 100nF | CC0603KRX7R9BB104 | C14663 | C_0603_1608Metric | - |
| C2 | 1 | 220nF | CL10B224KB8NNNC | C64705 | C_0603_1608Metric | - |
| C3, C4 | 2 | 220uF 35V | RVT220UF35V67RV0024 | C2836441 | CP_Elec_8x10.5 | - |
| C5, C7, C8 | 3 | 10uF 50V | CL32B106KBJNNNE | C138687 | C_1210_3225Metric | - |
| C10, C48, C49, C51, C52, C53, C54, C55, C104 | 9 | 22nF | CL10B223KB8NNNC | C21122 | C_0603_1608Metric | - |
| C12, C13, C14 | 3 | 22uF 25V | CL32B226KAJNNNE | C309062 | C_1210_3225Metric | - |
| C15, C16, C17, C83, C84, C105, C107 | 7 | 10uF | CL21A106KAYNNNE | C15850 | C_0805_2012Metric | - |
| C18, C21, C24, C27, C85, C106 | 6 | 1uF | CL21B105KBFNNNE | C28323 | C_0805_2012Metric | - |
| C19, C22, C25, C28 | 4 | 4.7uF | CL21B475KOFNNNE | C107365 | C_0805_2012Metric | - |
| C29, C33, C38, C43 | 4 | 47nF | CL10B473KB8NNNC | C1622 | C_0603_1608Metric | - |
| C31, C32, C35, C36, C39, C40, C41, C44, C45, C46, C56, C57, C58, C60, C61, C62, C63, C64, C65, C66, C67, C68, C99, C100, C103 | 25 | 10nF | 0603B103K500NT | C57112 | C_0603_1608Metric | - |
| C47, C50, C69, C70, C71, C72, C97, C98 | 8 | 1nF | CL10B102KB8NNNC | C1588 | C_0603_1608Metric | - |
| C88, C89 | 2 | 12pF | CL10C120JB8NNNC | C38523 | C_0603_1608Metric | - |
| C93, C96 | 2 | 4.7nF | 0603B472K500NT | C53987 | C_0603_1608Metric | - |
| D1 | 1 | SMDJ18CA | SMDJ18CA | C2994112 | D_SMC | - |
| D2 | 1 | SS54 | SS54 | C22452 | D_SMA | - |
| D3, D4 | 2 | B5819W | B5819W | C8598 | D_SOD-123 | junction limit from the maker's sheet (docs/datasheets/B5819W.txt) |
| D5, D36, D37, D38, D39 | 5 | green | KT-0603G | C12624 | LED_0603_1608Metric | - |
| D6, D7, D8, D47 | 4 | SMF5.0A | SMF5.0A | C193402 | D_SOD-123F | - |
| D9, D10, D11, D12, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D28, D29, D30, D31, D32, D33, D34, D35, D43, D44, D45, D46, D48 | 32 | BAT54S | BAT54S | C408389 | SOT-23 | - |
| D40 | 1 | red | KT-0603R | C2286 | LED_0603_1608Metric | - |
| D41, D42 | 2 | NUP2105L | NUP2105LT1G | C14486 | SOT-23 | - |
| F5, F6, F7 | 3 | PTC 0.1A | BSMD1206-010-60V | C883116 | Fuse_1206_3216Metric | - |
| F8 | 1 | PTC 0.5A | BSMD1206-050-30V | C883126 | Fuse_1206_3216Metric | - |
| F9, F10 | 2 | PTC 1.1A | BSMD1206-110-16V | C2803346 | Fuse_1206_3216Metric | - |
| FB1 | 1 | 600R@100MHz | BLM18KG601SN1D | C85833 | L_0603_1608Metric | - |
| J15 | 1 | USB-C | TYPE-C-31-M-12 | C165948 | USB_C_Receptacle_HRO_TYPE-C-31-M-12 | through-hole |
| J16 | 1 | microSD | DM3AT-SF-PEJM5(21) | C49260564 | microSD_HC_Hirose_DM3AT-SF-PEJM5 | - |
| J17 | 1 | SWD | PZ1.27-2x5P SMD | C41376037 | PinHeader_2x05_P1.27mm_Vertical_SMD | - |
| L1 | 1 | 10uH 8A | MWSA1004S-100MT | C408487 | L_Sunlord_MWSA1004S | - |
| Q1 | 1 | BSC014N06NS | BSC014N06NS | C113391 | TDSON-8-1 | - |
| Q2 | 1 | 2N7002 | 2N7002 | C8545 | SOT-23 | - |
| Q3 | 1 | AO3401A | AO3401A | C15127 | SOT-23 | - |
| Q5 | 1 | AO3400A | AO3400A | C20917 | SOT-23 | - |
| R1, R4, R8, R14, R20, R27, R29, R36, R37, R56, R57, R58, R62, R66, R68, R70, R72, R74, R76, R78, R80, R82, R97, R98, R117, R119, R120, R123, R128 | 29 | 100k | 0603WAF1003T5E | C25803 | R_0603_1608Metric | - |
| R2 | 1 | 22k | 0603WAF2202T5E | C31850 | R_0603_1608Metric | - |
| R3 | 1 | 49.9k | 0603WAF4992T5E | C23184 | R_0603_1608Metric | - |
| R5 | 1 | 17.4k | 0603WAF1742T5E | C22819 | R_0603_1608Metric | - |
| R6, R11, R17, R24, R33, R91, R93, R101, R102, R103, R104, R105, R122 | 13 | 1k | 0603WAF1001T5E | C21190 | R_0603_1608Metric | - |
| R7, R13, R26, R35 | 4 | 47 | 0805W8F470JT5E | C17714 | R_0805_2012Metric | - |
| R9, R10, R12, R15, R16, R18, R19, R21, R22, R23, R25, R28, R30, R31, R32, R34, R95, R131 | 18 | 4.7k | 0603WAF4701T5E | C23162 | R_0603_1608Metric | - |
| R39, R44 | 2 | 4.7k 0.1% | RT0603BRD074K7L | C513565 | R_0603_1608Metric | - |
| R40, R42, R46, R48, R50, R52, R54, R112, R114 | 9 | 100k 0.1% | RT0603BRD07100KL | C122538 | R_0603_1608Metric | - |
| R41, R43, R47, R49, R51, R53, R55, R113, R115, R129 | 10 | 150k 0.1% | RT0603BRD07150KL | C326734 | R_0603_1608Metric | - |
| R59 | 1 | 14.3k | FRC0603F1432TS | C2933145 | R_0603_1608Metric | - |
| R60 | 1 | 2.2M | 0603WAF2204T5E | C22938 | R_0603_1608Metric | - |
| R61, R63, R64, R84, R86, R88, R90, R92, R94, R96, R100, R106, R109, R124, R127, R132, R135, R136, R137, R138, R139 | 21 | 10k | 0603WAF1002T5E | C25804 | R_0603_1608Metric | - |
| R65, R67, R69, R71, R73, R75, R77, R79, R81, R116, R118 | 11 | 33k | 0603WAF3302T5E | C4216 | R_0603_1608Metric | - |
| R83, R85, R87, R89 | 4 | 2.2k | 0603WAF2201T5E | C4190 | R_0603_1608Metric | - |
| R99, R121, R126, R130 | 4 | 100 | 0603WAF1000T5E | C22775 | R_0603_1608Metric | - |
| R107, R108, R110, R111 | 4 | 60.4 | 0805W8F604JT5E | C72998 | R_0805_2012Metric | - |
| R125 | 1 | 4.99k | 0603WAF4991T5E | C23046 | R_0603_1608Metric | - |
| R133, R134 | 2 | 5.1k | 0603WAF5101T5E | C23186 | R_0603_1608Metric | - |
| R140 | 1 | 22 | 0603WAF220JT5E | C23345 | R_0603_1608Metric | - |
| SW1 | 1 | BOOT | TS-1187A-B-A-B | C318884 | SW_Push_1P1T_XKB_TS-1187A | - |
| SW2 | 1 | RESET | TS-1187A-B-A-B | C318884 | SW_Push_1P1T_XKB_TS-1187A | - |
| U1 | 1 | STM32G473VET6 | STM32G473VET6 | C730122 | LQFP-100_14x14mm_P0.5mm | - |
| U2 | 1 | LM74700-Q1 | LM74700QDBVRQ1 | C2941042 | SOT-23-6 | - |
| U3 | 1 | LMR14030-Q1 | LMR14030SQDDARQ1 | C485817 | SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm | - |
| U4 | 1 | AP7361C-33E | AP7361C-33E-13 | C500795 | SOT-223-3_TabPin2 | - |
| U5, U6, U7, U8 | 4 | TPS7B6950-Q1 | TPS7B6950QDBVRQ1 | C132202 | SOT-23-5 | - |
| U9, U10 | 2 | BTS7004-1EPP | BTS7004-1EPP | C534825 | Infineon_PG-TSDSO-14-22 | - |
| U11, U12 | 2 | BTS7040-2EPA | BTS7040-2EPA | C534839 | Infineon_PG-TSDSO-14-22 | - |
| U13, U14 | 2 | TCAN1042V-Q1 | TCAN1042VDRQ1 | C485806 | SOIC-8_3.9x4.9mm_P1.27mm | - |
| U15 | 1 | LM2903B | LM2903BIDR | C2869804 | SOIC-8_3.9x4.9mm_P1.27mm | - |
| U16 | 1 | TLV9001-Q1 | TLV9001QDBVRQ1 | C19632595 | SOT-23-5 | - |
| U17, U19 | 2 | SN74AHCT1G125 | SN74AHCT1G125DBVR | C7484 | SOT-23-5 | - |
| U18 | 1 | USBLC6-2SC6 | USBLC6-2SC6 | C7519 | SOT-23-6 | - |
| Y1 | 1 | 8MHz | TAXM8M4RDBCCT2T | C400090 | Crystal_SMD_3225-4Pin_3.2x2.5mm | - |


The fab's BOM and pick-and-place files (`jlc_bom.csv`, `jlc_cpl.csv`, rotations corrected per part) are in `02_assembly/` of the release package.

## 3. Hand-soldered after assembly

| Refs | Qty | Value | MPN | LCSC | Footprint | Notes |
|---|---|---|---|---|---|---|
| F1, F2 | 2 | FUSE 10A | Keystone 3568 + Littelfuse 0297010 (10 A mini blade) | C5249699 | Fuseholder_Blade_Mini_Keystone_3568 | hand-solder: through-hole fuse holder: two big pins each side, the factory places it off its holes (drawing origin is pin 1); Keystone 3568 holder; put the mini blade fuse in after assembly; 17.0 mm tall |
| F3 | 1 | FUSE 7.5A | Keystone 3568 + Littelfuse 029707.5 (7.5 A mini blade) | C5249699 | Fuseholder_Blade_Mini_Keystone_3568 | hand-solder: through-hole fuse holder: two big pins each side, the factory places it off its holes (drawing origin is pin 1); Keystone 3568 holder; put the mini blade fuse in after assembly; 17.0 mm tall |
| F4 | 1 | FUSE 3A | Keystone 3568 + Littelfuse 0297003 (3 A mini blade) | C5249699 | Fuseholder_Blade_Mini_Keystone_3568 | hand-solder: through-hole fuse holder: two big pins each side, the factory places it off its holes (drawing origin is pin 1); Keystone 3568 holder; put the mini blade fuse in after assembly; 17.0 mm tall |
| J1 | 1 | +12V IN | 74651194 | - | Wuerth_REDCUBE-THR_WP-THRSH_74651194_THR | hand-solder: M4 stud with 9 pins: not stocked at LCSC. Digikey / Mouser / Wuerth. Solder with a big tip, preheat; 15.5 mm tall |
| J2 | 1 | 0V IN | 74651194 | - | Wuerth_REDCUBE-THR_WP-THRSH_74651194_THR | hand-solder: M4 stud with 9 pins: not stocked at LCSC. Digikey / Mouser / Wuerth. Solder with a big tip, preheat; 15.5 mm tall |
| J3 | 1 | APPS1 | Molex 43650-0300 | C503478 | Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | hand-solder: J3 is in the hand-solder list; 5.6 mm tall |
| J4 | 1 | APPS2 | Molex 43650-0300 | C503478 | Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | hand-solder: J4 is in the hand-solder list; 5.6 mm tall |
| J5 | 1 | BRAKE PRESSURE | Molex 43650-0400 | C277684 | Molex_Micro-Fit_3.0_43650-0400_1x04_P3.00mm_Horizontal | hand-solder: J5 is in the hand-solder list; 5.6 mm tall |
| J6 | 1 | SHUTDOWN BOARD | Molex 43045-1200 | C277636 | Molex_Micro-Fit_3.0_43045-1200_2x06_P3.00mm_Horizontal | hand-solder: J6 is in the hand-solder list; 8.8 mm tall |
| J7 | 1 | COCKPIT | Molex 43650-0600 | C492352 | Molex_Micro-Fit_3.0_43650-0600_1x06_P3.00mm_Horizontal | hand-solder: J7 is in the hand-solder list; 5.6 mm tall |
| J8 | 1 | WHEELS + WATER | Molex 43045-1600 | C277731 | Molex_Micro-Fit_3.0_43045-1600_2x08_P3.00mm_Horizontal | hand-solder: J8 is in the hand-solder list; 8.8 mm tall |
| J9 | 1 | BMS CAN | Molex 43045-0600 | C127367 | Molex_Micro-Fit_3.0_43045-0600_2x03_P3.00mm_Horizontal | hand-solder: J9 is in the hand-solder list; 8.8 mm tall |
| J10 | 1 | TRACTIVE BOARD | Molex 43045-1000 | C122421 | Molex_Micro-Fit_3.0_43045-1000_2x05_P3.00mm_Horizontal | hand-solder: J10 is in the hand-solder list; 8.8 mm tall |
| J11 | 1 | PUMP | CJT C3030WR-2x2P (= Molex 43045-0400) | C5362472 | Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | hand-solder: J11 is in the hand-solder list; 8.8 mm tall |
| J12 | 1 | FAN | CJT C3030WR-2x2P (= Molex 43045-0400) | C5362472 | Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | hand-solder: J12 is in the hand-solder list; 8.8 mm tall |
| J13 | 1 | LIGHTS | HCTL HC-MX3.0-2*4AW (= Molex 43045-0800) | C3294385 | Molex_Micro-Fit_3.0_43045-0800_2x04_P3.00mm_Horizontal | hand-solder: J13 is in the hand-solder list; 8.8 mm tall |
| J14 | 1 | DISPLAY | Molex 43650-0500 | C492351 | Molex_Micro-Fit_3.0_43650-0500_1x05_P3.00mm_Horizontal | hand-solder: J14 is in the hand-solder list; 5.6 mm tall |


Order: tallest last. Through-hole parts go in from the top side, soldered from the bottom; check the footprint's pin 1 against the pinout drawings in the datasheet.

## 4. Not populated

| Refs | Qty | Value | MPN | LCSC | Footprint | Notes |
|---|---|---|---|---|---|---|
| R38, R45 | 2 | 4.7k 0.1% | RT0603BRD074K7L | C513565 | R_0603_1608Metric | DNP |


## 5. Connector positions

| Ref | Value | Footprint | Side | X (mm) | Y (mm) | Rotation | Pins |
|---|---|---|---|---|---|---|---|
| J1 | +12V IN | TerminalBlock_Wuerth:Wuerth_REDCUBE-THR_WP-THRSH_74651194_THR | top | 8 | 50 | 0 | 1 |
| J2 | 0V IN | TerminalBlock_Wuerth:Wuerth_REDCUBE-THR_WP-THRSH_74651194_THR | top | 8 | 65 | 0 | 1 |
| J3 | APPS1 | Connector_Molex:Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | top | 14 | 8.5 | 0 | 3 |
| J4 | APPS2 | Connector_Molex:Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | top | 28.5 | 8.5 | 0 | 3 |
| J5 | BRAKE PRESSURE | Connector_Molex:Molex_Micro-Fit_3.0_43650-0400_1x04_P3.00mm_Horizontal | top | 43 | 8.5 | 0 | 4 |
| J6 | SHUTDOWN BOARD | Connector_Molex:Molex_Micro-Fit_3.0_43045-1200_2x06_P3.00mm_Horizontal | top | 100 | 91.5 | 180 | 12 |
| J7 | COCKPIT | Connector_Molex:Molex_Micro-Fit_3.0_43650-0600_1x06_P3.00mm_Horizontal | top | 111.5 | 30 | -90 | 6 |
| J8 | WHEELS + WATER | Connector_Molex:Molex_Micro-Fit_3.0_43045-1600_2x08_P3.00mm_Horizontal | top | 81.2 | 8.5 | 0 | 16 |
| J9 | BMS CAN | Connector_Molex:Molex_Micro-Fit_3.0_43045-0600_2x03_P3.00mm_Horizontal | top | 111.5 | 14.5 | -90 | 6 |
| J10 | TRACTIVE BOARD | Connector_Molex:Molex_Micro-Fit_3.0_43045-1000_2x05_P3.00mm_Horizontal | top | 73.5 | 91.5 | 180 | 10 |
| J11 | PUMP | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | top | 21 | 91.5 | 180 | 4 |
| J12 | FAN | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | top | 33 | 91.5 | 180 | 4 |
| J13 | LIGHTS | Connector_Molex:Molex_Micro-Fit_3.0_43045-0800_2x04_P3.00mm_Horizontal | top | 51 | 91.5 | 180 | 8 |
| J14 | DISPLAY | Connector_Molex:Molex_Micro-Fit_3.0_43650-0500_1x05_P3.00mm_Horizontal | top | 60.5 | 8.5 | 0 | 5 |
| J15 | USB-C | Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | top | 116.6 | 56 | 90 | 17 |
| J16 | microSD | Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5 | top | 111.25 | 71 | 90 | 11 |
| J17 | SWD | Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD | top | 76.5 | 23.75 | -90 | 10 |

## 6. Into the enclosure

*No enclosure: run the mech step.*

## 7. Inspection before power

- Compare the board with the renders in `02_assembly/renders/`: every polarised part (diodes, LEDs, ICs, electrolytics) the right way round.
- Solder bridges on the fine-pitch parts; connector pins wetted on the bottom side.
- Measure the rails at the test points before fitting the hand-soldered parts: +12V at F1.1, +12V at F1.1, +12V at F2.1, +12V at F2.1, +12V at F3.1, +12V at F3.1, +12V at F4.1, +12V at F4.1, +12V at TP2.1, +12V_AUX at J7.4, +12V_FAN at F2.2, +12V_FAN at F2.2, +12V_LOG at F4.2, +12V_LOG at F4.2, +12V_OUT at F3.2, +12V_OUT at F3.2, +12V_PUMP at F1.2, +12V_PUMP at F1.2, +3V3 at J16.4, +3V3 at J17.1, +3V3 at TP4.1, +5V at TP3.1, 5V_BL at TP8.1, GND at J10.3, GND at J10.7, GND at J11.1, GND at J11.2, GND at J12.1, GND at J12.2, GND at J13.1, GND at J13.2, GND at J13.3, GND at J13.4, GND at J14.2, GND at J14.5, GND at J15.A1, GND at J15.A12, GND at J15.B1, GND at J15.B12, GND at J15.SH, GND at J15.SH, GND at J15.SH, GND at J15.SH, GND at J16.6, GND at J16.9, GND at J16.SH, GND at J16.SH, GND at J16.SH, GND at J16.SH, GND at J17.3, GND at J17.5, GND at J17.9, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J2.1, GND at J3.3, GND at J4.3, GND at J5.4, GND at J6.10, GND at J6.11, GND at J7.2, GND at J8.13, GND at J8.14, GND at J8.15, GND at J8.16, GND at J8.5, GND at J8.6, GND at J9.3, GND at J9.6, GND at TP1.1, NRST at J17.10, RESET_SW at J6.9, SD_CLK at J16.5, SWCLK at J17.4, SWDIO at J17.2, USB_CC1 at J15.A5, USB_CC2 at J15.B5, USB_CN at J15.A7, USB_CN at J15.B7, USB_CP at J15.A6, USB_CP at J15.B6, VBUS at J15.A4, VBUS at J15.A9, VBUS at J15.B4, VBUS at J15.B9, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1, VIN at J1.1.
- MECH-1: 120 x 100 mm, four M4 holes, locking connectors that cannot be plugged into each other's place.
