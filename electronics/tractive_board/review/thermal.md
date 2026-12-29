# Thermal review: tractive_board.kicad_pcb

3.39 W in total (0.20 W in copper, 3.18 W in parts) · ambient 60 °C, none enclosure (air 60 °C) · board copper peaks at 91 °C on F.Cu · 0 high, 79 medium, 7 low

| part | value | loss (W) | basis | board (°C) | part (°C) | limit (°C) | margin (K) |
|---|---|---|---|---|---|---|---|
| Q100 | BSP89 | 0.360 | parts.toml power_w | 91 | 96 | 140 | 44 |
| K3 | G2RG-2A4 DC12 | 0.270 | parts.toml power_w | 80 | 88 | 85 | -3 |
| U154 | UCC12040 | 0.220 | parts.toml power_w | 84 | 91 | 125 | 34 |
| U2 | LMR16006X | 0.180 | parts.toml power_w | 83 | 94 | 125 | 31 |
| U5 | AMC3330 | 0.170 | parts.toml power_w | 74 | 80 | 125 | 45 |
| U6 | AMC3330 | 0.170 | parts.toml power_w | 88 | 94 | 125 | 31 |
| U1 | TPS7B6950 | 0.130 | parts.toml power_w | 72 | 74 | 140 | 66 |
| K2 | G2RL-2 DC12 | 0.130 | parts.toml power_w | 81 | 85 | 100 | 15 |
| U150 | TJA1051T/3 | 0.130 | parts.toml power_w | 76 | 81 | 125 | 44 |
| U153 | ISO1042 | 0.130 | parts.toml power_w | 82 | 86 | 125 | 39 |
| D5 | SS36 | 0.090 | parts.toml power_w | 81 | 82 | 125 | 42 |
| U155 | AMC1311B | 0.080 | parts.toml power_w | 85 | 88 | 125 | 37 |
| R130 | 33k 1206 | 0.076 | parts.toml power_w | 90 | 93 | 125 | 32 |
| R131 | 33k 1206 | 0.076 | parts.toml power_w | 91 | 93 | 125 | 32 |
| R110 | 1.6k 1206 | 0.062 | parts.toml power_w | 80 | 82 | 125 | 43 |
| R111 | 1.6k 1206 | 0.062 | parts.toml power_w | 81 | 83 | 125 | 42 |
| U132 | TPS1H100A | 0.050 | parts.toml power_w | 75 | 76 | 140 | 64 |
| U131 | TPS1H100A | 0.050 | parts.toml power_w | 74 | 75 | 140 | 65 |
| U15 | TPS1H100A | 0.050 | parts.toml power_w | 72 | 72 | 140 | 68 |
| U16 | TPS1H100A | 0.050 | parts.toml power_w | 72 | 73 | 140 | 67 |
| R100 | 47k 1206 | 0.042 | parts.toml power_w | 80 | 82 | 125 | 44 |
| R121 | 47k 1206 | 0.042 | parts.toml power_w | 88 | 90 | 125 | 35 |
| R120 | 47k 1206 | 0.042 | parts.toml power_w | 86 | 88 | 125 | 37 |
| R154 | 47k 1206 | 0.042 | parts.toml power_w | 84 | 85 | 125 | 40 |
| R101 | 47k 1206 | 0.042 | parts.toml power_w | 80 | 82 | 125 | 43 |
| Q1 | SQD50P06-15L | 0.030 | parts.toml power_w | 70 | 70 | 150 | 80 |
| L1 | 22uH | 0.030 | parts.toml power_w | 79 | 79 | 125 | 46 |
| Q2 | SQD50P06-15L | 0.030 | parts.toml power_w | 77 | 77 | 150 | 73 |
| D101 | SMAJ24A | 0.020 | parts.toml power_w | 84 | 84 | 125 | 40 |
| U7 | TLV9064 | 0.020 | parts.toml power_w | 72 | 73 | 125 | 52 |
| D102 | red | 0.020 | Vf·If (2 V x 10.0 mA) | 79 | 80 | 85 | 5 |
| D103 | red | 0.020 | Vf·If (2 V x 10.0 mA) | 79 | 80 | 85 | 5 |
| D104 | red | 0.020 | Vf·If (2 V x 10.0 mA) | 78 | 79 | 85 | 6 |
| U9 | LM2901B | 0.010 | parts.toml power_w | 71 | 72 | 125 | 53 |
| U156 | TLV9062 | 0.010 | parts.toml power_w | 77 | 77 | 125 | 48 |
| R2 | 4.7k | 0.005 | V²/R (5 V across 4700 Ω) | 70 | 70 | 155 | 85 |
| D7 | BAV99 | 0.005 | parts.toml power_w | 73 | 73 | 125 | 52 |
| U8 | LM4040-2.5 | 0.005 | parts.toml power_w | 71 | 71 | 125 | 54 |
| D1 | SMCJ24A | 0.005 | parts.toml power_w | 70 | 70 | 125 | 55 |
| D8 | BAV99 | 0.005 | parts.toml power_w | 73 | 73 | 125 | 52 |
| D4 | SMCJ24A | 0.005 | parts.toml power_w | 77 | 77 | 125 | 48 |
| D3 | BZT52C12 | 0.005 | parts.toml power_w | 75 | 75 | 125 | 50 |
| Q101 | MMBT3904 | 0.005 | parts.toml power_w | 87 | 88 | 125 | 37 |
| D13 | BZT52C5V1 | 0.005 | parts.toml power_w | 71 | 71 | 125 | 54 |
| D2 | BZT52C12 | 0.005 | parts.toml power_w | 70 | 70 | 125 | 54 |
| D130 | BAT54C | 0.005 | parts.toml power_w | 76 | 76 | 125 | 49 |
| D15 | 1N4148W | 0.005 | parts.toml power_w | 72 | 73 | 125 | 52 |
| D17 | 1N4148W | 0.005 | parts.toml power_w | 75 | 75 | 125 | 50 |
| D150 | ESDCAN24 | 0.005 | parts.toml power_w | 73 | 73 | 125 | 52 |
| U121 | TLV1701 | 0.005 | parts.toml power_w | 81 | 81 | 125 | 44 |
| U122 | LTV-817S-C | 0.005 | parts.toml power_w | 83 | 83 | 100 | 17 |
| U14 | 74HC4060 | 0.005 | parts.toml power_w | 70 | 70 | 125 | 55 |
| D152 | BAT54 | 0.005 | parts.toml power_w | 73 | 73 | 125 | 52 |
| D151 | BAT54 | 0.005 | parts.toml power_w | 74 | 74 | 125 | 51 |
| U12 | 74HC74 | 0.005 | parts.toml power_w | 70 | 70 | 125 | 54 |
| Q4 | BSS123 | 0.005 | parts.toml power_w | 75 | 75 | 125 | 50 |
| D9 | BAT54 | 0.005 | parts.toml power_w | 71 | 71 | 125 | 54 |
| U152 | 74HC14 | 0.005 | parts.toml power_w | 73 | 74 | 125 | 52 |
| U100 | LM4040-2.5 | 0.005 | parts.toml power_w | 74 | 75 | 125 | 50 |
| U10 | 74HC14 | 0.005 | parts.toml power_w | 70 | 70 | 125 | 55 |
| D120 | BZT52C12 | 0.005 | parts.toml power_w | 84 | 84 | 125 | 41 |
| Q5 | BSS123 | 0.005 | parts.toml power_w | 75 | 76 | 125 | 49 |
| U13 | 74HC00 | 0.005 | parts.toml power_w | 71 | 71 | 125 | 54 |
| Q3 | BSS123 | 0.005 | parts.toml power_w | 73 | 73 | 125 | 52 |
| D153 | ESDCAN24 | 0.005 | parts.toml power_w | 80 | 80 | 125 | 45 |
| U101 | TLV1701 | 0.005 | parts.toml power_w | 73 | 74 | 125 | 52 |
| U151 | 74HC32 | 0.005 | parts.toml power_w | 74 | 74 | 125 | 51 |
| U120 | LM4040-2.5 | 0.005 | parts.toml power_w | 82 | 83 | 125 | 42 |
| D19 | 1N4148W | 0.005 | parts.toml power_w | 75 | 76 | 125 | 49 |
| D18 | BZT52C24 | 0.005 | parts.toml power_w | 76 | 76 | 125 | 49 |
| D131 | BZT52C5V1 | 0.005 | parts.toml power_w | 75 | 75 | 125 | 50 |
| U130 | 74HC4060 | 0.005 | parts.toml power_w | 77 | 77 | 125 | 48 |
| D16 | BZT52C24 | 0.005 | parts.toml power_w | 75 | 75 | 125 | 50 |
| Q120 | BSS131 | 0.005 | parts.toml power_w | 84 | 84 | 125 | 40 |
| D14 | BZT52C24 | 0.005 | parts.toml power_w | 73 | 74 | 125 | 51 |
| D100 | BZT52C12 | 0.005 | parts.toml power_w | 76 | 76 | 125 | 49 |
| Q7 | BSS123 | 0.005 | parts.toml power_w | 72 | 72 | 125 | 53 |
| D154 | BAV99 | 0.005 | parts.toml power_w | 72 | 72 | 125 | 53 |
| Q6 | BSS123 | 0.005 | parts.toml power_w | 74 | 74 | 125 | 50 |
| D6 | green | 0.003 | Vf·If (2 V x 1.4 mA) | 74 | 74 | 85 | 10 |
| D12 | red 0603 | 0.001 | Vf·If (2 V x 0.6 mA) | 69 | 69 | 85 | 16 |
| D10 | green | 0.001 | Vf·If (2 V x 0.6 mA) | 70 | 70 | 85 | 15 |
| D11 | green | 0.001 | Vf·If (2 V x 0.6 mA) | 69 | 69 | 85 | 16 |
| U11 | TPS3808G01 | 0.001 | parts.toml power_w | 70 | 70 | 125 | 55 |
| K1 | G2RG-2A4 DC12 | 0.000 | step losses | 75 | 75 | 85 | 10 |

