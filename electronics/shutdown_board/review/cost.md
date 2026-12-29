# Cost estimate: fsae_ev_shutdown_board.kicad_pcb

120.0 x 100.0 mm, 4 layers, HASL (lead-free), 308 parts placed (top), 903 SMT + 36 THT joints. jlcpcb prices of 2026-10-14 (PCB) and 2026-09-09 (assembly), USD, no shipping.

| boards | PCB | assembly | parts | total | per board |
|---|---|---|---|---|---|
| 10 | 50.78 | 261.95 | 388.51 | **701.24** | **70.12** |
| 50 | 109.96 | 441.76 | 1666.88 | **2218.60** | **44.37** |
| 100 | 170.38 | 512.79 | 3156.92 | **3840.09** | **38.40** |

At 10 board(s): PCB = low-volume rate x 1.20 dm² x 10 + fees $14.80 + engineering $25.00 + finish $10.98 for 10 boards; assembly economic: setup $8.18, stencil $1.53, 9030 joints $14.45, loading fees $162.71 (53 extended of 67 unique), THT $9.48, X-ray $65.60.

## Biggest costs at 10 board(s)

- **$162.71** feeder loading, 53 extended parts: swap extended parts for basic ones (each saves the loading fee)
- **$74.51** G2RL-1A-E DC12 (C1564126) x6/board: a cheaper or basic-library alternative, or fewer of them; price ladder drops at higher quantities
- **$65.60** X-ray, 4 leadless parts: leaded packages (SOIC, TQFP) instead of QFN/BGA where speed allows

## Parts

