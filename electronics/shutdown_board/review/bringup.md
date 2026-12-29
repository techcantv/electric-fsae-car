# Bring-up plan: FSAE EV shutdown board rev A

Generated 2026-12-28 by npi.test.bringup from fsae_ev_shutdown_board.kicad_sch, testpoints.csv, dft.json, requirements.toml, parts.toml. Fill the measured values into bringup.json (or the dashboard's form) and run `python3 -m npi.test.bringup --results test/bringup.json --requirements requirements.toml` to carry them into the requirements.

## Power tree

- Supply inputs: +12V_IN at J1 (16 V)
- Never connect a supply to any other rail: the ones below are made on the board or not certain to be inputs. `source = true` or `source = false` on a [[net]] in parts.toml corrects this list.
- Loads: D101 (LED driven by ST_BSPD (U29 pin 1Y0)), D102 (LED driven by ST_IMD (U29 pin 1Y1)), D103 (LED driven by ST_BMS (U29 pin 1Y2)), D104 (LED driven by +5VL (U24 pin VDD, U25 pin S))
- Board class: power; bench supply limits: sources 0.5 A, regulator stages 1 A, loads 3 A (a `current` on a [[net]] in parts.toml or an estimate in the DFMEA overrides)
- Current meter: in series with +12V_IN: lift F1 (or clip across it) and insert the meter

## Probe points

| Net | Point | Kind | Side | x, y (mm) |
|---|---|---|---|---|
| +12V_IN | J1-1 | connector | both | 99.00, 8.50 |
| GND | J1-2 | connector | both | 102.00, 8.50 |
| GND | J10-10 | connector | both | 22.10, 88.50 |
| GND | J10-11 | connector | both | 19.10, 88.50 |
| GND | J11-4 | connector | both | 8.50, 61.90 |
| GND | J5-2 | connector | both | 8.50, 20.90 |
| GND | J6-2 | connector | both | 8.50, 35.40 |
| GND | J7-3 | connector | both | 8.50, 47.10 |
| GND | J7-4 | connector | both | 11.50, 53.10 |
| GND | J8-10 | connector | both | 58.10, 88.50 |
| GND | J8-2 | connector | both | 67.10, 91.50 |
| GND | J8-4 | connector | both | 61.10, 91.50 |
| GND | J9-5 | connector | both | 103.10, 88.50 |
| GND | J9-6 | connector | both | 100.10, 88.50 |
| GND | J9-7 | connector | both | 97.10, 88.50 |
| GND | TP2-1 | testpoint | top | 113.00, 18.00 |
| GND | TP3-1 | testpoint | top | 117.60, 84.00 |
| VS_I | J7-1 | connector | both | 8.50, 53.10 |
| VS_P1 | J5-1 | connector | both | 8.50, 23.90 |
| VS_P2 | J6-1 | connector | both | 8.50, 38.40 |

## Scope points

None: no switching regulator or switch node on this board.

## Steps

| # | Stage | What | Expected | Limits | Probe | Verifies |
|---|---|---|---|---|---|---|
| 1 | before power | Resistance +12V_IN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J1-1 |  |
| 2 | before power | Resistance VS_I to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J7-1 |  |
| 3 | before power | Resistance VS_P1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J5-1 |  |
| 4 | before power | Resistance VS_P2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J6-1 |  |
| 5 | before power | Resistance V_FUSED to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 6 | sources | Apply 16 V to +12V_IN at J1 (12V IN: +12V_IN on pin 1, ground on pin 2) (bench supply, current limit 0.5 A); measure +12V_IN at J1-1; PWR-1 asks: Works from 9 to 16 V; survives reversed 12 V and 40 V load dump; every branch fused (more than this one reading: set pass by hand once all of it is checked) | 16 V | 9 to 16 V | J1-1 | PWR-1 |
| 7 | sources | Idle current from the supply into +12V_IN (in series with +12V_IN: lift F1 (or clip across it) and insert the meter) | < 500 mA | <= 500 mA |  |  |
| 8 | other rails | VS_I at J7-1: measure only, do not feed (U7 makes it) |  |  | J7-1 |  |
| 9 | other rails | VS_P1 at J5-1: measure only, do not feed (U5 makes it) |  |  | J5-1 |  |
| 10 | other rails | VS_P2 at J6-1: measure only, do not feed (U6 makes it) |  |  | J6-1 |  |
| 11 | other rails | V_FUSED at any pin of the net: measure only, do not feed (it comes from +12V_IN through F1) | 16 V | 15.2 to 16.8 V |  |  |
| 12 | loads | D101 (LED driven by ST_BSPD (U29 pin 1Y0)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 13 | loads | D102 (LED driven by ST_IMD (U29 pin 1Y1)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 14 | loads | D103 (LED driven by ST_BMS (U29 pin 1Y2)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 15 | loads | D104 (LED driven by +5VL (U24 pin VDD, U25 pin S)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 16 | loads | Supply current with every load running (in series with +12V_IN: lift F1 (or clip across it) and insert the meter) | < 3000 mA | <= 3000 mA |  |  |
| 17 | requirements | SAFE-4: After a trip the circuit stays open until the button at the car is pressed and let go with the fault gone; buttons, TSMS or a stuck reset button cannot close it (EV.8.2.3) | checked by hand |  |  | SAFE-4 |
| 18 | requirements | SAFE-5: No single welded contact, shorted relay driver or stuck latch keeps a real fault from opening the circuit | checked by hand |  |  | SAFE-5 |
| 19 | requirements | SAFE-6: Healthy, open and shorted BMS and IMD wires are told apart; open and shorted wires read as a fault | checked by hand |  |  | SAFE-6 |
| 20 | requirements | IO-2: Status light: green on and red off without fault; green off and red flashing 2.5 to 5 Hz at 50 % after a BMS or IMD fault until reset (EV.6.1.7) | checked by hand |  |  | IO-2 |
| 21 | requirements | IO-4: The red roll hoop light does not flash falsely while the IMD starts (FAQ 387): blanked for the first 7.7 to 10.8 s | checked by hand |  |  | IO-4 |
| 22 | requirements | IO-5: Status lines and pressure copies to the vehicle controller, connector pins as in its INTERFACE.md; faults on those wires do not change this board's thresholds | checked by hand |  |  | IO-5 |

## Go / no-go

1. **Resistance +12V_IN to GND (board unpowered, meter on ohms)** Probe: J1-1 (connector, both, 99.0, 8.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
2. **Resistance VS_I to GND (board unpowered, meter on ohms)** Probe: J7-1 (connector, both, 8.5, 53.1 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
3. **Resistance VS_P1 to GND (board unpowered, meter on ohms)** Probe: J5-1 (connector, both, 8.5, 23.9 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
4. **Resistance VS_P2 to GND (board unpowered, meter on ohms)** Probe: J6-1 (connector, both, 8.5, 38.4 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
5. **Resistance V_FUSED to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
6. **Apply 16 V to +12V_IN at J1 (12V IN: +12V_IN on pin 1, ground on pin 2) (bench supply, current limit 0.5 A); measure +12V_IN at J1-1; PWR-1 asks: Works from 9 to 16 V; survives reversed 12 V and 40 V load dump; every branch fused (more than this one reading: set pass by hand once all of it is checked)** Probe: J1-1 (connector, both, 99.0, 8.5 mm). No-go: outside 9 to 16 V: the supply, the lead or a load pulling the rail down.
7. **Idle current from the supply into +12V_IN (in series with +12V_IN: lift F1 (or clip across it) and insert the meter)** No-go: at the limit or warm parts: a short or a reversed part; power off.
8. **VS_I at J7-1: measure only, do not feed (U7 makes it)** Probe: J7-1 (connector, both, 8.5, 53.1 mm). No-go: 0 V: what makes this rail is off; set `voltage` on a [[net]] entry in parts.toml for a limit.
9. **VS_P1 at J5-1: measure only, do not feed (U5 makes it)** Probe: J5-1 (connector, both, 8.5, 23.9 mm). No-go: 0 V: what makes this rail is off; set `voltage` on a [[net]] entry in parts.toml for a limit.
10. **VS_P2 at J6-1: measure only, do not feed (U6 makes it)** Probe: J6-1 (connector, both, 8.5, 38.4 mm). No-go: 0 V: what makes this rail is off; set `voltage` on a [[net]] entry in parts.toml for a limit.
11. **V_FUSED at any pin of the net: measure only, do not feed (it comes from +12V_IN through F1)** No-go: outside the limits: what makes this rail, or a load on it.
12. **D101 (LED driven by ST_BSPD (U29 pin 1Y0)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
13. **D102 (LED driven by ST_IMD (U29 pin 1Y1)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
14. **D103 (LED driven by ST_BMS (U29 pin 1Y2)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
15. **D104 (LED driven by +5VL (U24 pin VDD, U25 pin S)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
16. **Supply current with every load running (in series with +12V_IN: lift F1 (or clip across it) and insert the meter)** No-go: above the limit: something hot; thermal camera on the regulators and the MCU.
17. **SAFE-4: After a trip the circuit stays open until the button at the car is pressed and let go with the fault gone; buttons, TSMS or a stuck reset button cannot close it (EV.8.2.3)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-4 min / max / unit in requirements.toml.
18. **SAFE-5: No single welded contact, shorted relay driver or stuck latch keeps a real fault from opening the circuit** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-5 min / max / unit in requirements.toml.
19. **SAFE-6: Healthy, open and shorted BMS and IMD wires are told apart; open and shorted wires read as a fault** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-6 min / max / unit in requirements.toml.
20. **IO-2: Status light: green on and red off without fault; green off and red flashing 2.5 to 5 Hz at 50 % after a BMS or IMD fault until reset (EV.6.1.7)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-2 min / max / unit in requirements.toml.
21. **IO-4: The red roll hoop light does not flash falsely while the IMD starts (FAQ 387): blanked for the first 7.7 to 10.8 s** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-4 min / max / unit in requirements.toml.
22. **IO-5: Status lines and pressure copies to the vehicle controller, connector pins as in its INTERFACE.md; faults on those wires do not change this board's thresholds** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-5 min / max / unit in requirements.toml.
