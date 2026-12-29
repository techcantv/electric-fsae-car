# Power nets: fsae_ev_shutdown_board.kicad_pcb

33 nets analysed · 0 high, 3 medium, 1 low, 0 waived · copper F.Cu 35 µm, In1.Cu 17.5 µm, In2.Cu 17.5 µm, B.Cu 35 µm at 25 °C · limits at 10 K rise

| net | class | source | I (A) | mode | worst load | R (mΩ) | drop (mV) | drop % | loss (W) | worst via (A / limit) |
|---|---|---|---|---|---|---|---|---|---|---|
| +12VP | Power | Q7 (step) | 2.4 (table) | share | U28 | 4.86 | 10.2 | 0.08 | 0.022 | 0.69 / 1.95 |
| +12V_IN | Power | J1 (step) | 2.4 (table) | share | F1 | 0.63 | 1.5 | 0.01 | 0.004 | 0.26 / 1.95 |
| +5VB | Rail | U1 (output pin) | 0.02 (table) | share | U19 | 118.31 | 1.4 | 0.03 | 0.000 | 0.02 / 1.60 |
| +5VI | Rail | U2 (output pin) | 0.006 (table) | share | D4 | 162.08 | 0.7 | 0.01 | 0.000 | 0.01 / 1.60 |
| +5VL | Rail | U4 (output pin) | 0.04 (table) | share | U29 | 220.11 | 1.1 | 0.02 | 0.000 | 0.01 / 1.60 |
| +5VM | Rail | U3 (output pin) | 0.009 (table) | share | D5 | 192.97 | 1.2 | 0.02 | 0.000 | 0.01 / 1.60 |
| BMS_2 | SDC | K6 (step) | 10 (table) | share | J4 | 0.12 | 1.2 | 0.01 | 0.012 |  |
| BMS_MID | SDC | K5 (step) | 10 (table) | share | K6 | 0.18 | 1.8 | 0.01 | 0.018 |  |
| BSPD_1 | SDC | J2 (step) | 10 (table) | share | K1 | 0.28 | 2.8 | 0.02 | 0.028 |  |
| BSPD_2 | SDC | K2 (step) | 10 (table) | share | J2 | 0.12 | 1.2 | 0.01 | 0.012 |  |
| BSPD_MID | SDC | K1 (step) | 10 (table) | share | K2 | 0.18 | 1.8 | 0.01 | 0.018 |  |
| COIL1 | Rail | K1 (step) | 0.035 (table) | each | Q1 | 53.92 | 1.9 | 0.01 | 0.000 | 0.04 / 1.60 |
| COIL2 | Rail | K2 (step) | 0.035 (table) | each | Q2 | 38.17 | 1.3 | 0.01 | 0.000 |  |
| COIL3 | Rail | K3 (step) | 0.035 (table) | each | Q3 | 50.16 | 1.8 | 0.01 | 0.000 | 0.04 / 1.60 |
| COIL4 | Rail | K4 (step) | 0.035 (table) | each | Q4 | 18.10 | 0.6 | 0.01 | 0.000 | 0.04 / 1.60 |
| COIL5 | Rail | K5 (step) | 0.035 (table) | each | Q5 | 75.25 | 2.6 | 0.02 | 0.000 | 0.04 / 1.60 |
| COIL6 | Rail | K6 (step) | 0.035 (table) | each | Q6 | 76.80 | 2.7 | 0.02 | 0.000 | 0.04 / 1.60 |
| IMD_1 | SDC | J3 (step) | 10 (table) | share | K3 | 0.28 | 2.8 | 0.02 | 0.028 |  |
| IMD_MID | SDC | K3 (step) | 10 (table) | share | K4 | 0.18 | 1.8 | 0.01 | 0.018 |  |
| LAMP_BMS | Lamp | U28 (step) | 0.5 (table) | share | J9 | 37.48 | 18.7 | 0.15 | 0.009 | 0.50 / 1.60 |
| LAMP_GREEN | Lamp | U28 (step) | 0.5 (table) | share | J9 | 20.79 | 10.4 | 0.08 | 0.005 | 0.50 / 1.60 |
| LAMP_IMD | Lamp | U28 (step) | 0.5 (table) | share | J9 | 55.06 | 27.5 | 0.22 | 0.014 | 0.50 / 1.60 |
| LAMP_RED | Lamp | U28 (step) | 0.5 (table) | share | J9 | 28.29 | 14.1 | 0.11 | 0.007 | 0.50 / 1.60 |
| PRE5_B | Rail | R2 (step) | 0.02 (table) | share | U1 | 3.43 | 0.1 | 0.00 | 0.000 |  |
| PRE5_I | Rail | R3 (step) | 0.006 (table) | share | U2 | 29.95 | 0.2 | 0.00 | 0.000 |  |
| PRE5_L | Rail | R5 (step) | 0.04 (table) | share | U4 | 17.65 | 0.7 | 0.01 | 0.000 |  |
| PRE5_M | Rail | R4 (step) | 0.009 (table) | share | U3 | 11.69 | 0.1 | 0.00 | 0.000 |  |
| SDC1 | SDC | K4 (step) | 10 (table) | share | J3 | 0.12 | 1.2 | 0.01 | 0.012 |  |
| SDC2 | SDC | J4 (step) | 10 (table) | share | K5 | 0.28 | 2.8 | 0.02 | 0.028 |  |
| VS_I | Rail | U7 (step) | 0.02 (table) | share | D13 | 87.96 | 0.6 | 0.01 | 0.000 | 0.01 / 1.60 |
| VS_P1 | Rail | U5 (step) | 0.008 (table) | share | J5 | 138.83 | 0.9 | 0.02 | 0.000 | 0.01 / 1.60 |
| VS_P2 | Rail | U6 (step) | 0.008 (table) | share | D12 | 132.32 | 0.8 | 0.02 | 0.000 | 0.01 / 1.60 |
| V_FUSED | Power | F1 (step) | 2.4 (table) | each | Q7 | 0.89 | 2.1 | 0.02 | 0.005 |  |

## Findings

- **medium** `power.track-width` BSPD_1: a 0.5 mm In2.Cu track carries 1.2 A, 0.9 A is the 10 K limit (2 piece(s) over) — widen to 0.8 mm or add a pour / second layer
- **medium** `power.track-width` IMD_1: a 0.5 mm In2.Cu track carries 1.2 A, 0.9 A is the 10 K limit (2 piece(s) over) — widen to 0.8 mm or add a pour / second layer
- **medium** `power.track-width` SDC2: a 0.5 mm In2.Cu track carries 1.2 A, 0.9 A is the 10 K limit (2 piece(s) over) — widen to 0.8 mm or add a pour / second layer
- **low** `power.ground` The way back through GND was not checked: up to 10 A flows out on the rails, and drop, vias and pours are computed on the supply side only — give the return its current and its connector: currents = {GND = 10}, sources = {GND = ["<ref>"]}

## Method

Each net is a resistor network of its tracks, vias, pad lands and zone fills (0.25 mm cells); sources are held at 0 V and loads draw their current. Track and via limits: I = 0.048·ΔT^0.44·A^0.725 (A in mil²) at the rise above; vias on their 20 µm plating. `each` = every load alone carries the net current (worst case per path), `share` = the current splits between loads by pad area. A rail without a given current uses the regulator's rated output, else 0.5 A.