\* default limit, the part's rating is not known.

## Findings

- **medium** `thermal.part-hot` Q100 (BSP89) reaches 96 °C (board under it 91 °C, +5 K from its own 0.36 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U154 (UCC12040) reaches 91 °C (board under it 84 °C, +8 K from its own 0.22 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U2 (LMR16006X) reaches 94 °C (board under it 83 °C, +11 K from its own 0.18 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U5 (AMC3330) reaches 80 °C (board under it 74 °C, +6 K from its own 0.17 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U6 (AMC3330) reaches 94 °C (board under it 88 °C, +6 K from its own 0.17 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U1 (TPS7B6950) reaches 74 °C (board under it 72 °C, +2 K from its own 0.13 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K2 (G2RL-2 DC12) reaches 85 °C (board under it 81 °C, +4 K from its own 0.13 W), above 70 °C; limit 100 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U150 (TJA1051T/3) reaches 81 °C (board under it 76 °C, +5 K from its own 0.13 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U153 (ISO1042) reaches 86 °C (board under it 82 °C, +5 K from its own 0.13 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D5 (SS36) reaches 82 °C (board under it 81 °C, +1 K from its own 0.09 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U155 (AMC1311B) reaches 88 °C (board under it 85 °C, +3 K from its own 0.08 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R130 (33k 1206) reaches 93 °C (board under it 90 °C, +3 K from its own 0.08 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R131 (33k 1206) reaches 93 °C (board under it 91 °C, +3 K from its own 0.08 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R110 (1.6k 1206) reaches 82 °C (board under it 80 °C, +2 K from its own 0.06 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R111 (1.6k 1206) reaches 83 °C (board under it 81 °C, +2 K from its own 0.06 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U132 (TPS1H100A) reaches 75 °C (board under it 75 °C, +1 K from its own 0.05 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U131 (TPS1H100A) reaches 75 °C (board under it 75 °C, +1 K from its own 0.05 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U15 (TPS1H100A) reaches 72 °C (board under it 72 °C, +1 K from its own 0.05 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U16 (TPS1H100A) reaches 73 °C (board under it 72 °C, +1 K from its own 0.05 W), above 70 °C; limit 140 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R100 (47k 1206) reaches 82 °C (board under it 80 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R121 (47k 1206) reaches 90 °C (board under it 89 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R120 (47k 1206) reaches 88 °C (board under it 86 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R154 (47k 1206) reaches 85 °C (board under it 84 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R101 (47k 1206) reaches 82 °C (board under it 80 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q1 (SQD50P06-15L) reaches 70 °C (board under it 70 °C, +0 K from its own 0.03 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` L1 (22uH) reaches 79 °C (board under it 79 °C, +0 K from its own 0.03 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q2 (SQD50P06-15L) reaches 77 °C (board under it 77 °C, +0 K from its own 0.03 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D101 (SMAJ24A) reaches 85 °C (board under it 84 °C, +0 K from its own 0.02 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U7 (TLV9064) reaches 73 °C (board under it 72 °C, +1 K from its own 0.02 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D102 (red) reaches 80 °C (board under it 79 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D103 (red) reaches 80 °C (board under it 79 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D104 (red) reaches 79 °C (board under it 78 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U9 (LM2901B) reaches 72 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U156 (TLV9062) reaches 77 °C (board under it 77 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R2 (4.7k) reaches 70 °C (board under it 70 °C, +0 K from its own 0.01 W), above 70 °C; limit 155 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D7 (BAV99) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U8 (LM4040-2.5) reaches 71 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D8 (BAV99) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D4 (SMCJ24A) reaches 77 °C (board under it 77 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D3 (BZT52C12) reaches 75 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q101 (MMBT3904) reaches 88 °C (board under it 87 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D13 (BZT52C5V1) reaches 71 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D2 (BZT52C12) reaches 70 °C (board under it 70 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D130 (BAT54C) reaches 76 °C (board under it 76 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D15 (1N4148W) reaches 73 °C (board under it 72 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D17 (1N4148W) reaches 75 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D150 (ESDCAN24) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U121 (TLV1701) reaches 81 °C (board under it 81 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U122 (LTV-817S-C) reaches 83 °C (board under it 83 °C, +0 K from its own 0.01 W), above 70 °C; limit 100 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D152 (BAT54) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D151 (BAT54) reaches 74 °C (board under it 74 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U12 (74HC74) reaches 71 °C (board under it 70 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q4 (BSS123) reaches 75 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D9 (BAT54) reaches 71 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U152 (74HC14) reaches 74 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U100 (LM4040-2.5) reaches 75 °C (board under it 74 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D120 (BZT52C12) reaches 84 °C (board under it 84 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q5 (BSS123) reaches 76 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U13 (74HC00) reaches 71 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q3 (BSS123) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D153 (ESDCAN24) reaches 80 °C (board under it 80 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U101 (TLV1701) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U151 (74HC32) reaches 74 °C (board under it 74 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U120 (LM4040-2.5) reaches 83 °C (board under it 83 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D19 (1N4148W) reaches 76 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D18 (BZT52C24) reaches 76 °C (board under it 76 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D131 (BZT52C5V1) reaches 75 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U130 (74HC4060) reaches 77 °C (board under it 77 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D16 (BZT52C24) reaches 75 °C (board under it 75 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q120 (BSS131) reaches 85 °C (board under it 84 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D14 (BZT52C24) reaches 74 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D100 (BZT52C12) reaches 76 °C (board under it 76 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q7 (BSS123) reaches 72 °C (board under it 72 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D154 (BAV99) reaches 72 °C (board under it 71 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q6 (BSS123) reaches 75 °C (board under it 74 °C, +0 K from its own 0.01 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D6 (green) reaches 75 °C (board under it 74 °C, +0 K from its own 0.00 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U11 (TPS3808G01) reaches 70 °C (board under it 70 °C, +0 K from its own 0.00 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K1 (G2RG-2A4 DC12) reaches 75 °C (board under it 75 °C, +0 K from its own 0.00 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.board-hot` Board copper reaches 91 °C on F.Cu near (96, 46) mm at 60 °C ambient; FR4 should stay under 85 °C — widen the hot copper, add layers or heavier copper, lower the losses
- **low** `thermal.no-data` F6 (3A): fuse without a loss estimate; left out of the loss budget — losses = {F6 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F4 (PV 1A 1000V DC): fuse without a loss estimate; left out of the loss budget — losses = {F4 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F1 (PV 4A 1000V DC): fuse without a loss estimate; left out of the loss budget — losses = {F1 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F2 (PV 1A 1000V DC): fuse without a loss estimate; left out of the loss budget — losses = {F2 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F5 (5A slow): fuse without a loss estimate; left out of the loss budget — losses = {F5 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F3 (PV 6A 1000V DC): fuse without a loss estimate; left out of the loss budget — losses = {F3 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.coverage` 6 of 91 parts that can dissipate have no loss figure (7 %): the temperatures are a lower bound. Missing: F6, F4, F1, F2, F5, F3 — power_w (or rds_mohm, dcr) in parts.toml for those values, or losses = {...} in the step

## Model

192000 cells of 0.5 mm over the copper layers; convection 3.01 + radiation 7.94 W/m²K on each face; copper losses computed with the copper at 74.7 °C; 3.39 W leaves through the faces. Part temperature = board under the pads + loss x θjb of the package.
