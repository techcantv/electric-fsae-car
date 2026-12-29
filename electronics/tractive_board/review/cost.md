# Cost estimate: tractive_board.kicad_pcb

120.0 x 100.0 mm, 4 layers, HASL (lead-free), 267 parts placed (bottom, top), 793 SMT + 0 THT joints. jlcpcb prices of 2026-10-14 (PCB) and 2026-09-09 (assembly), USD, no shipping.

| boards | PCB | assembly | parts | total | per board |
|---|---|---|---|---|---|
| 5 | 43.38 | 209.02 | 316.78 | **569.18** | **113.84** |
| 10 | 50.78 | 215.37 | 583.12 | **849.27** | **84.93** |
| 30 | 80.37 | 240.74 | 1571.87 | **1892.98** | **63.10** |

At 5 board(s): PCB = low-volume rate x 1.20 dm² x 5 + fees $7.40 + engineering $25.00 + finish $10.98 for 5 boards; assembly standard (double-side): setup $51.12, stencil $16.42, 3965 joints $6.34, loading fees $134.64 (60 extended of 88 unique).

## Biggest costs at 5 board(s)

- **$134.64** feeder loading, 60 extended parts: swap extended parts for basic ones (each saves the loading fee)
- **$67.54** assembly setup + stencil (standard (double-side)): single-side assembly uses the economic service
- **$60.63** TPS1H100A (C478465) x4/board: a cheaper or basic-library alternative, or fewer of them; price ladder drops at higher quantities

## Parts

