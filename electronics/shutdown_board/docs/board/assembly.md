# FSAE EV shutdown board assembly guide

Board rev A · 2026-12-28 · what the fab places, what you solder, how the board goes into its box

## 1. Summary

| | |
|---|---|
| Board | 120 x 100 mm, 4 layers, 1.6 mm |
| Assembly sides | bottom, top |
| Placed by the fab | 67 lines |
| Hand-soldered | 11 lines |
| Not populated (DNP) | 0 lines |
| Mechanical (holes, fiducials) | 1 lines |
| DFA findings | 0 high, 61 medium, 21 low |

## 2. Placed by the assembler

| Refs | Qty | Value | MPN | LCSC | Footprint | Notes |
|---|---|---|---|---|---|---|
| C1, C2, C92 | 3 | 10uF 50V | C3225X7R1H106KT000E | C432929 | C_1210_3225Metric | - |
| C3, C6, C9, C12, C15, C16, C19, C20, C23, C24, C27, C29, C30, C32, C34, C40, C41, C50, C51, C59, C60, C62, C64, C66, C68, C70, C73, C75, C77, C82, C84, C85, C86, C87, C93, C95, C96, C97, C98, C99, C100, C101 | 42 | 100nF | CC0603KRX7R9BB104 | C14663 | C_0603_1608Metric | - |
| C4, C7, C10, C13, C17, C21, C25 | 7 | 2.2uF | CC0805KKX7R9BB225 | C125847 | C_0805_2012Metric | - |
| C5, C8, C11, C14 | 4 | 10uF | CL21A106KAYNNNE | C15850 | C_0805_2012Metric | - |
| C18, C22, C31, C33, C35, C36, C37, C38, C39, C43, C44, C45, C52, C53, C54, C71, C78, C88, C89, C90, C91, C94 | 22 | 10nF | CC0603KRX7R9BB103 | C100042 | C_0603_1608Metric | - |
| C26, C28 | 2 | 47nF | CC0603KRX7R9BB473 | C107093 | C_0603_1608Metric | - |
| C42 | 1 | 4.7uF | CC0805KKX7R8BB475 | C354262 | C_0805_2012Metric | - |
| C46, C47, C48, C49, C55, C56, C57, C58, C83 | 9 | 100nF C0G | GRM31C5C1H104JA01L | C97946 | C_1206_3216Metric | - |
| C61, C67, C72, C74, C79, C80, C81 | 7 | 1uF | CC0603KRX7R9BB105 | C559769 | C_0603_1608Metric | - |
| C63, C65, C69, C76 | 4 | 1nF | CC0603KRX7R9BB102 | C100040 | C_0603_1608Metric | - |
| D1 | 1 | SMCJ24CA | SMCJ24CA/TR13 | C78430 | D_SMC | - |
| D2 | 1 | 12V | BZT52C12 | C173429 | D_SOD-123 | - |
| D3, D4, D5, D6 | 4 | 5.6V 1.5W | 1SMA5919BT3G | C20555 | D_SMA | - |
| D7, D8, D9, D10, D14, D15, D20, D23, D24 | 9 | BAV199 | BAV199,215 | C40919 | SOT-23 | - |
| D11, D12, D13 | 3 | 6.2V | BZT52C6V2 | C173405 | D_SOD-123 | - |
| D16, D17 | 2 | BAT54C | BAT54C,215 | C37704 | SOT-23 | - |
| D18, D19, D21, D22 | 4 | BAT54 | BAT54,215 | C85084 | SOT-23 | - |
| D25, D26 | 2 | BAT54A | BAT54A,215 | C130910 | SOT-23 | - |
| D101, D102, D103, D104 | 4 | green | 19-217/GHC-YR1S2/6T | C2986059 | LED_0603_1608Metric | - |
| F1 | 1 | 5A | 0451005.MRL | C48467 | Fuse_Littelfuse-NANO2-451_453 | - |
| K1, K2, K3, K4, K5, K6 | 6 | G2RL-1A-E DC12 | G2RL-1A-E DC12 | C1564126 | Relay_SPST_Omron_G2RL-1A-E | through-hole; Limit: Omron allows 85 C air around the relay; its own 0.44 W adds 13 C in this check. Omron, 16 A at 24 V DC, pulls in at 8.4 V, 360 ohm. Not sealed: brush the coating around it, do not dip; 15.7 mm tall |
| Q1, Q2, Q3, Q4, Q5, Q6 | 6 | SZNUD3124 | SZNUD3124LT1G | C233433 | SOT-23 | - |
| Q7 | 1 | FDD5614P | FDD5614P | C236892 | TO-252-2 | - |
| Q8, Q10 | 2 | MMBT3904 | MMBT3904LT1G | C81464 | SOT-23 | - |
| Q9 | 1 | MMBT3906 | MMBT3906LT1G | C53444 | SOT-23 | - |
| R1, R7, R9, R11, R13, R14, R16, R24, R26, R27, R28, R29, R34, R39, R52, R65, R66, R68, R69, R71, R72, R76, R77, R84, R87, R89, R96, R97, R98, R100, R114, R123 | 32 | 10k | 0603WAF1002T5E | C25804 | R_0603_1608Metric | - |
| R2, R3, R4, R5 | 4 | 100 1W | 25121WF1000T4E | C35218 | R_2512_6332Metric | - |
| R6, R8, R10, R12 | 4 | 100k | 0603WAF1003T5E | C25803 | R_0603_1608Metric | - |
| R15, R17, R18, R19, R23, R25, R41, R54, R60, R61, R64, R75, R115, R116, R117, R118, R119, R120, R121, R122, R124, R125, R126, R127 | 24 | 1k | 0603WAF1001T5E | C21190 | R_0603_1608Metric | - |
| R20, R22 | 2 | 1.5k | 0603WAF1501T5E | C22843 | R_0603_1608Metric | - |
| R21 | 1 | 45.3k | AC0603FR-0745K3L | C227910 | R_0603_1608Metric | - |
| R30, R91, R92, R93, R94, R95 | 6 | 4.7k | 0603WAF4701T5E | C23162 | R_0603_1608Metric | - |
| R31, R45 | 2 | 37.4k 0.1% | RT0603BRD0737K4L | C326727 | R_0603_1608Metric | - |
| R32, R42, R46, R55 | 4 | 10k 0.1% | RT0603BRD0710KL | C95204 | R_0603_1608Metric | - |
| R33, R38, R47 | 3 | 1M | 0603WAF1004T5E | C22935 | R_0603_1608Metric | - |
| R35, R37 | 2 | 11.8k 0.1% | RT0603BRD0711K8L | C861089 | R_0603_1608Metric | - |
| R36 | 1 | 26.7k 0.1% | RT0603BRD0726K7L | C728587 | R_0603_1608Metric | - |
| R40, R53 | 2 | 1M 0.1% | ARG03BTC1004 | C335092 | R_0603_1608Metric | - |
| R43, R56 | 2 | 19.6k 0.1% | AT0603BRD0719K6L | C855670 | R_0603_1608Metric | - |
| R44, R57, R80 | 3 | 22k | 0603WAF2202T5E | C31850 | R_0603_1608Metric | - |
| R48, R50 | 2 | 23.2k 0.1% | RT0603BRE0723K2L | C861768 | R_0603_1608Metric | - |
| R49 | 1 | 3.57k 0.1% | RT0603BRD073K57L | C861380 | R_0603_1608Metric | - |
| R51 | 1 | 4.7M | RC0603FR-074M7L | C123423 | R_0603_1608Metric | - |
| R58, R59, R62, R63, R73, R74, R79, R88, R90, R102, R103, R104, R105, R106, R107, R108, R109, R110, R111, R112, R113 | 21 | 47k | 0603WAF4702T5E | C25819 | R_0603_1608Metric | - |
| R67 | 1 | 2.2k | 0603WAF2201T5E | C4190 | R_0603_1608Metric | - |
| R70 | 1 | 13.3k | RC0603FR-0713K3L | C185373 | R_0603_1608Metric | - |
| R78 | 1 | 1.2k 1206 | 1206W4F1201T5E | C17891 | R_1206_3216Metric | - |
| R81 | 1 | 75k | 0603WAF7502T5E | C23242 | R_0603_1608Metric | - |
| R82 | 1 | 16.5k | 0603WAF1652T5E | C22812 | R_0603_1608Metric | - |
| R83 | 1 | 8.06k | RC0603FR-078K06L | C131052 | R_0603_1608Metric | - |
| R85 | 1 | 73.2k | 0603WAF7322T5E | C14890 | R_0603_1608Metric | - |
| R86 | 1 | 150k | 0603WAF1503T5E | C22807 | R_0603_1608Metric | - |
| R99, R101 | 2 | 1k 1206 | 1206W4F1001T5E | C4410 | R_1206_3216Metric | - |
| U1, U2, U3, U4 | 4 | NCV4264-2C | NCV4264-2CST50T3G | C513030 | SOT-223-3_TabPin2 | - |
| U5, U6, U7 | 3 | TLE4250-2G | TLE4250-2G | C976300 | Infineon_PG-SCT595-5 | - |
| U8 | 1 | MCP6002 | MCP6002T-E/SN | C125816 | SOIC-8_3.9x4.9mm_P1.27mm | - |
| U12, U13, U14, U15 | 4 | TLV9024 | TLV9024RTER | C3658714 | WQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm | - |
| U16, U17 | 2 | 74HC02 | 74HC02D,653 | C5588 | SOIC-14_3.9x8.7mm_P1.27mm | - |
| U18, U19, U20, U21, U25 | 5 | 74HC74 | 74HC74D-Q100,118 | C547153 | SOIC-14_3.9x8.7mm_P1.27mm | - |
| U22, U23 | 2 | TLV9022 | TLV9022QDRQ1 | C3658791 | SOIC-8_3.9x4.9mm_P1.27mm | - |
| U24 | 1 | 74HC4060 | 74HC4060D,653 | C5649 | SOIC-16_3.9x9.9mm_P1.27mm | - |
| U26 | 1 | 74HC10 | SN74HC10DR | C6816 | SOIC-14_3.9x8.7mm_P1.27mm | - |
| U27 | 1 | 74HC00 | 74HC00D,653 | C5586 | SOIC-14_3.9x8.7mm_P1.27mm | - |
| U28 | 1 | BTS5200-4EKA | BTS5200-4EKA | C534815 | Infineon_PG-DSO-14-48-EP | through-hole; 0.17 W with one lamp at 0.5 A (0.4 ohm hot) plus its own supply |
| U29 | 1 | 74HCS244 | SN74HCS244QPWRQ1 | C2864779 | TSSOP-20_4.4x6.5mm_P0.65mm | - |
| U30, U31, U32, U33 | 4 | MAX809L | MAX809LEUR+T | C143595 | SOT-23 | - |
| U34, U35, U36 | 3 | 74HC1G14 | 74HC1G14GW,125 | C426700 | SOT-353_SC-70-5 | Nexperia calls SOT353-1 'TSSOP5': 2.1 x 1.25 mm body, 0.65 mm pitch, the same land as SOT-353 / SC-70-5 |