| part | LCSC | class | per board | unit @10 | unit @50 | unit @100 |
|---|---|---|---|---|---|---|
| G2RL-1A-E DC12 (K1, K2, K3...) | C1564126 | extended | 6 | 1.2418 | 1.0637 | 0.9836 |
| TLV9024 (U12, U13, U14...) | C3658714 | extended | 4 | 1.2452 | 1.1325 | 1.1325 |
| TLV9022 (U22, U23) | C3658791 | extended | 2 | 1.6685 | 1.3106 | 1.3106 |
| MAX809L (U30, U31, U32...) | C143595 | extended | 4 | 0.6472 | 0.5622 | 0.5622 |
| SZNUD3124 (Q1, Q2, Q3...) | C233433 | extended | 6 | 0.3105 | 0.2664 | 0.2468 |
| 100nF C0G (C46, C47, C48...) | C97946 | extended | 9 | 0.1553 | 0.1301 | 0.1077 |
| NCV4264-2C (U1, U2, U3...) | C513030 | extended | 4 | 0.3301 | 0.2680 | 0.2680 |
| BTS5200-4EKA (U28) | C534815 | extended | 1 | 1.2044 | 1.0606 | 0.8988 |
| TO VCU (J10) | C277636 | extended | 1 | 1.1456 | 1.0442 | 0.8890 |
| TLE4250-2G (U5, U6, U7) | C976300 | extended | 3 | 0.3694 | 0.3073 | 0.3073 |
| BMS IMD RESET (J8) | C122421 | extended | 1 | 0.8972 | 0.8089 | 0.8089 |
| 74HC74 (U18, U19, U20...) | C547153 | extended | 5 | 0.1388 | 0.1218 | 0.1005 |
| FDD5614P (Q7) | C236892 | extended | 1 | 0.6684 | 0.5736 | 0.4788 |
| 5.6V 1.5W (D3, D4, D5...) | C20555 | extended | 4 | 0.1620 | 0.1128 | 0.1128 |
| 10uF 50V (C1, C2, C92) | C432929 | extended | 3 | 0.2100 | 0.1775 | 0.1775 |
| BRAKE COPY (J11) | C277684 | extended | 1 | 0.5262 | 0.4707 | 0.4707 |
| LAMPS (J9) | C122422 | extended | 1 | 0.5164 | 0.4690 | 0.4690 |
| 74HCS244 (U29) | C2864779 | extended | 1 | 0.5050 | 0.4429 | 0.3922 |
| 12V IN (J1) | C192562 | extended | 1 | 0.4903 | 0.4445 | 0.4445 |
| BRAKE 1 (J5) | C503478 | extended | 1 | 0.4576 | 0.4200 | 0.4200 |
| BRAKE 2 (J6) | C503478 | extended | 1 | 0.4576 | 0.4200 | 0.4200 |
| CURRENT (J7) | C127367 | extended | 1 | 0.4429 | 0.3988 | 0.3988 |
| 2.2uF (C4, C7, C10...) | C125847 | extended | 7 | 0.0589 | 0.0432 | 0.0432 |
| 74HC10 (U26) | C6816 | extended | 1 | 0.3924 | 0.3172 | 0.3172 |
| BSPD (J2) | C122413 | extended | 1 | 0.3373 | 0.3373 | 0.2618 |
| IMD (J3) | C122413 | extended | 1 | 0.3373 | 0.3373 | 0.2618 |
| BMS (J4) | C122413 | extended | 1 | 0.3373 | 0.3373 | 0.2618 |
| MCP6002 (U8) | C125816 | extended | 1 | 0.3105 | 0.2713 | 0.2239 |
| BAV199 (D7, D8, D9...) | C40919 | extended | 9 | 0.0326 | 0.0252 | 0.0210 |
| 74HC1G14 (U34, U35, U36) | C426700 | extended | 3 | 0.0968 | 0.0661 | 0.0661 |
| 1uF (C61, C67, C72...) | C559769 | extended | 7 | 0.0380 | 0.0242 | 0.0242 |
| 74HC4060 (U24) | C5649 | extended | 1 | 0.2367 | 0.1841 | 0.1841 |
| 74HC02 (U16, U17) | C5588 | extended | 2 | 0.1131 | 0.0885 | 0.0760 |
| 5A (F1) | C48467 | extended | 1 | 0.2077 | 0.1597 | 0.1597 |
| 100nF (C3, C6, C9...) | C14663 | basic | 42 | 0.0044 | 0.0034 | 0.0029 |
| 100 1W (R2, R3, R4...) | C35218 | extended | 4 | 0.0340 | 0.0273 | 0.0273 |
| 19.6k 0.1% (R43, R56) | C855670 | extended | 2 | 0.0653 | 0.0522 | 0.0522 |
| SMCJ24CA (D1) | C78430 | extended | 1 | 0.1149 | 0.0925 | 0.0925 |
| 74HC00 (U27) | C5586 | extended | 1 | 0.1048 | 0.0827 | 0.0827 |
| 10k 0.1% (R32, R42, R46...) | C95204 | extended | 4 | 0.0251 | 0.0202 | 0.0202 |
| 10uF (C5, C8, C11...) | C15850 | basic | 4 | 0.0221 | 0.0167 | 0.0167 |
| 10nF (C18, C22, C31...) | C100042 | extended | 22 | 0.0033 | 0.0024 | 0.0024 |
| BAT54 (D18, D19, D21...) | C85084 | extended | 4 | 0.0179 | 0.0179 | 0.0179 |
| 4.7uF (C42) | C354262 | extended | 1 | 0.0715 | 0.0512 | 0.0512 |
| 47k (R58, R59, R62...) | C25819 | basic | 21 | 0.0033 | 0.0030 | 0.0030 |
| green (D101, D102, D103...) | C2986059 | extended | 4 | 0.0168 | 0.0168 | 0.0168 |
| 11.8k 0.1% (R35, R37) | C861089 | extended | 2 | 0.0304 | 0.0304 | 0.0249 |
| 23.2k 0.1% (R48, R50) | C861768 | extended | 2 | 0.0304 | 0.0304 | 0.0251 |
| 37.4k 0.1% (R31, R45) | C326727 | extended | 2 | 0.0301 | 0.0301 | 0.0244 |
| 10k (R1, R7, R9...) | C25804 | basic | 32 | 0.0017 | 0.0013 | 0.0013 |
| 1M 0.1% (R40, R53) | C335092 | extended | 2 | 0.0254 | 0.0254 | 0.0254 |
| 6.2V (D11, D12, D13) | C173405 | extended | 3 | 0.0166 | 0.0166 | 0.0166 |
| 26.7k 0.1% (R36) | C728587 | extended | 1 | 0.0417 | 0.0417 | 0.0326 |
| 3.57k 0.1% (R49) | C861380 | extended | 1 | 0.0391 | 0.0391 | 0.0391 |
| 1k (R15, R17, R18...) | C21190 | basic | 24 | 0.0015 | 0.0012 | 0.0012 |
| BAT54A (D25, D26) | C130910 | extended | 2 | 0.0177 | 0.0177 | 0.0177 |
| MMBT3904 (Q8, Q10) | C81464 | extended | 2 | 0.0162 | 0.0162 | 0.0162 |
| BAT54C (D16, D17) | C37704 | extended | 2 | 0.0121 | 0.0121 | 0.0121 |
| MMBT3906 (Q9) | C53444 | extended | 1 | 0.0175 | 0.0175 | 0.0175 |
| 1nF (C63, C65, C69...) | C100040 | extended | 4 | 0.0042 | 0.0042 | 0.0042 |
| 12V (D2) | C173429 | extended | 1 | 0.0161 | 0.0161 | 0.0161 |
| 4.7k (R30, R91, R92...) | C23162 | basic | 6 | 0.0016 | 0.0016 | 0.0016 |
| 1k 1206 (R99, R101) | C4410 | basic | 2 | 0.0047 | 0.0047 | 0.0047 |
| 100k (R6, R8, R10...) | C25803 | basic | 4 | 0.0020 | 0.0020 | 0.0020 |
| 22k (R44, R57, R80) | C31850 | basic | 3 | 0.0020 | 0.0020 | 0.0020 |
| 47nF (C26, C28) | C107093 | extended | 2 | 0.0023 | 0.0023 | 0.0023 |
| 1M (R33, R38, R47) | C22935 | basic | 3 | 0.0016 | 0.0016 | 0.0016 |
| 1.2k 1206 (R78) | C17891 | extended | 1 | 0.0047 | 0.0047 | 0.0047 |
| 1.5k (R20, R22) | C22843 | basic | 2 | 0.0015 | 0.0015 | 0.0015 |
| 45.3k (R21) | C227910 | extended | 1 | 0.0033 | 0.0033 | 0.0033 |
| 8.06k (R83) | C131052 | extended | 1 | 0.0027 | 0.0027 | 0.0027 |
| 4.7M (R51) | C123423 | extended | 1 | 0.0017 | 0.0017 | 0.0017 |
| 13.3k (R70) | C185373 | extended | 1 | 0.0017 | 0.0017 | 0.0017 |
| 16.5k (R82) | C22812 | extended | 1 | 0.0016 | 0.0016 | 0.0016 |
| 73.2k (R85) | C14890 | extended | 1 | 0.0019 | 0.0019 | 0.0019 |
| 2.2k (R67) | C4190 | basic | 1 | 0.0015 | 0.0015 | 0.0015 |
| 75k (R81) | C23242 | basic | 1 | 0.0014 | 0.0014 | 0.0014 |
| 150k (R86) | C22807 | basic | 1 | 0.0015 | 0.0015 | 0.0015 |

## Findings

- [low] cost.hand-solder: 11 parts soldered by hand, not by the assembler: J1, J10, J11, J2, J3, J4, J5, J6, J7, J8, J9 (bought, so in the parts cost; no assembly fee)
- [low] cost.standard-assembly: At 100 boards: the standard assembly service, because the economic one does not take more than 50 boards
- [low] cost.pcb-oversize: Board 120.0 x 100.0 mm is above 100 x 100: no special offer at 5/10 pieces

## Notes

- Shipping and tax are not included.
- Below 5 boards the PCB price is the 5-piece price (the minimum order).
- The economic assembly service takes 2 to 50 boards; one board is priced as one.
- Parts: catalogue unit price at (boards x per board); JLCPCB's attrition and minimum per reel are ignored.
- Lines without an LCSC number or not in the parts database count $0 (see cost.no-price) and pay the extended-part loading fee.
- PCB prices sampled 2026-10-14 on https://cart.jlcpcb.com/quote; assembly fees from https://jlcpcb.com/help/article/pcb-assembly-price.
