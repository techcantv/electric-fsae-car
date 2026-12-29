# Cost estimate: vehicle_controller.kicad_pcb

120.0 x 100.0 mm, 4 layers, HASL (lead-free), 331 parts placed (top), 952 SMT + 0 THT joints. jlcpcb prices of 2026-10-14 (PCB) and 2026-09-09 (assembly), USD, no shipping.

| boards | PCB | assembly | parts | total | per board |
|---|---|---|---|---|---|
| 10 | 50.78 | 161.07 | 456.23 | **668.08** | **66.81** |
| 50 | 109.96 | 246.60 | 1977.10 | **2333.66** | **46.67** |
| 100 | 170.38 | 311.07 | 3685.84 | **4167.29** | **41.67** |

At 10 board(s): PCB = low-volume rate x 1.20 dm² x 10 + fees $14.80 + engineering $25.00 + finish $10.98 for 10 boards; assembly economic: setup $8.18, stencil $1.53, 9520 joints $15.23, loading fees $119.73 (39 extended of 68 unique), X-ray $16.40.

## Biggest costs at 10 board(s)

- **$119.73** feeder loading, 39 extended parts: swap extended parts for basic ones (each saves the loading fee)
- **$73.67** STM32G473VET6 (C730122) x1/board: a cheaper or basic-library alternative, or fewer of them; price ladder drops at higher quantities
- **$71.32** TPS7B6950-Q1 (C132202) x4/board: a cheaper or basic-library alternative, or fewer of them; price ladder drops at higher quantities

## Parts

