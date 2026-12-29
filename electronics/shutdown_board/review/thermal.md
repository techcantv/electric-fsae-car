# Thermal review: fsae_ev_shutdown_board.kicad_pcb

4.11 W in total (0.05 W in copper, 4.05 W in parts) · ambient 45 °C, sealed enclosure (air 57.6 °C) · board copper peaks at 81 °C on F.Cu · 0 high, 30 medium, 60 low

| part | value | loss (W) | basis | board (°C) | part (°C) | limit (°C) | margin (K) |
|---|---|---|---|---|---|---|---|
| K5 | G2RL-1A-E DC12 | 0.440 | step losses | 80 | 93 | 98 | 5 |
| K4 | G2RL-1A-E DC12 | 0.440 | step losses | 80 | 93 | 98 | 5 |
| K1 | G2RL-1A-E DC12 | 0.440 | step losses | 78 | 92 | 98 | 6 |
| K6 | G2RL-1A-E DC12 | 0.440 | step losses | 79 | 92 | 98 | 6 |
| K3 | G2RL-1A-E DC12 | 0.440 | step losses | 80 | 94 | 98 | 4 |
| K2 | G2RL-1A-E DC12 | 0.440 | step losses | 80 | 93 | 98 | 5 |
| U4 | NCV4264-2C | 0.250 | step losses | 77 | 81 | 150 | 69 |
| U28 | BTS5200-4EKA | 0.170 | step losses | 74 | 80 | 125 | 46 |
| Q7 | FDD5614P | 0.164 | I²·Rds(on) + switching (0.9 A through 130.00 mΩ x1.5 hot, duty 1.00; switching 12.6 V, 50 ns, 20 kHz) | 75 | 76 | 175 | 99 |
| R5 | 100 1W | 0.160 | step losses | 76 | 78 | 155 | 77 |
| U7 | TLE4250-2G | 0.150 | step losses | 73 | 78 | 150 | 72 |
| U1 | NCV4264-2C | 0.140 | step losses | 70 | 72 | 150 | 78 |
| U3 | NCV4264-2C | 0.070 | step losses | 75 | 76 | 150 | 74 |
| U6 | TLE4250-2G | 0.060 | step losses | 70 | 71 | 150 | 79 |
| U5 | TLE4250-2G | 0.060 | step losses | 71 | 73 | 150 | 77 |
| U2 | NCV4264-2C | 0.050 | step losses | 74 | 75 | 150 | 75 |
| R2 | 100 1W | 0.040 | step losses | 68 | 69 | 155 | 86 |
| D103 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 74 | 76 | 85 | 9 |
| D101 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 74 | 75 | 85 | 10 |
| D102 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 74 | 76 | 85 | 10 |
| D104 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 74 | 76 | 85 | 9 |
| R3 | 100 1W | 0.010 | step losses | 73 | 73 | 155 | 82 |
| R4 | 100 1W | 0.010 | step losses | 74 | 74 | 155 | 81 |
| R101 | 1k 1206 | 0.000 | V²/R (0.6 V across 1000 Ω) | 70 | 70 | 155 | 85 |
| Q3 | SZNUD3124 | 0.000 | no current | 69 | 69 | 125 | 56 |
| Q4 | SZNUD3124 | 0.000 | no current | 71 | 71 | 125 | 54 |
| Q2 | SZNUD3124 | 0.000 | no current | 73 | 73 | 125 | 52 |
| Q1 | SZNUD3124 | 0.000 | no current | 73 | 73 | 125 | 52 |
| Q10 | MMBT3904 | 0.000 | no current | 70 | 70 | 150 | 80 |
| Q6 | SZNUD3124 | 0.000 | no current | 69 | 69 | 125 | 56 |
| Q5 | SZNUD3124 | 0.000 | no current | 68 | 68 | 125 | 57 |
| Q8 | MMBT3904 | 0.000 | no current | 70 | 70 | 150 | 80 |

\* default limit, the part's rating is not known.

## Findings

