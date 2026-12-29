# Power nets: vehicle_controller.kicad_pcb

33 nets analysed · 0 high, 8 medium, 4 low, 0 waived · copper F.Cu 35 µm, In1.Cu 17.5 µm, In2.Cu 17.5 µm, B.Cu 35 µm at 25 °C · limits at 10 K rise

| net | class | source | I (A) | mode | worst load | R (mΩ) | drop (mV) | drop % | loss (W) | worst via (A / limit) |
|---|---|---|---|---|---|---|---|---|---|---|
| +12V | Rail | Q1 (step) | 26 (table) | share | F4 | 0.21 | 4.2 | 0.03 | 0.101 | 1.02 / 1.78 |
| +12V_AUX | Rail | J7 (connector) | 0.5 (table) | share | F8 | 59.82 | 29.9 | 0.25 | 0.015 | 0.50 / 1.60 |
| +12V_FAN | Rail | F2 (step) | 10 (table) | share | U10 | 0.34 | 3.4 | 0.02 | 0.034 | 0.91 / 1.60 |
| +12V_LOG | Feed | F4 (step) | 1.3 (table) | share | F8 | 85.15 | 67.4 | 0.48 | 0.065 | 0.59 / 1.60 |
| +12V_OUT | Rail | F3 (step) | 6.5 (table) | share | U12 | 1.12 | 5.7 | 0.04 | 0.032 | 0.38 / 1.60 |
| +12V_PUMP | Rail | F1 (step) | 10 (table) | share | U9 | 0.39 | 3.9 | 0.03 | 0.039 | 0.89 / 1.60 |
| +3V3 | Rail | U4 (step) | 0.3 (table) | share | D26 | 105.52 | 4.9 | 0.15 | 0.000 | 0.30 / 1.60 |
| +3V3A | Rail | FB1 (series part) | 0.03 (table) | share | U1 | 60.60 | 1.8 | 0.06 | 0.000 | 0.03 / 1.60 |
| +5V | Feed | L1 (step) | 1.35 (table) | share | U13 | 89.56 | 56.7 | 1.13 | 0.047 | 0.80 / 1.60 |
| 5V_A1 | Rail | U5 (output pin) | 0.02 (table) | share | D6 | 12.71 | 0.1 | 0.00 | 0.000 | 0.01 / 1.60 |
| 5V_A2 | Rail | U6 (output pin) | 0.02 (table) | share | F6 | 2.31 | 0.0 | 0.00 | 0.000 |  |
| 5V_BL | Rail | U8 (output pin) | 0.01 (table) | each | Q3 | 11.76 | 0.1 | 0.00 | 0.000 |  |
| 5V_WS | Rail | U7 (output pin) | 0.05 (table) | share | D8 | 62.22 | 1.2 | 0.02 | 0.000 | 0.00 / 1.60 |
| APPS1_5V | Rail | J3 (connector) | 0.5 (default) | share | F5 | 49.35 | 24.7 | 0.49 | 0.012 | 0.50 / 1.60 |
| APPS2_5V | Rail | J4 (connector) | 0.5 (default) | share | F6 | 12.03 | 6.0 | 0.12 | 0.003 | 0.00 / 1.60 |
| BK_SW | Power | U3 (step) | 1.7 (table) | each | L1 | 1.81 | 3.1 |  | 0.005 |  |
| BP_REF | Rail | J5 | | | | | | | | |
| BRAKE_LIGHT | Out | U11 (step) | 1.5 (table) | share | J13 | 0.67 | 1.0 | 0.01 | 0.002 |  |
| BUZZER | Out | U11 (step) | 1 (table) | share | J13 | 0.41 | 0.4 | 0.00 | 0.000 |  |
| DISP_5V | Rail | J14 (connector) | 0.5 (default) | share | F9 | 59.49 | 29.7 | 0.59 | 0.015 | 0.50 / 1.60 |
| FAN_OUT | Rail | U10 (step) | 10 (table) | share | J12 | 0.17 | 1.7 | 0.01 | 0.017 | 0.41 / 1.78 |
| LEDBAR_5V | Rail | J7 (connector) | 0.5 (default) | share | F10 | 25.61 | 12.8 | 0.26 | 0.006 |  |
| PUMP_OUT | Rail | U9 (step) | 10 (table) | share | J11 | 0.17 | 1.7 | 0.01 | 0.017 | 0.41 / 1.78 |
| SPARE1 | Out | U12 (step) | 2 (table) | share | J13 | 1.76 | 3.5 | 0.03 | 0.007 |  |
| SPARE2 | Out | U12 (step) | 2 (table) | share | J13 | 1.59 | 3.2 | 0.02 | 0.006 |  |
| START_LAMP | Rail | J7 (connector) | 0.5 (default) | each | Q5 | 8.16 | 4.1 |  | 0.002 |  |
| V12_AD | Default | ? | | | | | | | | |
| V33_IN | Rail | D3 (step) | 0.3 (table) | share | D4 | 25.46 | 4.1 | 0.09 | 0.001 | 0.30 / 1.60 |
| VBUS | Rail | J15 (connector) | 0.5 (default) | share | D4 | 45.03 | 17.9 | 0.36 | 0.008 | 0.50 / 1.60 |
| VCAP | Default | ? | | | | | | | | |
| VGATE | Default | U2 (output pin) | 0.5 (default) | each | Q1 | 31.35 | 15.7 |  | 0.008 |  |
| VIN | Rail | J1 (step) | 26 (table) | each | Q1 | 0.09 | 2.4 | 0.02 | 0.063 | 1.53 / 1.78 |
| WS_5V | Rail | J8 (connector) | 0.5 (default) | share | F7 | 27.81 | 13.9 | 0.28 | 0.007 | 0.50 / 1.60 |