| part | LCSC | class | per board | unit @5 | unit @10 | unit @30 |
|---|---|---|---|---|---|---|
| TPS1H100A (U15, U16, U131...) | C478465 | extended | 4 | 3.0313 | 2.7029 | 2.3679 |
| AMC3330 (U5, U6) | C2999368 | extended | 2 | 4.7583 | 4.7583 | 4.4360 |
| G2RG-2A4 DC12 (K1, K3) | C6951766 | extended | 2 | 2.8532 | 2.8532 | 2.5803 |
| UCC12040 (U154) | C5216535 | extended | 1 | 5.6769 | 4.8534 | 4.3631 |
| TPS3808G01 (U11) | C130062 | extended | 1 | 4.1425 | 3.5640 | 3.0166 |
| ISO1042 (U153) | C1848126 | extended | 1 | 3.2552 | 2.8826 | 2.6506 |
| G2RL-2 DC12 (K2) | C61458 | extended | 1 | 2.9741 | 2.5329 | 2.0721 |
| AMC1311B (U155) | C783598 | extended | 1 | 2.7012 | 2.3564 | 2.1130 |
| SQD50P06-15L (Q1, Q2) | C3281500 | extended | 2 | 0.9756 | 0.9756 | 0.9135 |
| LM4040-2.5 (U8, U100, U120) | C460607 | extended | 3 | 0.5311 | 0.4624 | 0.4624 |
| TLV1701 (U101, U121) | C130035 | extended | 2 | 0.7467 | 0.7467 | 0.6536 |
| SIGNALS (J3) | C485572 | extended | 1 | 1.0573 | 0.8841 | 0.7975 |
| LAMP (J4, J9) | C293362 | extended | 2 | 0.3886 | 0.3886 | 0.3194 |
| TPS7B6950 (U1) | C108469 | extended | 1 | 0.6962 | 0.5540 | 0.4837 |
| RELAYS (J2) | C234188 | extended | 1 | 0.6177 | 0.5181 | 0.4739 |
| BSP89 (Q100) | C534585 | extended | 1 | 0.5409 | 0.4315 | 0.3775 |
| TJA1051T/3 (U150) | C38695 | extended | 1 | 0.5409 | 0.4462 | 0.3792 |
| LMR16006X (U2) | C87080 | extended | 1 | 0.5311 | 0.4396 | 0.3759 |
| 74HC4060 (U14, U130) | C5649 | extended | 2 | 0.2367 | 0.2367 | 0.1841 |
| TLV9064 (U7) | C388176 | extended | 1 | 0.4037 | 0.3138 | 0.2746 |
| SEVCON (J8) | C293503 | extended | 1 | 0.4014 | 0.4014 | 0.4014 |
| BSS123 (Q3, Q4, Q5...) | C513249 | extended | 5 | 0.0786 | 0.0621 | 0.0540 |
| SHUTDOWN (J1) | C277721 | extended | 1 | 0.3726 | 0.2909 | 0.2501 |
| VEHICLE (J6) | C471417 | extended | 1 | 0.3316 | 0.3316 | 0.3316 |
| 10uF 50V (C1, C5) | C138687 | extended | 2 | 0.1576 | 0.1576 | 0.1366 |
| 100k 0.1% 1206 (R103, R104, R123...) | C728669 | extended | 4 | 0.0764 | 0.0764 | 0.0657 |
| 5A slow (F5) | C66503 | extended | 1 | 0.2979 | 0.2979 | 0.2979 |
| 10nF C0G (C10, C22, C30...) | C85973 | extended | 8 | 0.0347 | 0.0347 | 0.0278 |
| 332k 0.1% 0805 (R10, R11, R12...) | C2681637 | extended | 8 | 0.0337 | 0.0337 | 0.0264 |
| 3A (F6) | C13982 | extended | 1 | 0.2206 | 0.2206 | 0.2206 |
| PACK (J5) | C293502 | extended | 1 | 0.1952 | 0.1952 | 0.1952 |
| BSS131 (Q120) | C151498 | extended | 1 | 0.1909 | 0.1909 | 0.1909 |
| SMCJ24A (D1, D4) | C2996490 | extended | 2 | 0.0883 | 0.0883 | 0.0822 |
| 10k 0.1% (R14, R20, R21...) | C95204 | extended | 7 | 0.0251 | 0.0251 | 0.0202 |
| LM2901B (U9) | C20345483 | extended | 1 | 0.1690 | 0.1690 | 0.1690 |
| 22.1k 0.1% (R22, R23, R42...) | C723484 | extended | 4 | 0.0412 | 0.0412 | 0.0322 |
| 100nF (C2, C4, C6...) | C14663 | basic | 37 | 0.0044 | 0.0044 | 0.0034 |
| 74HC14 (U10, U152) | C5605 | basic | 2 | 0.0729 | 0.0729 | 0.0576 |
| PRECHARGE R (J7) | C234186 | extended | 1 | 0.1437 | 0.1437 | 0.1437 |
| 22uF (C7, C8) | C12891 | basic | 2 | 0.0628 | 0.0628 | 0.0628 |
| 74HC32 (U151) | C5632 | extended | 1 | 0.1139 | 0.1139 | 0.1139 |
| TLV9062 (U156) | C398355 | extended | 1 | 0.1137 | 0.1137 | 0.1137 |
| 74HC74 (U12) | C27597 | extended | 1 | 0.1115 | 0.1115 | 0.1115 |
| 74HC00 (U13) | C5586 | extended | 1 | 0.1048 | 0.1048 | 0.1048 |
| 1nF C0G (C13, C15, C16...) | C163508 | extended | 14 | 0.0071 | 0.0071 | 0.0071 |
| ESDCAN24 (D150, D153) | C2937021 | extended | 2 | 0.0425 | 0.0425 | 0.0425 |
| 22uH (L1) | C68434 | extended | 1 | 0.0764 | 0.0764 | 0.0764 |
| LTV-817S-C (U122) | C109227 | basic | 1 | 0.0747 | 0.0747 | 0.0747 |
| 10uF (C3, C156, C158) | C15850 | basic | 3 | 0.0221 | 0.0221 | 0.0221 |
| 1.8k bead (FB51, FB52, FB61...) | C76888 | extended | 4 | 0.0166 | 0.0166 | 0.0166 |
| BZT52C12 (D2, D3, D100...) | C173429 | extended | 4 | 0.0161 | 0.0161 | 0.0161 |
| BAT54 (D9, D151, D152) | C85084 | extended | 3 | 0.0179 | 0.0179 | 0.0179 |
| BZT52C24 (D14, D16, D18) | C173422 | extended | 3 | 0.0156 | 0.0156 | 0.0156 |
| 1uF (C11, C17, C31...) | C15849 | basic | 5 | 0.0087 | 0.0087 | 0.0087 |
| SMAJ24A (D101) | C113962 | extended | 1 | 0.0406 | 0.0406 | 0.0406 |
| red (D102, D103, D104) | C84256 | basic | 3 | 0.0133 | 0.0133 | 0.0133 |
| SS36 (D5) | C16015 | extended | 1 | 0.0380 | 0.0380 | 0.0380 |
| BZT52C5V1 (D13, D131) | C173407 | extended | 2 | 0.0188 | 0.0188 | 0.0188 |
| green (D6, D10, D11) | C12624 | extended | 3 | 0.0119 | 0.0119 | 0.0119 |
| 1N4148W (D15, D17, D19) | C81598 | basic | 3 | 0.0122 | 0.0122 | 0.0122 |
| BAV99 (D7, D8, D154) | C2500 | basic | 3 | 0.0106 | 0.0106 | 0.0106 |
| 4.02k 0.1% (R50) | C705781 | extended | 1 | 0.0321 | 0.0321 | 0.0321 |
| 40.2k 0.1% (R54) | C723489 | extended | 1 | 0.0311 | 0.0311 | 0.0311 |
| 37.4k 0.1% (R52) | C326727 | extended | 1 | 0.0301 | 0.0301 | 0.0301 |
| 10k (R1, R3, R6...) | C25804 | basic | 16 | 0.0017 | 0.0017 | 0.0017 |
| 100k (R4, R61, R62...) | C25803 | basic | 14 | 0.0020 | 0.0020 | 0.0020 |
| 8.66k 0.1% (R51) | C861591 | extended | 1 | 0.0288 | 0.0288 | 0.0288 |
| 47k 1206 (R100, R101, R120...) | C25833 | extended | 5 | 0.0045 | 0.0045 | 0.0045 |
| 270pF C0G (C151, C152) | C501846 | extended | 2 | 0.0100 | 0.0100 | 0.0100 |
| 1k (R24, R44, R80...) | C21190 | basic | 10 | 0.0015 | 0.0015 | 0.0015 |
| BAT54C (D130) | C37704 | extended | 1 | 0.0121 | 0.0121 | 0.0121 |
| 100pF C0G (C173, C174) | C14858 | basic | 2 | 0.0049 | 0.0049 | 0.0049 |
| MMBT3904 (Q101) | C20526 | basic | 1 | 0.0103 | 0.0103 | 0.0103 |
| 1.6k 1206 (R110, R111) | C17896 | extended | 2 | 0.0048 | 0.0048 | 0.0048 |
| red 0603 (D12) | C2286 | basic | 1 | 0.0077 | 0.0077 | 0.0077 |
| 2.2k (R7, R55, R70...) | C4190 | basic | 5 | 0.0015 | 0.0015 | 0.0015 |
| 33k 1206 (R130, R131) | C18004 | extended | 2 | 0.0045 | 0.0045 | 0.0045 |
| 120 1206 (R150, R153) | C17909 | basic | 2 | 0.0043 | 0.0043 | 0.0043 |
| 4.7k (R2, R84, R85) | C23162 | basic | 3 | 0.0016 | 0.0016 | 0.0016 |
| 49.9k (R68, R135) | C23184 | basic | 2 | 0.0022 | 0.0022 | 0.0022 |
| 9.31k (R105, R125) | C23126 | extended | 2 | 0.0018 | 0.0018 | 0.0018 |
| 470k (R106, R126) | C23178 | basic | 2 | 0.0016 | 0.0016 | 0.0016 |
| 47k (R133) | C25819 | basic | 1 | 0.0033 | 0.0033 | 0.0033 |
| 1.65k (R140, R142) | C22845 | extended | 2 | 0.0017 | 0.0017 | 0.0017 |
| 54.9k (R5) | C23077 | extended | 1 | 0.0017 | 0.0017 | 0.0017 |
| 22.6k (R57) | C22959 | extended | 1 | 0.0016 | 0.0016 | 0.0016 |
| 2.2M (R59) | C22938 | extended | 1 | 0.0018 | 0.0018 | 0.0018 |
| 6.2k (R63) | C4260 | basic | 1 | 0.0018 | 0.0018 | 0.0018 |
| 26.7k (R67) | C22923 | extended | 1 | 0.0026 | 0.0026 | 0.0026 |
| 499 (R81, R83) | C23065 | extended | 2 | 0.0015 | 0.0015 | 0.0015 |
| 75k (R102, R122) | C23242 | basic | 2 | 0.0014 | 0.0014 | 0.0014 |
| 1M (R108) | C22935 | basic | 1 | 0.0016 | 0.0016 | 0.0016 |
| 100 (R109, R161) | C22775 | basic | 2 | 0.0014 | 0.0014 | 0.0014 |
| 24.3k (R134) | C23348 | extended | 1 | 0.0017 | 0.0017 | 0.0017 |
| 22k (R137) | C31850 | basic | 1 | 0.0020 | 0.0020 | 0.0020 |
| 3.9k (R151, R152) | C23018 | basic | 2 | 0.0015 | 0.0015 | 0.0015 |
| 15k (R155) | C22809 | basic | 1 | 0.0024 | 0.0024 | 0.0024 |
| 24.9k (R159, R160) | C25962 | extended | 2 | 0.0015 | 0.0015 | 0.0015 |
| PV 4A 1000V DC (F1) | - | unknown | 1 | - | - | - |
| PV 1A 1000V DC (F2, F4) | - | unknown | 2 | - | - | - |
| PV 6A 1000V DC (F3) | - | unknown | 1 | - | - | - |