The fab's BOM and pick-and-place files (`jlc_bom.csv`, `jlc_cpl.csv`, rotations corrected per part) are in `02_assembly/` of the release package.

## 3. Hand-soldered after assembly

| Refs | Qty | Value | MPN | LCSC | Footprint | Notes |
|---|---|---|---|---|---|---|
| J1 | 1 | 12V IN | 436500200 | C192562 | Molex_Micro-Fit_3.0_43650-0200_1x02_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 5.6 mm tall |
| J2 | 1 | BSPD | 430450400 | C122413 | Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J3 | 1 | IMD | 430450400 | C122413 | Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J4 | 1 | BMS | 430450400 | C122413 | Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J5 | 1 | BRAKE 1 | 436500300 | C503478 | Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 5.6 mm tall |
| J6 | 1 | BRAKE 2 | 436500300 | C503478 | Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 5.6 mm tall |
| J7 | 1 | CURRENT | 430450600 | C127367 | Molex_Micro-Fit_3.0_43045-0600_2x03_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J8 | 1 | BMS IMD RESET | 430451000 | C122421 | Molex_Micro-Fit_3.0_43045-1000_2x05_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J9 | 1 | LAMPS | 430450800 | C122422 | Molex_Micro-Fit_3.0_43045-0800_2x04_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J10 | 1 | TO VCU | 430451200 | C277636 | Molex_Micro-Fit_3.0_43045-1200_2x06_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 9 mm tall |
| J11 | 1 | BRAKE COPY | 436500400 | C277684 | Molex_Micro-Fit_3.0_43650-0400_1x04_P3.00mm_Horizontal | hand-solder: reference prefix J; Micro-Fit 3.0, right angle, through hole; 5.6 mm tall |


