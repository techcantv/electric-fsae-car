# Thermal review: vehicle_controller.kicad_pcb

6.82 W in total (0.42 W in copper, 6.40 W in parts) · ambient 40 °C, vented enclosure (air 47.4 °C) · board copper peaks at 91.9 °C on F.Cu · 0 high, 26 medium, 53 low

| part | value | loss (W) | basis | board (°C) | part (°C) | limit (°C) | margin (K) |
|---|---|---|---|---|---|---|---|
| Q1 | BSC014N06NS | 0.750 | step losses | 92 | 93 | 150 | 57 |
| F2 | FUSE 10A | 0.690 | step losses | 87 | 108 | 125 | 17 |
| U3 | LMR14030-Q1 | 0.600 | step losses | 88 | 95 | 125 | 30 |
| U10 | BTS7004-1EPP | 0.590 | step losses | 89 | 107 | 150 | 43 |
| F1 | FUSE 10A | 0.530 | step losses | 86 | 102 | 125 | 23 |
| U9 | BTS7004-1EPP | 0.470 | step losses | 87 | 101 | 150 | 49 |
| D2 | SS54 | 0.450 | step losses | 89 | 96 | 125 | 29 |
| U7 | TPS7B6950-Q1 | 0.400 | step losses | 81 | 105 | 150 | 45 |
| U4 | AP7361C-33E | 0.390 | step losses | 74 | 80 | 85 | 5 |
| U1 | STM32G473VET6 | 0.250 | step losses | 72 | 78 | 85 | 7 |
| U6 | TPS7B6950-Q1 | 0.190 | step losses | 74 | 85 | 150 | 65 |
| U5 | TPS7B6950-Q1 | 0.190 | step losses | 73 | 84 | 150 | 66 |
| D3 | B5819W | 0.150 | Vf·I (in series, 0.3 A, Vf 0.5 V) | 76 | 85 | 125 | 40 |
| U11 | BTS7040-2EPA | 0.120 | step losses | 78 | 82 | 150 | 68 |
| U14 | TCAN1042V-Q1 | 0.100 | step losses | 78 | 82 | 125 | 44 |
| U13 | TCAN1042V-Q1 | 0.100 | step losses | 69 | 72 | 125 | 53 |
| U12 | BTS7040-2EPA | 0.100 | step losses | 74 | 77 | 150 | 73 |
| L1 | 10uH 8A | 0.060 | step losses | 76 | 76 | 125 | 49 |
| F4 | FUSE 3A | 0.060 | step losses | 78 | 80 | 125 | 45 |
| U8 | TPS7B6950-Q1 | 0.050 | step losses | 72 | 75 | 150 | 75 |
| F3 | FUSE 7.5A | 0.040 | step losses | 82 | 83 | 125 | 42 |
| D38 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 68 | 69 | 85 | 16 |
| D36 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 68 | 69 | 85 | 16 |
| D37 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 67 | 69 | 85 | 16 |
| D39 | green | 0.020 | Vf·If (2 V x 10.0 mA) | 68 | 69 | 85 | 16 |
| D40 | red | 0.020 | Vf·If (2 V x 10.0 mA) | 69 | 70 | 85 | 15 |
| Q5 | AO3400A | 0.018 | I²·Rds(on) + switching (0.5 A through 48.00 mΩ x1.5 hot, duty 1.00) | 63 | 64 | 150 | 86 |
| D5 | green | 0.003 | Vf·If (2 V x 1.3 mA) | 66 | 67 | 85 | 18 |
| Q3 | AO3401A | 0.002 | I²·Rds(on) + switching (0.15 A through 47.00 mΩ x1.5 hot, duty 1.00; switching 5 V, 50 ns, 20 kHz) | 72 | 72 | 150 | 78 |
| Q2 | 2N7002 | 0.000 | no current | 71 | 71 | 150 | 79 |

\* default limit, the part's rating is not known.

## Findings