## Switching loops

| switch node | parts | plan area (mm²) |
|---|---|---|
| BK_SW | U3 → C9 | 3.2 |

## Findings

- **medium** `power.no-current` Net APPS1_5V: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"APPS1_5V" = <amps>}
- **medium** `power.no-current` Net APPS2_5V: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"APPS2_5V" = <amps>}
- **medium** `power.no-current` Net DISP_5V: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"DISP_5V" = <amps>}
- **medium** `power.no-current` Net LEDBAR_5V: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"LEDBAR_5V" = <amps>}
- **medium** `power.no-current` Net START_LAMP: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"START_LAMP" = <amps>}
- **medium** `power.no-current` Net VBUS: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"VBUS" = <amps>}
- **medium** `power.no-current` Net VGATE: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"VGATE" = <amps>}
- **medium** `power.no-current` Net WS_5V: no current given and none estimated, 0.5 A assumed — add the current to the step: currents = {"WS_5V" = <amps>}
- **low** `power.no-source` Net BP_REF: J5 found, but no load pad besides capacitors and test points
- **low** `power.no-source` Net V12_AD: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"V12_AD" = ["U1"]}
- **low** `power.no-source` Net VCAP: no source found (no output pin, connector, series part, diode or transistor from another rail), drop not computed — name the source in the step: sources = {"VCAP" = ["U1"]}
- **low** `power.ground` The way back through GND was not checked: up to 26 A flows out on the rails, and drop, vias and pours are computed on the supply side only — give the return its current and its connector: currents = {GND = 26}, sources = {GND = ["<ref>"]}

## Method

Each net is a resistor network of its tracks, vias, pad lands and zone fills (0.25 mm cells); sources are held at 0 V and loads draw their current. Track and via limits: I = 0.048·ΔT^0.44·A^0.725 (A in mil²) at the rise above; vias on their 20 µm plating. `each` = every load alone carries the net current (worst case per path), `share` = the current splits between loads by pad area. A rail without a given current uses the regulator's rated output, else 0.5 A.