Order: tallest last. Through-hole parts go in from the top side, soldered from the bottom; check the footprint's pin 1 against the pinout drawings in the datasheet.

## 4. Not populated

*Nothing marked DNP in the BOM or `parts.toml`.*

## 5. Connector positions

| Ref | Value | Footprint | Side | X (mm) | Y (mm) | Rotation | Pins |
|---|---|---|---|---|---|---|---|
| J1 | 12V IN | Connector_Molex:Molex_Micro-Fit_3.0_43650-0200_1x02_P3.00mm_Horizontal | top | 99 | 8.5 | 0 | 2 |
| J2 | BSPD | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | top | 24.8 | 8.5 | 0 | 4 |
| J3 | IMD | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | top | 52 | 8.5 | 0 | 4 |
| J4 | BMS | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | top | 79.2 | 8.5 | 0 | 4 |
| J5 | BRAKE 1 | Connector_Molex:Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | top | 8.5 | 23.9 | 90 | 3 |
| J6 | BRAKE 2 | Connector_Molex:Molex_Micro-Fit_3.0_43650-0300_1x03_P3.00mm_Horizontal | top | 8.5 | 38.4 | 90 | 3 |
| J7 | CURRENT | Connector_Molex:Molex_Micro-Fit_3.0_43045-0600_2x03_P3.00mm_Horizontal | top | 8.5 | 53.1 | 90 | 6 |
| J8 | BMS IMD RESET | Connector_Molex:Molex_Micro-Fit_3.0_43045-1000_2x05_P3.00mm_Horizontal | top | 70.1 | 91.5 | 180 | 10 |
| J9 | LAMPS | Connector_Molex:Molex_Micro-Fit_3.0_43045-0800_2x04_P3.00mm_Horizontal | top | 103.1 | 91.5 | 180 | 8 |
| J10 | TO VCU | Connector_Molex:Molex_Micro-Fit_3.0_43045-1200_2x06_P3.00mm_Horizontal | top | 31.1 | 91.5 | 180 | 12 |
| J11 | BRAKE COPY | Connector_Molex:Molex_Micro-Fit_3.0_43650-0400_1x04_P3.00mm_Horizontal | top | 8.5 | 70.9 | 90 | 4 |

## 6. Into the enclosure

*No enclosure: run the mech step.*

## 7. Inspection before power

- Compare the board with the renders in `02_assembly/renders/`: every polarised part (diodes, LEDs, ICs, electrolytics) the right way round.
- Solder bridges on the fine-pitch parts; connector pins wetted on the bottom side.
- Measure the rails at the test points before fitting the hand-soldered parts: +12V_IN at J1.1, GND at J1.2, GND at J10.10, GND at J10.11, GND at J11.4, GND at J5.2, GND at J6.2, GND at J7.3, GND at J7.4, GND at J8.10, GND at J8.2, GND at J8.4, GND at J9.5, GND at J9.6, GND at J9.7, GND at TP2.1, GND at TP3.1, VS_I at J7.1, VS_P1 at J5.1, VS_P2 at J6.1.
- SAFE-3: BSPD, IMD and BMS each have their own normally open output, own 5 V supply and own latch; no path back into the shutdown circuit (EV.8.1.4, EV.8.1.5).
- MECH-1: 120 x 100 mm, four M4 holes, locking Micro-Fit 3.0 connectors at the edges.