- **medium** `thermal.part-hot` Q1 (BSC014N06NS) reaches 93 °C (board under it 92 °C, +2 K from its own 0.75 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` F2 (FUSE 10A) reaches 108 °C (board under it 87 °C, +21 K from its own 0.69 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U3 (LMR14030-Q1) reaches 95 °C (board under it 87 °C, +7 K from its own 0.60 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U10 (BTS7004-1EPP) reaches 107 °C (board under it 89 °C, +18 K from its own 0.59 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` F1 (FUSE 10A) reaches 102 °C (board under it 86 °C, +16 K from its own 0.53 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U9 (BTS7004-1EPP) reaches 101 °C (board under it 87 °C, +14 K from its own 0.47 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D2 (SS54) reaches 96 °C (board under it 89 °C, +7 K from its own 0.45 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U7 (TPS7B6950-Q1) reaches 105 °C (board under it 81 °C, +24 K from its own 0.40 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U4 (AP7361C-33E) reaches 80 °C (board under it 74 °C, +6 K from its own 0.39 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U1 (STM32G473VET6) reaches 78 °C (board under it 72 °C, +6 K from its own 0.25 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U6 (TPS7B6950-Q1) reaches 85 °C (board under it 74 °C, +11 K from its own 0.19 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U5 (TPS7B6950-Q1) reaches 84 °C (board under it 73 °C, +11 K from its own 0.19 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D3 (B5819W) reaches 85 °C (board under it 76 °C, +9 K from its own 0.15 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U11 (BTS7040-2EPA) reaches 82 °C (board under it 78 °C, +4 K from its own 0.12 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U14 (TCAN1042V-Q1) reaches 82 °C (board under it 78 °C, +4 K from its own 0.10 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U13 (TCAN1042V-Q1) reaches 72 °C (board under it 69 °C, +4 K from its own 0.10 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U12 (BTS7040-2EPA) reaches 77 °C (board under it 74 °C, +3 K from its own 0.10 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` L1 (10uH 8A) reaches 76 °C (board under it 75 °C, +1 K from its own 0.06 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` F4 (FUSE 3A) reaches 80 °C (board under it 78 °C, +2 K from its own 0.06 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` U8 (TPS7B6950-Q1) reaches 75 °C (board under it 72 °C, +3 K from its own 0.05 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` F3 (FUSE 7.5A) reaches 83 °C (board under it 82 °C, +1 K from its own 0.04 W), above 70 °C; limit 125 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` D40 (red) reaches 70 °C (board under it 69 °C, +1 K from its own 0.02 W), above 70 °C; limit 85 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q3 (AO3401A) reaches 72 °C (board under it 72 °C, +0 K from its own 0.00 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.part-hot` Q2 (2N7002) reaches 71 °C (board under it 71 °C, +0 K from its own 0.00 W), above 70 °C; limit 150 °C — more copper or thermal vias under it, or a lower-loss part
- **medium** `thermal.coverage` 53 of 83 parts that can dissipate have no loss figure (64 %): the temperatures are a lower bound. Missing: Q2, D44, D45, D19, D7, D34, D4, D25, D35, F8, D13, D8, D41, F5, D27 ... — power_w (or rds_mohm, dcr) in parts.toml for those values, or losses = {...} in the step
- **medium** `thermal.board-hot` Board copper reaches 92 °C on F.Cu near (23, 50) mm at 40 °C ambient (vented enclosure, air 47 °C); FR4 should stay under 85 °C — widen the hot copper, add layers or heavier copper, lower the losses
- **low** `thermal.no-data` Q2 (2N7002): MOSFET on nets without a current: give currents for its nets; left out of the loss budget — losses = {Q2 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D44 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D44 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D45 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D45 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D19 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D19 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D7 (SMF5.0A): diode without a loss estimate; left out of the loss budget — losses = {D7 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D34 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D34 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D4 (B5819W): diode without a loss estimate; left out of the loss budget — losses = {D4 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D25 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D25 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D35 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D35 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F8 (PTC 0.5A): fuse without a loss estimate; left out of the loss budget — losses = {F8 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D13 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D13 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D8 (SMF5.0A): diode without a loss estimate; left out of the loss budget — losses = {D8 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D41 (NUP2105L): diode without a loss estimate; left out of the loss budget — losses = {D41 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F5 (PTC 0.1A): fuse without a loss estimate; left out of the loss budget — losses = {F5 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D27 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D27 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D23 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D23 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U17 (SN74AHCT1G125): IC without a loss estimate; left out of the loss budget — losses = {U17 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D47 (SMF5.0A): diode without a loss estimate; left out of the loss budget — losses = {D47 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U19 (SN74AHCT1G125): IC without a loss estimate; left out of the loss budget — losses = {U19 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D15 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D15 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F7 (PTC 0.1A): fuse without a loss estimate; left out of the loss budget — losses = {F7 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D28 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D28 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D18 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D18 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D30 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D30 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D6 (SMF5.0A): diode without a loss estimate; left out of the loss budget — losses = {D6 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D31 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D31 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D16 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D16 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U18 (USBLC6-2SC6): IC without a loss estimate; left out of the loss budget — losses = {U18 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D12 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D12 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D46 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D46 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D26 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D26 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D24 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D24 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U2 (LM74700-Q1): IC without a loss estimate; left out of the loss budget — losses = {U2 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D42 (NUP2105L): diode without a loss estimate; left out of the loss budget — losses = {D42 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D1 (SMDJ18CA): diode without a loss estimate; left out of the loss budget — losses = {D1 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U16 (TLV9001-Q1): IC without a loss estimate; left out of the loss budget — losses = {U16 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D11 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D11 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D48 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D48 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F6 (PTC 0.1A): fuse without a loss estimate; left out of the loss budget — losses = {F6 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F9 (PTC 1.1A): fuse without a loss estimate; left out of the loss budget — losses = {F9 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D21 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D21 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` F10 (PTC 1.1A): fuse without a loss estimate; left out of the loss budget — losses = {F10 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D14 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D14 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D43 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D43 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D29 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D29 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D9 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D9 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D32 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D32 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D33 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D33 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D17 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D17 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D22 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D22 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D20 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D20 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` U15 (LM2903B): IC without a loss estimate; left out of the loss budget — losses = {U15 = <watts>} in the step, or power_w in parts.toml
- **low** `thermal.no-data` D10 (BAT54S): diode without a loss estimate; left out of the loss budget — losses = {D10 = <watts>} in the step, or power_w in parts.toml

## Model

192000 cells of 0.5 mm over the copper layers; convection 3.57 + radiation 7.44 W/m²K on each face; copper losses computed with the copper at 74.9 °C; 6.82 W leaves through the faces. Part temperature = board under the pads + loss x θjb of the package.
