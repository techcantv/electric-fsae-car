# Power nets: tractive_board.kicad_pcb

86 nets analysed · 0 high, 10 medium, 51 low, 2 waived · copper F.Cu 35 µm, In1.Cu 17.5 µm, In2.Cu 17.5 µm, B.Cu 35 µm at 25 °C · limits at 10 K rise

| net | class | source | I (A) | mode | worst load | R (mΩ) | drop (mV) | drop % | loss (W) | worst via (A / limit) |
|---|---|---|---|---|---|---|---|---|---|---|
| +12V | Power | Q2 (step) | 1.2 (table) | share | U131 | 12.52 | 9.5 | 0.08 | 0.009 |  |
| +5V | Power | L1 (step) | 0.3 (table) | share | U5 | 126.17 | 16.3 | 0.33 | 0.003 | 0.30 / 1.95 |
| +5VS | Default | U1 (step) | 0.013 (table) | share | U13 | 66.09 | 0.4 | 0.01 | 0.000 | 0.01 / 1.60 |
| BUCK_SW | Power | U2 (step) | 0.3 (table) | each | L1 | 6.44 | 1.9 |  | 0.001 |  |
| COIL_M | Coil | U15 (step) | 3.6 (table) | share | J2 | 2.49 | 9.0 | 0.07 | 0.032 | 0.95 / 2.11 |
| COIL_P | Coil | U16 (step) | 3.6 (table) | share | J2 | 2.79 | 10.0 | 0.08 | 0.036 | 0.95 / 2.11 |
| GLV_F | Power | F6 (step) | 1.2 (table) | share | Q2 | 1.50 | 1.8 | 0.01 | 0.002 |  |
| GLV_IN | Power | J3 (step) | 1.2 (table) | share | F6 | 39.58 | 47.5 | 0.40 | 0.057 |  |
| LAMP1 | Power | U131 (step) | 0.5 (table) | share | J4 | 11.19 | 5.6 | 0.05 | 0.003 | 0.50 / 1.95 |
| LAMP2 | Power | U132 (step) | 0.5 (table) | share | J9 | 8.20 | 4.1 | 0.03 | 0.002 | 0.50 / 1.95 |
| P_BATN | HV | J5 (connector) | 0.001 (table) | share | F2 | 45.92 | 0.0 |  | 0.000 |  |
| P_BATP | HV | J5 (step) | 2.2 (table) | share | F1 | 1.18 | 2.6 | 0.00 | 0.006 |  |
| P_D1 | HV | ? | | | | | | | | |
| P_D2 | HV | ? | | | | | | | | |
| P_D3 | HV | ? | | | | | | | | |
| P_HV | HV | F1 (step) | 2.2 (table) | share | K1 | 2.04 | 4.5 | 0.00 | 0.010 | 0.00 / 1.95 |
| P_M | Power | FB52 (series part) | 0.001 (table) | share | F2 | 0.52 | 0.0 |  | 0.000 | 0.00 / 1.95 |
| SDC_F | Coil | F5 (step) | 3.9 (table) | share | Q1 | 0.50 | 2.0 | 0.02 | 0.008 |  |
| SDC_IN | Coil | J1 (step) | 3.9 (table) | share | F5 | 0.56 | 2.2 | 0.02 | 0.009 |  |
| VEH_B | Default | U7 | | | | | | | | |
| VEH_OUT | Default | J3 (worst of 2, none named) | 0.5 (default) | share | D8 | 40.80 | 20.4 |  | 0.010 | 0.50 / 1.60 |
| VEH_V | Default | U7 | | | | | | | | |
| VH_AN | Default | ? | | | | | | | | |
| VH_AP | Default | ? | | | | | | | | |
| VH_CMP | Default | ? | | | | | | | | |
| VH_HYS | Default | ? | | | | | | | | |
| VH_LDO | Default | U6 | | | | | | | | |
| VH_ON | Default | U6 | | | | | | | | |
| VH_OP | Default | U6 | | | | | | | | |
| VMIN | Default | ? | | | | | | | | |
| VREF | Default | ? | | | | | | | | |
| VSDC | Power | Q1 (step) | 3.9 (table) | share | K2 | 46.71 | 8.3 | 0.07 | 0.020 | 1.21 / 2.11 |
| V_5 | SEV | U154 (step) | 0.09 (table) | share | D154 | 73.23 | 2.1 | 0.04 | 0.000 | 0.02 / 1.60 |
| V_AGND | Default | U6 (output pin) | 0.5 (default) | share | FB62 | 2.66 | 1.3 |  | 0.001 | 0.06 / 1.60 |
| V_AN | SEV | ? | | | | | | | | |
| V_AP | SEV | ? | | | | | | | | |
| V_BUSN | HV | J6 (connector) | 0.03 (table) | share | F4 | 54.59 | 1.6 |  | 0.000 | 0.03 / 1.95 |
| V_BUSP | HV | F3 (step) | 2.2 (table) | share | J6 | 3.47 | 7.6 | 0.01 | 0.017 |  |
| V_CANH | SEV | J8 (connector) | 0.07 (table) | share | JP4 | 69.14 | 4.8 |  | 0.000 | 0.00 / 1.60 |
| V_CANL | SEV | J8 (connector) | 0.07 (table) | share | U153 | 87.06 | 6.1 |  | 0.000 |  |
| V_CAN_T | SEV | JP4 | | | | | | | | |
| V_D1 | HV | ? | | | | | | | | |
| V_D2 | HV | ? | | | | | | | | |
| V_D3 | HV | ? | | | | | | | | |
| V_DCO | Default | U6 | | | | | | | | |
| V_DH1 | HV | ? | | | | | | | | |
| V_DH2 | HV | ? | | | | | | | | |
| V_DISM | Dis | ? | | | | | | | | |
| V_DISN | Dis | K2 (step) | 0.37 (table) | share | J6 | 25.42 | 9.4 | 0.01 | 0.003 | 0.37 / 2.27 |
| V_DISR | Dis | J6 (step) | 0.37 (table) | share | K2 | 33.58 | 12.4 | 0.01 | 0.005 | 0.37 / 2.27 |
| V_DIV1 | Default | ? | | | | | | | | |
| V_DIV2 | Default | ? | | | | | | | | |
| V_GI | Default | Q101 (series part) | 0.5 (default) | each | Q100 | 16.16 | 8.1 |  | 0.004 |  |
| V_HLDO | Default | U6 | | | | | | | | |
| V_HV | HV | J7 (step) | 2.2 (table) | share | K3 | 3.27 | 4.9 | 0.01 | 0.011 | 0.00 / 1.95 |
| V_INP | Default | FB61 (series part) | 0.5 (default) | share | U6 | 1.75 | 0.9 |  | 0.000 |  |
| V_KEY | HV | K3 (step) | 1 (table) | share | J8 | 20.10 | 20.1 | 0.02 | 0.020 |  |
| V_KEYM | HV | ? | | | | | | | | |
| V_L1 | HV | ? | | | | | | | | |
| V_L2 | HV | ? | | | | | | | | |
| V_L3 | HV | ? | | | | | | | | |
| V_L4 | HV | ? | | | | | | | | |
| V_LEDN | HV | J6 (connector) | 0.006 (table) | each | Q100 | 24.42 | 0.1 |  | 0.000 | 0.01 / 1.95 |
| V_LEDP | HV | J6 (connector) | 0.5 (default) | share | D102 | 69.43 | 34.7 |  | 0.017 | 0.50 / 1.95 |
| V_M | Power | FB62 (series part) | 0.03 (table) | each | Q120 | 1.70 | 0.1 |  | 0.000 | 0.03 / 1.95 |
| V_O1 | HV | ? | | | | | | | | |
| V_OA2 | HV | ? | | | | | | | | |
| V_OK2 | HV | Q120 (series part) | 0.5 (default) | share | U122 | 14.57 | 7.3 |  | 0.004 | 0.50 / 1.95 |
| V_ON1 | Default | ? | | | | | | | | |
| V_ON2 | Default | ? | | | | | | | | |
| V_PRE | HV | K1 (step) | 2.2 (table) | share | J7 | 4.65 | 10.2 | 0.01 | 0.023 |  |
| V_REF1 | Default | ? | | | | | | | | |
| V_REF2 | Default | ? | | | | | | | | |
| V_SGND | SEV | J8 (connector) | 0.09 (table) | share | U154 | 1.42 | 0.1 |  | 0.000 | 0.03 / 1.60 |
| V_SI | Default | Q100 (worst of 2, none named) | 0.5 (default) | each | Q101 | 5.83 | 2.9 |  | 0.001 |  |
| V_SNS | Default | FB61 | | | | | | | | |
| V_SPARE | SEV | U156 | | | | | | | | |
| V_THO | SEV | U156 | | | | | | | | |
| V_THR | SEV | J8 (worst of 2, none named) | 0.5 (default) | share | D154 | 4.31 | 2.2 |  | 0.001 |  |
| V_TN | SEV | U155 | | | | | | | | |
| V_TP | SEV | U155 | | | | | | | | |
| V_Z1 | Default | D100 (series part) | 0.5 (default) | share | U101 | 28.74 | 14.4 |  | 0.007 | 0.50 / 1.60 |
| V_Z2 | Default | D120 (series part) | 0.5 (default) | share | U121 | 38.59 | 19.3 |  | 0.010 | 0.50 / 1.60 |
| V_ZF1 | HV | ? | | | | | | | | |
| V_ZF2 | HV | ? | | | | | | | | |
| X_MID | Mid | ? | | | | | | | | |