## Findings

- [low] cost.no-price: PV 4A 1000V DC (F1): no LCSC number, counted at $0
- [low] cost.no-price: PV 1A 1000V DC (F2, F4): no LCSC number, counted at $0
- [low] cost.no-price: PV 6A 1000V DC (F3): no LCSC number, counted at $0
- [low] cost.hand-solder: 16 parts soldered by hand, not by the assembler: F1, F2, F3, F4, J1, J2, J3, J4, J5, J6, J7, J8, J9, K1, K2, K3 (bought, so in the parts cost; no assembly fee)
- [low] cost.two-side: Parts on both sides: standard double-side assembly (setup $51.12 + stencil $16.42, loading fee on every part) instead of economic
- [low] cost.pcb-oversize: Board 120.0 x 100.0 mm is above 100 x 100: no special offer at 5/10 pieces

## Notes

- Shipping and tax are not included.
- Below 5 boards the PCB price is the 5-piece price (the minimum order).
- The economic assembly service takes 2 to 50 boards; one board is priced as one.
- Parts: catalogue unit price at (boards x per board); JLCPCB's attrition and minimum per reel are ignored.
- Lines without an LCSC number or not in the parts database count $0 (see cost.no-price) and pay the extended-part loading fee.
- PCB prices sampled 2026-10-14 on https://cart.jlcpcb.com/quote; assembly fees from https://jlcpcb.com/help/article/pcb-assembly-price.