| part | LCSC | class | per board | unit @10 | unit @50 | unit @100 |
|---|---|---|---|---|---|---|
| STM32G473VET6 (U1) | C730122 | extended | 1 | 7.3666 | 6.4809 | 5.8828 |
| TPS7B6950-Q1 (U5, U6, U7...) | C132202 | extended | 4 | 1.7829 | 1.6472 | 1.6472 |
| FUSE 10A (F1, F2) | C5249699 | extended | 2 | 1.4185 | 1.1309 | 1.1309 |
| BTS7004-1EPP (U9, U10) | C534825 | extended | 2 | 1.2943 | 0.9642 | 0.9642 |
| LM74700-Q1 (U2) | C2941042 | extended | 1 | 1.8531 | 1.6587 | 1.3988 |
| BTS7040-2EPA (U11, U12) | C534839 | extended | 2 | 0.9021 | 0.6913 | 0.6913 |
| TCAN1042V-Q1 (U13, U14) | C485806 | extended | 2 | 0.8482 | 0.6717 | 0.6717 |
| LMR14030-Q1 (U3) | C485817 | extended | 1 | 1.5149 | 1.3531 | 1.1717 |
| FUSE 7.5A (F3) | C5249699 | extended | 1 | 1.4185 | 1.2845 | 1.1309 |
| FUSE 3A (F4) | C5249699 | extended | 1 | 1.4185 | 1.2845 | 1.1309 |
| SHUTDOWN BOARD (J6) | C277636 | extended | 1 | 1.1456 | 1.0442 | 0.8890 |
| BSC014N06NS (Q1) | C113391 | extended | 1 | 1.1187 | 0.9608 | 0.7816 |
| WHEELS + WATER (J8) | C277731 | extended | 1 | 1.1047 | 0.9952 | 0.9952 |
| AP7361C-33E (U4) | C500795 | extended | 1 | 0.9969 | 0.8825 | 0.7534 |
| TRACTIVE BOARD (J10) | C122421 | extended | 1 | 0.8972 | 0.8089 | 0.8089 |
| COCKPIT (J7) | C492352 | extended | 1 | 0.8220 | 0.7321 | 0.6423 |
| microSD (J16) | C49260564 | extended | 1 | 0.7076 | 0.6161 | 0.5279 |
| BAT54S (D9, D10, D11...) | C408389 | extended | 32 | 0.0185 | 0.0153 | 0.0086 |
| BRAKE PRESSURE (J5) | C277684 | extended | 1 | 0.5262 | 0.4707 | 0.4707 |
| APPS1 (J3) | C503478 | extended | 1 | 0.4576 | 0.4200 | 0.4200 |
| APPS2 (J4) | C503478 | extended | 1 | 0.4576 | 0.4200 | 0.4200 |
| BMS CAN (J9) | C127367 | extended | 1 | 0.4429 | 0.3988 | 0.3988 |
| 10uF 50V (C5, C7, C8) | C138687 | extended | 3 | 0.1366 | 0.1179 | 0.1179 |
| LIGHTS (J13) | C3294385 | extended | 1 | 0.3846 | 0.3037 | 0.3037 |
| DISPLAY (J14) | C492351 | extended | 1 | 0.3649 | 0.3649 | 0.2867 |
| PUMP (J11) | C5362472 | extended | 1 | 0.3417 | 0.3417 | 0.2692 |
| FAN (J12) | C5362472 | extended | 1 | 0.3417 | 0.3417 | 0.2692 |
| TLV9001-Q1 (U16) | C19632595 | extended | 1 | 0.3334 | 0.2926 | 0.2419 |
| 22uF 25V (C12, C13, C14) | C309062 | extended | 3 | 0.1076 | 0.0929 | 0.0929 |
| 150k 0.1% (R41, R43, R47...) | C326734 | extended | 10 | 0.0309 | 0.0254 | 0.0223 |
| 10uH 8A (L1) | C408487 | extended | 1 | 0.2863 | 0.2350 | 0.2350 |
| SN74AHCT1G125 (U17, U19) | C7484 | extended | 2 | 0.1314 | 0.1040 | 0.0904 |
| SMDJ18CA (D1) | C2994112 | extended | 1 | 0.2470 | 0.2042 | 0.2042 |
| 100k 0.1% (R40, R42, R46...) | C122538 | extended | 9 | 0.0217 | 0.0170 | 0.0148 |
| USB-C (J15) | C165948 | extended | 1 | 0.1867 | 0.1475 | 0.1475 |
| USBLC6-2SC6 (U18) | C7519 | extended | 1 | 0.1664 | 0.1308 | 0.1308 |
| 8MHz (Y1) | C400090 | extended | 1 | 0.1564 | 0.1263 | 0.1263 |
| 10uF (C15, C16, C17...) | C15850 | basic | 7 | 0.0221 | 0.0167 | 0.0142 |
| 220uF 35V (C3, C4) | C2836441 | extended | 2 | 0.0754 | 0.0618 | 0.0618 |
| PTC 0.1A (F5, F6, F7) | C883116 | extended | 3 | 0.0481 | 0.0373 | 0.0318 |
| 100nF (C1, C6, C9...) | C14663 | basic | 32 | 0.0044 | 0.0034 | 0.0034 |
| NUP2105L (D41, D42) | C14486 | extended | 2 | 0.0697 | 0.0571 | 0.0571 |
| PTC 1.1A (F9, F10) | C2803346 | extended | 2 | 0.0617 | 0.0478 | 0.0478 |
| SMF5.0A (D6, D7, D8...) | C193402 | extended | 4 | 0.0282 | 0.0218 | 0.0218 |
| LM2903B (U15) | C2869804 | extended | 1 | 0.1130 | 0.0886 | 0.0886 |
| 1uF (C18, C21, C24...) | C28323 | basic | 6 | 0.0181 | 0.0123 | 0.0123 |
| 10nF (C31, C32, C35...) | C57112 | basic | 25 | 0.0043 | 0.0034 | 0.0034 |
| 4.7k 0.1% (R38, R39, R44...) | C513565 | extended | 4 | 0.0260 | 0.0206 | 0.0206 |
| SWD (J17) | C41376037 | extended | 1 | 0.0976 | 0.0769 | 0.0769 |
| 4.7uF (C19, C22, C25...) | C107365 | extended | 4 | 0.0242 | 0.0187 | 0.0162 |
| AO3401A (Q3) | C15127 | basic | 1 | 0.0792 | 0.0623 | 0.0623 |
| AO3400A (Q5) | C20917 | basic | 1 | 0.0783 | 0.0620 | 0.0620 |
| green (D5, D36, D37...) | C12624 | extended | 5 | 0.0119 | 0.0119 | 0.0093 |
| PTC 0.5A (F8) | C883126 | extended | 1 | 0.0599 | 0.0599 | 0.0463 |
| 100k (R1, R4, R8...) | C25803 | basic | 29 | 0.0020 | 0.0015 | 0.0015 |
| 22nF (C10, C48, C49...) | C21122 | basic | 9 | 0.0060 | 0.0060 | 0.0046 |
| B5819W (D3, D4) | C8598 | basic | 2 | 0.0236 | 0.0236 | 0.0177 |
| 1nF (C47, C50, C69...) | C1588 | basic | 8 | 0.0055 | 0.0055 | 0.0042 |
| SS54 (D2) | C22452 | basic | 1 | 0.0433 | 0.0433 | 0.0352 |
| 10k (R61, R63, R64...) | C25804 | basic | 21 | 0.0017 | 0.0013 | 0.0013 |
| 4.7k (R9, R10, R12...) | C23162 | basic | 18 | 0.0016 | 0.0016 | 0.0013 |
| 12pF (C88, C89) | C38523 | basic | 2 | 0.0117 | 0.0117 | 0.0117 |
| 47nF (C29, C33, C38...) | C1622 | basic | 4 | 0.0054 | 0.0054 | 0.0054 |
| 1k (R6, R11, R17...) | C21190 | basic | 13 | 0.0015 | 0.0015 | 0.0012 |
| BOOT (SW1) | C318884 | basic | 1 | 0.0197 | 0.0197 | 0.0197 |
| RESET (SW2) | C318884 | basic | 1 | 0.0197 | 0.0197 | 0.0197 |
| 33k (R65, R67, R69...) | C4216 | basic | 11 | 0.0017 | 0.0017 | 0.0013 |
| 600R@100MHz (FB1) | C85833 | extended | 1 | 0.0180 | 0.0180 | 0.0180 |
| 2N7002 (Q2) | C8545 | basic | 1 | 0.0153 | 0.0153 | 0.0153 |
| 60.4 (R107, R108, R110...) | C72998 | extended | 4 | 0.0029 | 0.0029 | 0.0029 |
| 47 (R7, R13, R26...) | C17714 | basic | 4 | 0.0026 | 0.0026 | 0.0026 |
| 220nF (C2) | C64705 | extended | 1 | 0.0082 | 0.0082 | 0.0063 |
| 4.7nF (C93, C96) | C53987 | basic | 2 | 0.0042 | 0.0042 | 0.0042 |
| red (D40) | C2286 | basic | 1 | 0.0077 | 0.0077 | 0.0077 |
| 2.2k (R83, R85, R87...) | C4190 | basic | 4 | 0.0015 | 0.0015 | 0.0015 |
| 100 (R99, R121, R126...) | C22775 | basic | 4 | 0.0014 | 0.0014 | 0.0014 |
| 5.1k (R133, R134) | C23186 | basic | 2 | 0.0015 | 0.0015 | 0.0015 |
| 22k (R2) | C31850 | basic | 1 | 0.0020 | 0.0020 | 0.0020 |
| 49.9k (R3) | C23184 | basic | 1 | 0.0022 | 0.0022 | 0.0022 |
| 17.4k (R5) | C22819 | extended | 1 | 0.0017 | 0.0017 | 0.0017 |
| 14.3k (R59) | C2933145 | extended | 1 | 0.0016 | 0.0016 | 0.0016 |
| 2.2M (R60) | C22938 | extended | 1 | 0.0018 | 0.0018 | 0.0018 |
| 4.99k (R125) | C23046 | basic | 1 | 0.0015 | 0.0015 | 0.0015 |
| 22 (R140) | C23345 | basic | 1 | 0.0014 | 0.0014 | 0.0014 |
| +12V IN (J1) | - | unknown | 1 | - | - | - |
| 0V IN (J2) | - | unknown | 1 | - | - | - |

## Findings

- [low] cost.no-price: +12V IN (J1): no LCSC number, counted at $0
- [low] cost.no-price: 0V IN (J2): no LCSC number, counted at $0
- [low] cost.hand-solder: 18 parts soldered by hand, not by the assembler: F1, F2, F3, F4, J1, J10, J11, J12, J13, J14, J2, J3, J4, J5, J6, J7, J8, J9 (bought, so in the parts cost; no assembly fee)
- [low] cost.standard-assembly: At 100 boards: the standard assembly service, because the economic one does not take more than 50 boards
- [low] cost.pcb-oversize: Board 120.0 x 100.0 mm is above 100 x 100: no special offer at 5/10 pieces

## Notes

- Shipping and tax are not included.
- Below 5 boards the PCB price is the 5-piece price (the minimum order).
- The economic assembly service takes 2 to 50 boards; one board is priced as one.
- Parts: catalogue unit price at (boards x per board); JLCPCB's attrition and minimum per reel are ignored.
- Lines without an LCSC number or not in the parts database count $0 (see cost.no-price) and pay the extended-part loading fee.
- PCB prices sampled 2026-10-14 on https://cart.jlcpcb.com/quote; assembly fees from https://jlcpcb.com/help/article/pcb-assembly-price.