## Findings

- **medium** `power.no-current` Net VEH_OUT: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"VEH_OUT" = <amps>}
- **medium** `power.no-current` Net V_AGND: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_AGND" = <amps>}
- **medium** `power.no-current` Net V_GI: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_GI" = <amps>}
- **medium** `power.no-current` Net V_INP: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_INP" = <amps>}
- **medium** `power.no-current` Net V_LEDP: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_LEDP" = <amps>}
- **medium** `power.no-current` Net V_OK2: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_OK2" = <amps>}
- **medium** `power.no-current` Net V_SI: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_SI" = <amps>}
- **medium** `power.no-current` Net V_THR: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_THR" = <amps>}
- **medium** `power.no-current` Net V_Z1: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_Z1" = <amps>}
- **medium** `power.no-current` Net V_Z2: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"V_Z2" = <amps>}
- **low** `power.no-source` Net P_D1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"P_D1" = ["U1"]}
- **low** `power.no-source` Net P_D2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"P_D2" = ["U1"]}
- **low** `power.no-source` Net P_D3: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"P_D3" = ["U1"]}
- **low** `power.no-source` Net VEH_B: U7 found, but no load pad besides capacitors and test points
- **low** `power.name-source` Net VEH_OUT: 2 parts could feed it (J3, D8) and the step names none: computed with each as the only source, the worst, J3, is reported — name what feeds it in the step: sources = {"VEH_OUT" = ["J3"]}
- **low** `power.no-source` Net VEH_V: U7 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net VH_AN: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VH_AN" = ["U1"]}
- **low** `power.no-source` Net VH_AP: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VH_AP" = ["U1"]}
- **low** `power.no-source` Net VH_CMP: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VH_CMP" = ["U1"]}
- **low** `power.no-source` Net VH_HYS: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VH_HYS" = ["U1"]}
- **low** `power.no-source` Net VH_LDO: U6 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net VH_ON: U6 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net VH_OP: U6 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net VMIN: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VMIN" = ["U1"]}
- **low** `power.no-source` Net VREF: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VREF" = ["U1"]}
- **low** `power.no-source` Net V_AN: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_AN" = ["U1"]}
- **low** `power.no-source` Net V_AP: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_AP" = ["U1"]}
- **low** `power.no-source` Net V_CAN_T: JP4 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_D1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_D1" = ["U1"]}
- **low** `power.no-source` Net V_D2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_D2" = ["U1"]}
- **low** `power.no-source` Net V_D3: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_D3" = ["U1"]}
- **low** `power.no-source` Net V_DCO: U6 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_DH1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_DH1" = ["U1"]}
- **low** `power.no-source` Net V_DH2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_DH2" = ["U1"]}
- **low** `power.no-source` Net V_DISM: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_DISM" = ["U1"]}
- **low** `power.no-source` Net V_DIV1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_DIV1" = ["U1"]}
- **low** `power.no-source` Net V_DIV2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_DIV2" = ["U1"]}
- **low** `power.no-source` Net V_HLDO: U6 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_KEYM: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_KEYM" = ["U1"]}
- **low** `power.no-source` Net V_L1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_L1" = ["U1"]}
- **low** `power.no-source` Net V_L2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_L2" = ["U1"]}
- **low** `power.no-source` Net V_L3: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_L3" = ["U1"]}
- **low** `power.no-source` Net V_L4: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_L4" = ["U1"]}
- **low** `power.no-source` Net V_O1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_O1" = ["U1"]}
- **low** `power.no-source` Net V_OA2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_OA2" = ["U1"]}
- **low** `power.no-source` Net V_ON1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_ON1" = ["U1"]}
- **low** `power.no-source` Net V_ON2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_ON2" = ["U1"]}
- **low** `power.no-source` Net V_REF1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_REF1" = ["U1"]}
- **low** `power.no-source` Net V_REF2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_REF2" = ["U1"]}
- **low** `power.name-source` Net V_SI: 2 parts could feed it (Q100, Q101) and the step names none: computed with each as the only source, the worst, Q100, is reported — name what feeds it in the step: sources = {"V_SI" = ["Q100"]}
- **low** `power.no-source` Net V_SNS: FB61 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_SPARE: U156 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_THO: U156 found, but no load pad besides capacitors and test points
- **low** `power.name-source` Net V_THR: 2 parts could feed it (J8, D154) and the step names none: computed with each as the only source, the worst, J8, is reported — name what feeds it in the step: sources = {"V_THR" = ["J8"]}
- **low** `power.no-source` Net V_TN: U155 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_TP: U155 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V_ZF1: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_ZF1" = ["U1"]}
- **low** `power.no-source` Net V_ZF2: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V_ZF2" = ["U1"]}
- **low** `power.no-source` Net X_MID: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"X_MID" = ["U1"]}
- **low** `power.no-voltage` 4 net(s) without a known voltage: VEH_OUT, V_LEDP, V_Z1, V_Z2: their drop is judged at 100 / 250 mV, not in percent — voltages = {<net> = <volts>} in the step
- **low** `power.ground` The way back through GND was not checked: up to 3.9 A flows out on the rails, and drop, vias and pours are computed on the supply side only — give the return its current and its connector: currents = {GND = 3.9}, sources = {GND = ["<ref>"]}

## Method

Each net is a resistor network of its tracks, vias, pad lands and zone fills (0.25 mm cells); sources are held at 0 V and loads draw their current. Track and via limits: I = 0.048·ΔT^0.44·A^0.725 (A in mil²) at the rise above; vias on their 20 µm plating. `each` = every load alone carries the net current (worst case per path), `share` = the current splits between loads by pad area. A rail without a given current uses the regulator's rated output, else 0.5 A.