- **medium** `thermal.part-hot` K5 (G2RL-1A-E DC12) reaches 93 °C (board under it 80 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K4 (G2RL-1A-E DC12) reaches 93 °C (board under it 80 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K1 (G2RL-1A-E DC12) reaches 92 °C (board under it 78 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K6 (G2RL-1A-E DC12) reaches 92 °C (board under it 79 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K3 (G2RL-1A-E DC12) reaches 94 °C (board under it 80 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` K2 (G2RL-1A-E DC12) reaches 93 °C (board under it 80 °C, +13 K from its own 0.44 W), above 70 °C; limit 98 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U4 (NCV4264-2C) reaches 81 °C (board under it 77 °C, +4 K from its own 0.25 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U28 (BTS5200-4EKA) reaches 79 °C (board under it 74 °C, +5 K from its own 0.17 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q7 (FDD5614P) reaches 76 °C (board under it 75 °C, +1 K from its own 0.16 W), above 70 °C; limit 175 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R5 (100 1W) reaches 78 °C (board under it 76 °C, +2 K from its own 0.16 W), above 70 °C; limit 155 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U7 (TLE4250-2G) reaches 78 °C (board under it 73 °C, +4 K from its own 0.15 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U1 (NCV4264-2C) reaches 72 °C (board under it 70 °C, +2 K from its own 0.14 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U3 (NCV4264-2C) reaches 76 °C (board under it 75 °C, +1 K from its own 0.07 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U6 (TLE4250-2G) reaches 71 °C (board under it 69 °C, +2 K from its own 0.06 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U5 (TLE4250-2G) reaches 73 °C (board under it 71 °C, +2 K from its own 0.06 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U2 (NCV4264-2C) reaches 75 °C (board under it 74 °C, +1 K from its own 0.05 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D103 (green) reaches 76 °C (board under it 74 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D101 (green) reaches 75 °C (board under it 74 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D102 (green) reaches 75 °C (board under it 74 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D104 (green) reaches 76 °C (board under it 74 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R3 (100 1W) reaches 73 °C (board under it 73 °C, +0 K from its own 0.01 W), above 70 °C; limit 155 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R4 (100 1W) reaches 74 °C (board under it 74 °C, +0 K from its own 0.01 W), above 70 °C; limit 155 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` R101 (1k 1206) reaches 70 °C (board under it 70 °C, +0 K from its own 0.00 W), above 70 °C; limit 155 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q4 (SZNUD3124) reaches 71 °C (board under it 71 °C, +0 K from its own 0.00 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q2 (SZNUD3124) reaches 73 °C (board under it 73 °C, +0 K from its own 0.00 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q1 (SZNUD3124) reaches 73 °C (board under it 73 °C, +0 K from its own 0.00 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q10 (MMBT3904) reaches 70 °C (board under it 70 °C, +0 K from its own 0.00 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q8 (MMBT3904) reaches 70 °C (board under it 70 °C, +0 K from its own 0.00 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.coverage` 60 of 92 parts that can dissipate have no loss figure (65 %): the temperatures are a lower bound. Missing: Q3, Q4, Q2, Q1, Q10, Q9, Q6, Q5, Q8, D4, D8, D3, D16, U23, D11 ... — power_w (or rds_mohm, dcr) in parts.toml for those values, or losses = {...} in the step
- **medium** `thermal.no-current` Heat is missing here, the power review says why: power.not-checked (BMS_MID); power.not-checked (BSPD_MID); power.not-checked (IMD_MID) — give the power and the thermal step the same currents, sources and loads, and clear the power findings
- **low** `thermal.no-data` Q3 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q3 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q4 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q4 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q2 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q2 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q1 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q1 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q10 (MMBT3904): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q10 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q9 (MMBT3906): MOSFET without an Rds(on) (parts database or parts.toml rds_mohm); left out of the loss budget — losses = {Q9 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q6 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q6 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q5 (SZNUD3124): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q5 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` Q8 (MMBT3904): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q8 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D4 (5.6V 1.5W): diode without a loss estimate; left out of the loss budget — losses = {D4 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D8 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D8 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D3 (5.6V 1.5W): diode without a loss estimate; left out of the loss budget — losses = {D3 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D16 (BAT54C): diode without a loss estimate; left out of the loss budget — losses = {D16 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U23 (TLV9022): IC without a loss estimate; left out of the loss budget — losses = {U23 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D11 (6.2V): diode without a loss estimate; left out of the loss budget — losses = {D11 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D18 (BAT54): diode without a loss estimate; left out of the loss budget — losses = {D18 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D9 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D9 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U24 (74HC4060): IC without a loss estimate; left out of the loss budget — losses = {U24 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U31 (MAX809L): IC without a loss estimate; left out of the loss budget — losses = {U31 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D25 (BAT54A): diode without a loss estimate; left out of the loss budget — losses = {D25 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D26 (BAT54A): diode without a loss estimate; left out of the loss budget — losses = {D26 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D24 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D24 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D14 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D14 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U14 (TLV9024): IC without a loss estimate; left out of the loss budget — losses = {U14 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D15 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D15 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U27 (74HC00): IC without a loss estimate; left out of the loss budget — losses = {U27 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U34 (74HC1G14): IC without a loss estimate; left out of the loss budget — losses = {U34 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U30 (MAX809L): IC without a loss estimate; left out of the loss budget — losses = {U30 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U33 (MAX809L): IC without a loss estimate; left out of the loss budget — losses = {U33 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U17 (74HC02): IC without a loss estimate; left out of the loss budget — losses = {U17 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D12 (6.2V): diode without a loss estimate; left out of the loss budget — losses = {D12 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D22 (BAT54): diode without a loss estimate; left out of the loss budget — losses = {D22 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U19 (74HC74): IC without a loss estimate; left out of the loss budget — losses = {U19 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U35 (74HC1G14): IC without a loss estimate; left out of the loss budget — losses = {U35 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U25 (74HC74): IC without a loss estimate; left out of the loss budget — losses = {U25 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U15 (TLV9024): IC without a loss estimate; left out of the loss budget — losses = {U15 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U8 (MCP6002): IC without a loss estimate; left out of the loss budget — losses = {U8 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D23 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D23 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D19 (BAT54): diode without a loss estimate; left out of the loss budget — losses = {D19 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U20 (74HC74): IC without a loss estimate; left out of the loss budget — losses = {U20 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U22 (TLV9022): IC without a loss estimate; left out of the loss budget — losses = {U22 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U13 (TLV9024): IC without a loss estimate; left out of the loss budget — losses = {U13 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U26 (74HC10): IC without a loss estimate; left out of the loss budget — losses = {U26 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U18 (74HC74): IC without a loss estimate; left out of the loss budget — losses = {U18 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D20 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D20 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D2 (12V): diode without a loss estimate; left out of the loss budget — losses = {D2 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D21 (BAT54): diode without a loss estimate; left out of the loss budget — losses = {D21 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U29 (74HCS244): IC without a loss estimate; left out of the loss budget — losses = {U29 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U12 (TLV9024): IC without a loss estimate; left out of the loss budget — losses = {U12 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U16 (74HC02): IC without a loss estimate; left out of the loss budget — losses = {U16 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U36 (74HC1G14): IC without a loss estimate; left out of the loss budget — losses = {U36 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D13 (6.2V): diode without a loss estimate; left out of the loss budget — losses = {D13 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D7 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D7 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D6 (5.6V 1.5W): diode without a loss estimate; left out of the loss budget — losses = {D6 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U21 (74HC74): IC without a loss estimate; left out of the loss budget — losses = {U21 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D10 (BAV199): diode without a loss estimate; left out of the loss budget — losses = {D10 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F1 (5A): fuse without a loss estimate; left out of the loss budget — losses = {F1 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D17 (BAT54C): diode without a loss estimate; left out of the loss budget — losses = {D17 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U32 (MAX809L): IC without a loss estimate; left out of the loss budget — losses = {U32 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D5 (5.6V 1.5W): diode without a loss estimate; left out of the loss budget — losses = {D5 = <watts>} in the step, or power_w in parts.toml

## Model

192000 cells of 0.5 mm over the copper layers; convection 3.14 + radiation 7.85 W/m²K on each face; copper losses computed with the copper at 71.2 °C; 4.11 W leaves through the faces. Part temperature = board under the pads + loss x θjb of the package.
