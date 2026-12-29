# Bring-up plan: FSAE EV vehicle controller rev A

Generated 2026-12-28 by npi.test.bringup from vehicle_controller.kicad_sch, testpoints.csv, pinmap.json, dft.json, requirements.toml, parts.toml. Fill the measured values into bringup.json (or the dashboard's form) and run `python3 -m npi.test.bringup --results test/bringup.json --requirements requirements.toml` to carry them into the requirements.

## Power tree

- Supply inputs: VIN at J1 (29 V), VBUS at J15 (5 V)
- Never connect a supply to any other rail: the ones below are made on the board or not certain to be inputs. `source = true` or `source = false` on a [[net]] in parts.toml corrects this list.
- U3 (LMR14030-Q1, switching): +12V_LOG -> +5V, 5 V expected
- U5 (TPS7B6950-Q1, linear): +12V_LOG -> 5V_A1, 5 V expected
- U6 (TPS7B6950-Q1, linear): +12V_LOG -> 5V_A2, 5 V expected
- U7 (TPS7B6950-Q1, linear): +12V_LOG -> 5V_WS, 5 V expected
- U8 (TPS7B6950-Q1, linear): +12V_LOG -> 5V_BL, 5 V expected
- Loads: U1 STM32G473VET6 (MCU), D5 (LED on +3V3), D36 (LED driven by LED_HB (U1 pin PB9)), D37 (LED driven by LED_R2D (U1 pin PC12)), D38 (LED driven by LED_CAN1 (U1 pin PE0)), D39 (LED driven by LED_CAN2 (U1 pin PE1)), D40 (LED driven by LED_FAULT (U1 pin PE2))
- Board class: power; bench supply limits: sources 0.5 A, regulator stages 1 A, loads 3 A (a `current` on a [[net]] in parts.toml or an estimate in the DFMEA overrides)
- Current meter: no series part on VIN: read the bench supply's current, or put the meter in the VIN lead

## Probe points

| Net | Point | Kind | Side | x, y (mm) |
|---|---|---|---|---|
| +12V | F1-1 | tht | both | 22.50, 59.00 |
| +12V | F1-1 | tht | both | 19.10, 59.00 |
| +12V | F2-1 | tht | both | 31.00, 59.00 |
| +12V | F2-1 | tht | both | 27.60, 59.00 |
| +12V | F3-1 | tht | both | 39.50, 59.00 |
| +12V | F3-1 | tht | both | 36.10, 59.00 |
| +12V | F4-1 | tht | both | 48.00, 59.00 |
| +12V | F4-1 | tht | both | 44.60, 59.00 |
| +12V | TP2-1 | testpoint | top | 49.50, 53.00 |
| +12V_AUX | J7-4 | connector | both | 111.50, 39.00 |
| +12V_FAN | F2-2 | tht | both | 31.00, 68.92 |
| +12V_FAN | F2-2 | tht | both | 27.60, 68.92 |
| +12V_LOG | F4-2 | tht | both | 48.00, 68.92 |
| +12V_LOG | F4-2 | tht | both | 44.60, 68.92 |
| +12V_OUT | F3-2 | tht | both | 39.50, 68.92 |
| +12V_OUT | F3-2 | tht | both | 36.10, 68.92 |
| +12V_PUMP | F1-2 | tht | both | 22.50, 68.92 |
| +12V_PUMP | F1-2 | tht | both | 19.10, 68.92 |
| +3V3 | J16-4 | connector | top | 103.53, 71.53 |
| +3V3 | J17-1 | header | top | 79.04, 21.80 |
| +3V3 | TP4-1 | testpoint | top | 79.00, 17.75 |
| +5V | TP3-1 | testpoint | top | 55.00, 51.75 |
| 5V_BL | TP8-1 | testpoint | top | 44.25, 34.50 |
| GND | J10-3 | connector | both | 67.50, 91.50 |
| GND | J10-7 | connector | both | 70.50, 88.50 |
| GND | J11-1 | connector | both | 21.00, 91.50 |
| GND | J11-2 | connector | both | 18.00, 91.50 |
| GND | J12-1 | connector | both | 33.00, 91.50 |
| GND | J12-2 | connector | both | 30.00, 91.50 |
| GND | J13-1 | connector | both | 51.00, 91.50 |
| GND | J13-2 | connector | both | 48.00, 91.50 |
| GND | J13-3 | connector | both | 45.00, 91.50 |
| GND | J13-4 | connector | both | 42.00, 91.50 |
| GND | J14-2 | connector | both | 63.50, 8.50 |
| GND | J14-5 | connector | both | 72.50, 8.50 |
| GND | J15-A1 | connector | top | 112.56, 59.25 |
| GND | J15-A12 | connector | top | 112.56, 52.75 |
| GND | J15-B1 | connector | top | 112.56, 52.75 |
| GND | J15-B12 | connector | top | 112.56, 59.25 |
| GND | J15-SH | connector | both | 113.47, 60.32 |
| GND | J15-SH | connector | both | 117.65, 60.32 |
| GND | J15-SH | connector | both | 113.47, 51.68 |
| GND | J15-SH | connector | both | 117.65, 51.68 |
| GND | J16-6 | connector | top | 103.53, 73.72 |
| GND | J16-9 | connector | top | 103.53, 76.88 |
| GND | J16-SH | connector | top | 107.83, 77.83 |
| GND | J16-SH | connector | top | 118.17, 77.83 |
| GND | J16-SH | connector | top | 103.53, 66.67 |
| GND | J16-SH | connector | top | 118.62, 64.33 |
| GND | J17-3 | header | top | 77.77, 21.80 |
| GND | J17-5 | header | top | 76.50, 21.80 |
| GND | J17-9 | header | top | 73.96, 21.80 |
| GND | J2-1 | connector | both | 3.56, 60.56 |
| GND | J2-1 | connector | both | 3.56, 65.00 |
| GND | J2-1 | connector | both | 3.56, 69.44 |
| GND | J2-1 | connector | both | 8.00, 60.56 |
| GND | J2-1 | connector | both | 8.00, 65.00 |
| GND | J2-1 | connector | both | 8.00, 69.44 |
| GND | J2-1 | connector | both | 12.44, 60.56 |
| GND | J2-1 | connector | both | 12.44, 65.00 |
| GND | J2-1 | connector | both | 12.44, 69.44 |
| GND | J3-3 | connector | both | 20.00, 8.50 |
| GND | J4-3 | connector | both | 34.50, 8.50 |
| GND | J5-4 | connector | both | 52.00, 8.50 |
| GND | J6-10 | connector | both | 91.00, 88.50 |
| GND | J6-11 | connector | both | 88.00, 88.50 |
| GND | J7-2 | connector | both | 111.50, 33.00 |
| GND | J8-13 | connector | both | 93.20, 11.50 |
| GND | J8-14 | connector | both | 96.20, 11.50 |
| GND | J8-15 | connector | both | 99.20, 11.50 |
| GND | J8-16 | connector | both | 102.20, 11.50 |
| GND | J8-5 | connector | both | 93.20, 8.50 |
| GND | J8-6 | connector | both | 96.20, 8.50 |
| GND | J9-3 | connector | both | 111.50, 20.50 |
| GND | J9-6 | connector | both | 108.50, 20.50 |
| GND | TP1-1 | testpoint | top | 8.50, 11.25 |
| NRST | J17-10 | header | top | 73.96, 25.70 |
| RESET_SW | J6-9 | connector | both | 94.00, 88.50 |
| SD_CLK | J16-5 | connector | top | 103.53, 72.62 |
| SWCLK | J17-4 | header | top | 77.77, 25.70 |
| SWDIO | J17-2 | header | top | 79.04, 25.70 |
| USB_CC1 | J15-A5 | connector | top | 112.56, 57.25 |
| USB_CC2 | J15-B5 | connector | top | 112.56, 54.25 |
| USB_CN | J15-A7 | connector | top | 112.56, 55.75 |
| USB_CN | J15-B7 | connector | top | 112.56, 56.75 |
| USB_CP | J15-A6 | connector | top | 112.56, 56.25 |
| USB_CP | J15-B6 | connector | top | 112.56, 55.25 |
| VBUS | J15-A4 | connector | top | 112.56, 58.45 |
| VBUS | J15-A9 | connector | top | 112.56, 53.55 |
| VBUS | J15-B4 | connector | top | 112.56, 53.55 |
| VBUS | J15-B9 | connector | top | 112.56, 58.45 |
| VIN | J1-1 | connector | both | 3.56, 45.56 |
| VIN | J1-1 | connector | both | 3.56, 50.00 |
| VIN | J1-1 | connector | both | 3.56, 54.44 |
| VIN | J1-1 | connector | both | 8.00, 45.56 |
| VIN | J1-1 | connector | both | 8.00, 50.00 |
| VIN | J1-1 | connector | both | 8.00, 54.44 |
| VIN | J1-1 | connector | both | 12.44, 45.56 |
| VIN | J1-1 | connector | both | 12.44, 50.00 |
| VIN | J1-1 | connector | both | 12.44, 54.44 |

## Scope points

- +5V: Ripple on +5V at TP3 (scope, AC coupled, 20 MHz bandwidth, ground spring) at TP3
- BK_BOOT: Switching node BK_BOOT of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating
- BK_SW: Switching node BK_SW of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating
- BOOT0: Switching node BOOT0 (scope, 10x probe, short ground): clean edges, no ringing above the switch rating
- SWCLK: Switching node SWCLK (scope, 10x probe, short ground): clean edges, no ringing above the switch rating at J17-4
- SWDIO: Switching node SWDIO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating at J17-2
- SWO: Switching node SWO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating

## Steps

| # | Stage | What | Expected | Limits | Probe | Verifies |
|---|---|---|---|---|---|---|
| 1 | before power | Resistance VIN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J1-1 |  |
| 2 | before power | Resistance VBUS to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J15-A4, J15-A9, J15-B4, J15-B9 |  |
| 3 | before power | Resistance +5V to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP3 |  |
| 4 | before power | Resistance 5V_A1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 5 | before power | Resistance 5V_A2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 6 | before power | Resistance 5V_WS to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 7 | before power | Resistance 5V_BL to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP8 |  |
| 8 | before power | Resistance +12V to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F1, F2, F3, F4, TP2 |  |
| 9 | before power | Resistance +12V_AUX to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J7-4 |  |
| 10 | before power | Resistance +12V_FAN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F2 |  |
| 11 | before power | Resistance +12V_LOG to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F4 |  |
| 12 | before power | Resistance +12V_OUT to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F3 |  |
| 13 | before power | Resistance +12V_PUMP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F1 |  |
| 14 | before power | Resistance +3V3 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J16-4, J17-1, TP4 |  |
| 15 | before power | Resistance V12_AD to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 16 | before power | Resistance V33_IN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 17 | before power | Resistance VCAP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 18 | sources | Apply 29 V to VIN at J1 (+12V IN: VIN on pin 1) (bench supply, current limit 0.5 A); measure VIN at J1-1 | 29 V | 27.55 to 30.45 V | J1-1 |  |
| 19 | sources | Idle current from the supply into VIN (no series part on VIN: read the bench supply's current, or put the meter in the VIN lead) | < 500 mA | <= 500 mA |  |  |
| 20 | sources | Apply 5 V to VBUS at J15 (USB-C: VBUS on pin A4/A9/B4/B9, ground on pin A1/A12/B1/B12) (USB supply or a bench supply on a USB cable, current limit 0.5 A); measure VBUS at J15-A4, J15-A9, J15-B4, J15-B9 | 5 V | 4.75 to 5.25 V | J15-A4, J15-A9, J15-B4, J15-B9 |  |
| 21 | sources | Idle current from the supply into VBUS (no series part on VBUS: read the bench supply's current, or put the meter in the VBUS lead) | < 500 mA | <= 500 mA |  |  |
| 22 | regulators | U3 (LMR14030-Q1, switching regulator from +12V_LOG): +5V at TP3; supply limit 1 A | 5 V | 4.75 to 5.25 V | TP3 |  |
| 23 | regulators | Ripple on +5V at TP3 (scope, AC coupled, 20 MHz bandwidth, ground spring) | < 100 mVpp | <= 100 mVpp | TP3 |  |
| 24 | regulators | Switching node BK_BOOT of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating | square wave |  |  |  |
| 25 | regulators | Switching node BK_SW of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating | square wave |  |  |  |
| 26 | regulators | U5 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_A1 at the output pin; supply limit 1 A | 5 V | 4.75 to 5.25 V |  |  |
| 27 | regulators | U6 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_A2 at the output pin; supply limit 1 A | 5 V | 4.75 to 5.25 V |  |  |
| 28 | regulators | U7 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_WS at the output pin; supply limit 1 A | 5 V | 4.75 to 5.25 V |  |  |
| 29 | regulators | U8 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_BL at TP8; supply limit 1 A | 5 V | 4.75 to 5.25 V | TP8 |  |
| 30 | regulators | Switching node BOOT0 (scope, 10x probe, short ground): clean edges, no ringing above the switch rating | square wave |  |  |  |
| 31 | regulators | Switching node SWCLK (scope, 10x probe, short ground): clean edges, no ringing above the switch rating | square wave |  | J17-4 |  |
| 32 | regulators | Switching node SWDIO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating | square wave |  | J17-2 |  |
| 33 | regulators | Switching node SWO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating | square wave |  |  |  |
| 34 | other rails | +12V at F1, F2, F3, F4, TP2: measure only, do not feed (it comes from VIN through Q1) | 12 V | 11.4 to 12.6 V | F1, F2, F3, F4, TP2 |  |
| 35 | other rails | +12V_AUX at J7-4: measure only, do not feed (it comes from VIN through F8, F4, Q1) | 12 V | 11.4 to 12.6 V | J7-4 |  |
| 36 | other rails | +12V_FAN at F2: measure only, do not feed (it comes from VIN through F2, Q1) | 12 V | 11.4 to 12.6 V | F2 |  |
| 37 | other rails | +12V_LOG at F4: measure only, do not feed (it comes from VIN through F4, Q1) | 12 V | 11.4 to 12.6 V | F4 |  |
| 38 | other rails | +12V_OUT at F3: measure only, do not feed (it comes from VIN through F3, Q1) | 12 V | 11.4 to 12.6 V | F3 |  |
| 39 | other rails | +12V_PUMP at F1: measure only, do not feed (it comes from VIN through F1, Q1) | 12 V | 11.4 to 12.6 V | F1 |  |
| 40 | other rails | +3V3 at J16-4, J17-1, TP4: measure only, do not feed (U4 makes it) | 3.3 V | 3.135 to 3.465 V | J16-4, J17-1, TP4 |  |
| 41 | loads | D5 (LED on +3V3) lit | lit |  |  |  |
| 42 | loads | D36 (LED driven by LED_HB (U1 pin PB9)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 43 | loads | D37 (LED driven by LED_R2D (U1 pin PC12)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 44 | loads | D38 (LED driven by LED_CAN1 (U1 pin PE0)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 45 | loads | D39 (LED driven by LED_CAN2 (U1 pin PE1)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 46 | loads | D40 (LED driven by LED_FAULT (U1 pin PE2)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 47 | loads | Connect the programmer to U1 STM32G473VET6 (CAN1_RX, CAN1_TX, CAN2_RX, CAN2_TX, DISP_RX, DISP_TX, NRST, SWCLK, SWDIO) and read the device ID; flash a blink | ID read, blinks |  |  |  |
| 48 | loads | Toggle the output pins from firmware and watch them, with motors, relays' loads and heaters disconnected: LED_FAULT (PE2), PUMP_EN (PE7), FAN_EN (PE8), SD_CS (PE11), BUZZ_EN (PE15), SP1_EN (PB10) | toggling |  |  |  |
| 49 | loads | Supply current with every load running (no series part on VIN: read the bench supply's current, or put the meter in the VIN lead) | < 3000 mA | <= 3000 mA |  |  |
| 50 | requirements | PWR-1: Runs from the car's 12 V battery, 9 to 16 V on +12V, survives a reversed battery and 40 V transients (TVS clamps below 35 V) | checked by hand |  |  | PWR-1 |
| 51 | requirements | PWR-2: +5V output 4.75 to 5.4 V at 2.5 A for logic and display |  | 4.75 to 5.4 V |  | PWR-2 |
| 52 | requirements | PWR-3: +3V3 output 3.3 V within 2 % at 300 mA |  | 3.23 to 3.37 V |  | PWR-3 |
| 53 | requirements | PWR-4: Pump and fan 10 A each, brake light 1.5 A, buzzer 1 A, two spares 2 A each; every branch behind its own blade fuse (EV.7.6) | checked by hand |  |  | PWR-4 |
| 54 | requirements | SAFE-1: T.4.2: two accelerator sensors with their own connector, supply and converter; more than 10 % apart, open or shorted for more than 100 ms: motor power off | checked by hand |  |  | SAFE-1 |
| 55 | requirements | SAFE-2: T.4.3: brake sensor fault for more than 100 ms: motor power off; J5 can be unplugged without touching board S |  | >= 100 ms |  | SAFE-2 |
| 56 | requirements | SAFE-3: EV.4.7: brake on and accelerator above 25 %: motor power off at once until the accelerator is below 5 % | checked by hand |  |  | SAFE-3 |
| 57 | requirements | SAFE-4: EV.10.6: ready to drive only with high voltage on, brake held and start button pressed; again after every shutdown | checked by hand |  |  | SAFE-4 |
| 58 | requirements | SAFE-5: EV.10.7: sound once for 1 to 3 s |  | 1 to 3 s |  | SAFE-5 |
| 59 | requirements | SAFE-7: Brake light comes on from the brake pressure (5 to 13 bar) with the controller chip dead | checked by hand |  |  | SAFE-7 |
| 60 | requirements | SAFE-8: Lost messages, a hung program or a stopped clock: no torque request, key relay open, every switch off within 25 ms (watchdog), 100 ms (motor controller silent) or 250 ms (battery silent) | checked by hand |  |  | SAFE-8 |
| 61 | requirements | IO-1: CAN 1 at 250 kbit/s to the battery management and charger, CAN 2 to the motor controller through board T; 120 ohm on each, can be cut | checked by hand |  |  | IO-1 |
| 62 | requirements | IO-2: Four wheel speeds, two water temperatures, ten status lines, start button with lamp | checked by hand |  |  | IO-2 |
| 63 | requirements | IO-3: microSD log, USB-C service port, serial display with 5 V, LED bar, SWD | checked by hand |  |  | IO-3 |

## Go / no-go

1. **Resistance VIN to GND (board unpowered, meter on ohms)** Probe: J1-1 (connector, both, 3.6, 45.6 mm); J1-1 (connector, both, 3.6, 50.0 mm); J1-1 (connector, both, 3.6, 54.4 mm); J1-1 (connector, both, 8.0, 45.6 mm); J1-1 (connector, both, 8.0, 50.0 mm); J1-1 (connector, both, 8.0, 54.4 mm); J1-1 (connector, both, 12.4, 45.6 mm); J1-1 (connector, both, 12.4, 50.0 mm); J1-1 (connector, both, 12.4, 54.4 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
2. **Resistance VBUS to GND (board unpowered, meter on ohms)** Probe: J15-A4 (connector, top, 112.6, 58.5 mm); J15-A9 (connector, top, 112.6, 53.5 mm); J15-B4 (connector, top, 112.6, 53.5 mm); J15-B9 (connector, top, 112.6, 58.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
3. **Resistance +5V to GND (board unpowered, meter on ohms)** Probe: TP3-1 (testpoint, top, 55.0, 51.8 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
4. **Resistance 5V_A1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
5. **Resistance 5V_A2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
6. **Resistance 5V_WS to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
7. **Resistance 5V_BL to GND (board unpowered, meter on ohms)** Probe: TP8-1 (testpoint, top, 44.2, 34.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
8. **Resistance +12V to GND (board unpowered, meter on ohms)** Probe: F1-1 (tht, both, 22.5, 59.0 mm); F1-1 (tht, both, 19.1, 59.0 mm); F2-1 (tht, both, 31.0, 59.0 mm); F2-1 (tht, both, 27.6, 59.0 mm); F3-1 (tht, both, 39.5, 59.0 mm); F3-1 (tht, both, 36.1, 59.0 mm); F4-1 (tht, both, 48.0, 59.0 mm); F4-1 (tht, both, 44.6, 59.0 mm); TP2-1 (testpoint, top, 49.5, 53.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
9. **Resistance +12V_AUX to GND (board unpowered, meter on ohms)** Probe: J7-4 (connector, both, 111.5, 39.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
10. **Resistance +12V_FAN to GND (board unpowered, meter on ohms)** Probe: F2-2 (tht, both, 31.0, 68.9 mm); F2-2 (tht, both, 27.6, 68.9 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
11. **Resistance +12V_LOG to GND (board unpowered, meter on ohms)** Probe: F4-2 (tht, both, 48.0, 68.9 mm); F4-2 (tht, both, 44.6, 68.9 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
12. **Resistance +12V_OUT to GND (board unpowered, meter on ohms)** Probe: F3-2 (tht, both, 39.5, 68.9 mm); F3-2 (tht, both, 36.1, 68.9 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
13. **Resistance +12V_PUMP to GND (board unpowered, meter on ohms)** Probe: F1-2 (tht, both, 22.5, 68.9 mm); F1-2 (tht, both, 19.1, 68.9 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
14. **Resistance +3V3 to GND (board unpowered, meter on ohms)** Probe: J16-4 (connector, top, 103.5, 71.5 mm); J17-1 (header, top, 79.0, 21.8 mm); TP4-1 (testpoint, top, 79.0, 17.8 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
15. **Resistance V12_AD to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
16. **Resistance V33_IN to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
17. **Resistance VCAP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
18. **Apply 29 V to VIN at J1 (+12V IN: VIN on pin 1) (bench supply, current limit 0.5 A); measure VIN at J1-1** Probe: J1-1 (connector, both, 3.6, 45.6 mm); J1-1 (connector, both, 3.6, 50.0 mm); J1-1 (connector, both, 3.6, 54.4 mm); J1-1 (connector, both, 8.0, 45.6 mm); J1-1 (connector, both, 8.0, 50.0 mm); J1-1 (connector, both, 8.0, 54.4 mm); J1-1 (connector, both, 12.4, 45.6 mm); J1-1 (connector, both, 12.4, 50.0 mm); J1-1 (connector, both, 12.4, 54.4 mm). No-go: outside 27.55 to 30.45 V: the supply, the lead or a load pulling the rail down.
19. **Idle current from the supply into VIN (no series part on VIN: read the bench supply's current, or put the meter in the VIN lead)** No-go: at the limit or warm parts: a short or a reversed part; power off.
20. **Apply 5 V to VBUS at J15 (USB-C: VBUS on pin A4/A9/B4/B9, ground on pin A1/A12/B1/B12) (USB supply or a bench supply on a USB cable, current limit 0.5 A); measure VBUS at J15-A4, J15-A9, J15-B4, J15-B9** Probe: J15-A4 (connector, top, 112.6, 58.5 mm); J15-A9 (connector, top, 112.6, 53.5 mm); J15-B4 (connector, top, 112.6, 53.5 mm); J15-B9 (connector, top, 112.6, 58.5 mm). No-go: outside 4.75 to 5.25 V: the supply, the lead or a load pulling the rail down.
21. **Idle current from the supply into VBUS (no series part on VBUS: read the bench supply's current, or put the meter in the VBUS lead)** No-go: at the limit or warm parts: a short or a reversed part; power off.
22. **U3 (LMR14030-Q1, switching regulator from +12V_LOG): +5V at TP3; supply limit 1 A** Probe: TP3-1 (testpoint, top, 55.0, 51.8 mm). No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
23. **Ripple on +5V at TP3 (scope, AC coupled, 20 MHz bandwidth, ground spring)** Probe: TP3-1 (testpoint, top, 55.0, 51.8 mm). No-go: large ripple or a subharmonic: output capacitor value/ESR, compensation, inductor saturating.
24. **Switching node BK_BOOT of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating** No-go: ringing above the rating or no switching: layout loop, snubber, enable/UVLO.
25. **Switching node BK_SW of U3 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating** No-go: ringing above the rating or no switching: layout loop, snubber, enable/UVLO.
26. **U5 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_A1 at the output pin; supply limit 1 A** No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
27. **U6 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_A2 at the output pin; supply limit 1 A** No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
28. **U7 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_WS at the output pin; supply limit 1 A** No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
29. **U8 (TPS7B6950-Q1, regulator from +12V_LOG): 5V_BL at TP8; supply limit 1 A** Probe: TP8-1 (testpoint, top, 44.2, 34.5 mm). No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
30. **Switching node BOOT0 (scope, 10x probe, short ground): clean edges, no ringing above the switch rating** No-go: ringing or shoot-through: gate drive, layout.
31. **Switching node SWCLK (scope, 10x probe, short ground): clean edges, no ringing above the switch rating** Probe: J17-4 (header, top, 77.8, 25.7 mm). No-go: ringing or shoot-through: gate drive, layout.
32. **Switching node SWDIO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating** Probe: J17-2 (header, top, 79.0, 25.7 mm). No-go: ringing or shoot-through: gate drive, layout.
33. **Switching node SWO (scope, 10x probe, short ground): clean edges, no ringing above the switch rating** No-go: ringing or shoot-through: gate drive, layout.
34. **+12V at F1, F2, F3, F4, TP2: measure only, do not feed (it comes from VIN through Q1)** Probe: F1-1 (tht, both, 22.5, 59.0 mm); F1-1 (tht, both, 19.1, 59.0 mm); F2-1 (tht, both, 31.0, 59.0 mm); F2-1 (tht, both, 27.6, 59.0 mm); F3-1 (tht, both, 39.5, 59.0 mm); F3-1 (tht, both, 36.1, 59.0 mm); F4-1 (tht, both, 48.0, 59.0 mm); F4-1 (tht, both, 44.6, 59.0 mm); TP2-1 (testpoint, top, 49.5, 53.0 mm). No-go: outside the limits: what makes this rail, or a load on it.
35. **+12V_AUX at J7-4: measure only, do not feed (it comes from VIN through F8, F4, Q1)** Probe: J7-4 (connector, both, 111.5, 39.0 mm). No-go: outside the limits: what makes this rail, or a load on it.
36. **+12V_FAN at F2: measure only, do not feed (it comes from VIN through F2, Q1)** Probe: F2-2 (tht, both, 31.0, 68.9 mm); F2-2 (tht, both, 27.6, 68.9 mm). No-go: outside the limits: what makes this rail, or a load on it.
37. **+12V_LOG at F4: measure only, do not feed (it comes from VIN through F4, Q1)** Probe: F4-2 (tht, both, 48.0, 68.9 mm); F4-2 (tht, both, 44.6, 68.9 mm). No-go: outside the limits: what makes this rail, or a load on it.
38. **+12V_OUT at F3: measure only, do not feed (it comes from VIN through F3, Q1)** Probe: F3-2 (tht, both, 39.5, 68.9 mm); F3-2 (tht, both, 36.1, 68.9 mm). No-go: outside the limits: what makes this rail, or a load on it.
39. **+12V_PUMP at F1: measure only, do not feed (it comes from VIN through F1, Q1)** Probe: F1-2 (tht, both, 22.5, 68.9 mm); F1-2 (tht, both, 19.1, 68.9 mm). No-go: outside the limits: what makes this rail, or a load on it.
40. **+3V3 at J16-4, J17-1, TP4: measure only, do not feed (U4 makes it)** Probe: J16-4 (connector, top, 103.5, 71.5 mm); J17-1 (header, top, 79.0, 21.8 mm); TP4-1 (testpoint, top, 79.0, 17.8 mm). No-go: outside the limits: what makes this rail, or a load on it.
41. **D5 (LED on +3V3) lit** No-go: dark: polarity, series resistor, or the rail it hangs from.
42. **D36 (LED driven by LED_HB (U1 pin PB9)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
43. **D37 (LED driven by LED_R2D (U1 pin PC12)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
44. **D38 (LED driven by LED_CAN1 (U1 pin PE0)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
45. **D39 (LED driven by LED_CAN2 (U1 pin PE1)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
46. **D40 (LED driven by LED_FAULT (U1 pin PE2)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
47. **Connect the programmer to U1 STM32G473VET6 (CAN1_RX, CAN1_TX, CAN2_RX, CAN2_TX, DISP_RX, DISP_TX, NRST, SWCLK, SWDIO) and read the device ID; flash a blink** No-go: no ID: debug lines, NRST, the MCU's rail; see the DFT report.
48. **Toggle the output pins from firmware and watch them, with motors, relays' loads and heaters disconnected: LED_FAULT (PE2), PUMP_EN (PE7), FAN_EN (PE8), SD_CS (PE11), BUZZ_EN (PE15), SP1_EN (PB10)** No-go: a pin stuck: pin map vs schematic, solder joint.
49. **Supply current with every load running (no series part on VIN: read the bench supply's current, or put the meter in the VIN lead)** No-go: above the limit: something hot; thermal camera on the regulators and the MCU.
50. **PWR-1: Runs from the car's 12 V battery, 9 to 16 V on +12V, survives a reversed battery and 40 V transients (TVS clamps below 35 V)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give PWR-1 min / max / unit in requirements.toml.
51. **PWR-2: +5V output 4.75 to 5.4 V at 2.5 A for logic and display** No-go: outside the limits: record the value and open a finding.
52. **PWR-3: +3V3 output 3.3 V within 2 % at 300 mA** No-go: outside the limits: record the value and open a finding.
53. **PWR-4: Pump and fan 10 A each, brake light 1.5 A, buzzer 1 A, two spares 2 A each; every branch behind its own blade fuse (EV.7.6)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give PWR-4 min / max / unit in requirements.toml.
54. **SAFE-1: T.4.2: two accelerator sensors with their own connector, supply and converter; more than 10 % apart, open or shorted for more than 100 ms: motor power off** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-1 min / max / unit in requirements.toml.
55. **SAFE-2: T.4.3: brake sensor fault for more than 100 ms: motor power off; J5 can be unplugged without touching board S** No-go: outside the limits: record the value and open a finding.
56. **SAFE-3: EV.4.7: brake on and accelerator above 25 %: motor power off at once until the accelerator is below 5 %** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-3 min / max / unit in requirements.toml.
57. **SAFE-4: EV.10.6: ready to drive only with high voltage on, brake held and start button pressed; again after every shutdown** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-4 min / max / unit in requirements.toml.
58. **SAFE-5: EV.10.7: sound once for 1 to 3 s** No-go: outside the limits: record the value and open a finding.
59. **SAFE-7: Brake light comes on from the brake pressure (5 to 13 bar) with the controller chip dead** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-7 min / max / unit in requirements.toml.
60. **SAFE-8: Lost messages, a hung program or a stopped clock: no torque request, key relay open, every switch off within 25 ms (watchdog), 100 ms (motor controller silent) or 250 ms (battery silent)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SAFE-8 min / max / unit in requirements.toml.
61. **IO-1: CAN 1 at 250 kbit/s to the battery management and charger, CAN 2 to the motor controller through board T; 120 ohm on each, can be cut** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-1 min / max / unit in requirements.toml.
62. **IO-2: Four wheel speeds, two water temperatures, ten status lines, start button with lamp** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-2 min / max / unit in requirements.toml.
63. **IO-3: microSD log, USB-C service port, serial display with 5 V, LED bar, SWD** No-go: no single limit could be read from the text: judge it and set pass by hand, or give IO-3 min / max / unit in requirements.toml.
