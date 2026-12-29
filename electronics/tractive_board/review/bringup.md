# Bring-up plan: FSAE EV: tractive board rev A

Generated 2026-12-28 by npi.test.bringup from tractive_board.kicad_sch, testpoints.csv, dft.json, requirements.toml, parts.toml. Fill the measured values into bringup.json (or the dashboard's form) and run `python3 -m npi.test.bringup --results test/bringup.json --requirements requirements.toml` to carry them into the requirements.

## Power tree

- Supply inputs: none could be named with certainty: do not feed any rail before finding the input in the schematic
- Never connect a supply to any other rail: the ones below are made on the board or not certain to be inputs. `source = true` or `source = false` on a [[net]] in parts.toml corrects this list.
- U1 (TPS7B6950, linear): VSDC -> +5VS, 5 V expected
- U2 (LMR16006X, switching): +12V -> +5V, 5 V expected
- Loads: D6 (LED on +5V), D10 (LED driven by RUN (Q3 pin G, Q4 pin G)), D11 (LED driven by PLUS (Q5 pin G, U12 pin Q)), D12 (LED driven by nRUN (U12 pin Q)), D102 (LED driven by V_LEDP (J6 pin PIN_5)), D103 (LED driven by V_L2), D104 (LED driven by V_L3)
- Board class: power; bench supply limits: sources 0.5 A, regulator stages 1 A, loads 3 A (a `current` on a [[net]] in parts.toml or an estimate in the DFMEA overrides)
- Current meter: the bench supply's current readout

## Probe points

| Net | Point | Kind | Side | x, y (mm) |
|---|---|---|---|---|
| +12V | TP3-1 | testpoint | top | 95.00, 74.00 |
| +5V | TP4-1 | testpoint | top | 90.00, 72.00 |
| CANH | J3-3 | connector | both | 64.00, 92.80 |
| CANL | J3-4 | connector | both | 67.00, 92.80 |
| GND | J1-3 | connector | both | 15.00, 95.80 |
| GND | J1-4 | connector | both | 18.00, 95.80 |
| GND | J2-2 | connector | both | 31.00, 92.80 |
| GND | J2-4 | connector | both | 28.00, 95.80 |
| GND | J3-12 | connector | both | 73.00, 95.80 |
| GND | J3-2 | connector | both | 61.00, 92.80 |
| GND | J4-2 | connector | both | 87.50, 95.80 |
| GND | J9-2 | connector | both | 97.00, 95.80 |
| GND | TP5-1 | testpoint | top | 75.60, 73.00 |
| VEH_OUT | J3-8 | connector | both | 61.00, 95.80 |
| VEH_V | TP11-1 | testpoint | top | 59.00, 74.00 |
| VSDC | K1-A1 | tht | both | 53.75, 64.50 |
| VSDC | K2-A1 | tht | both | 83.50, 64.50 |
| VSDC | K3-A1 | tht | both | 68.40, 64.50 |
| VSDC | TP1-1 | testpoint | top | 26.00, 75.00 |
| V_5 | TP12-1 | testpoint | top | 71.30, 28.60 |
| V_BUSN | F4-1 | tht | both | 74.80, 28.86 |
| V_BUSN | F4-1 | tht | both | 74.80, 33.96 |
| V_BUSN | J6-2 | connector | both | 91.20, 4.20 |
| V_BUSP | F3-1 | tht | both | 113.20, 22.70 |
| V_BUSP | F3-1 | tht | both | 113.20, 17.60 |
| V_BUSP | J6-1 | connector | both | 87.00, 4.20 |
| V_CANH | J8-5 | connector | both | 64.60, 9.70 |
| V_CANL | J8-6 | connector | both | 68.80, 9.70 |
| V_DISM | K2-11 | tht | both | 83.50, 44.50 |
| V_DISM | K2-21 | tht | both | 76.00, 44.50 |
| V_DISN | J6-4 | connector | both | 87.00, 9.70 |
| V_DISN | K2-22 | tht | both | 76.00, 49.50 |
| V_DISR | J6-3 | connector | both | 95.40, 4.20 |
| V_DISR | K2-12 | tht | both | 83.50, 49.50 |
| V_HV | F3-2 | tht | both | 74.80, 22.70 |
| V_HV | F3-2 | tht | both | 74.80, 17.60 |
| V_HV | J7-2 | connector | both | 56.40, 9.70 |
| V_HV | K3-14 | tht | both | 68.40, 39.50 |
| V_HV | TP8-1 | testpoint | top | 89.00, 49.00 |
| V_KEY | J8-1 | connector | both | 64.60, 4.20 |
| V_KEY | J8-2 | connector | both | 68.80, 4.20 |
| V_KEY | K3-24 | tht | both | 60.90, 39.50 |
| V_KEYM | K3-13 | tht | both | 68.40, 44.50 |
| V_KEYM | K3-23 | tht | both | 60.90, 44.50 |
| V_LEDN | J6-6 | connector | both | 95.40, 9.70 |
| V_LEDP | J6-5 | connector | both | 91.20, 9.70 |
| V_M | F4-2 | tht | both | 113.20, 28.86 |
| V_M | F4-2 | tht | both | 113.20, 33.96 |
| V_M | TP9-1 | testpoint | top | 107.00, 50.50 |
| V_PRE | J7-1 | connector | both | 56.40, 4.20 |
| V_PRE | K1-14 | tht | both | 53.75, 39.50 |
| V_SGND | J8-3 | connector | both | 73.00, 4.20 |
| V_SGND | J8-4 | connector | both | 77.20, 4.20 |
| V_SGND | J8-8 | connector | both | 77.20, 9.70 |
| V_SGND | TP13-1 | testpoint | top | 71.30, 31.60 |
| V_THR | J8-7 | connector | both | 73.00, 9.70 |

## Scope points

- +5V: Ripple on +5V at TP4 (scope, AC coupled, 20 MHz bandwidth, ground spring) at TP4
- BUCK_SW: Switching node BUCK_SW of U2 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating

## Steps

| # | Stage | What | Expected | Limits | Probe | Verifies |
|---|---|---|---|---|---|---|
| 1 | before power | Resistance +5VS to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 2 | before power | Resistance +5V to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP4 |  |
| 3 | before power | Resistance +12V to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP3 |  |
| 4 | before power | Resistance VEH_B to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 5 | before power | Resistance VEH_OUT to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J3-8 |  |
| 6 | before power | Resistance VEH_V to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP11 |  |
| 7 | before power | Resistance VH_AN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 8 | before power | Resistance VH_AP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 9 | before power | Resistance VH_CMP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 10 | before power | Resistance VH_HYS to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 11 | before power | Resistance VH_LDO to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 12 | before power | Resistance VH_ON to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 13 | before power | Resistance VH_OP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 14 | before power | Resistance VMIN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 15 | before power | Resistance VREF to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 16 | before power | Resistance VSDC to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | K1, K2, K3, TP1 |  |
| 17 | before power | Resistance V_5 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | TP12 |  |
| 18 | before power | Resistance V_AGND to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 19 | before power | Resistance V_AN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 20 | before power | Resistance V_AP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 21 | before power | Resistance V_BUSN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F4, J6-2 |  |
| 22 | before power | Resistance V_BUSP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F3, J6-1 |  |
| 23 | before power | Resistance V_CANH to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J8-5 |  |
| 24 | before power | Resistance V_CANL to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J8-6 |  |
| 25 | before power | Resistance V_CAN_T to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 26 | before power | Resistance V_D1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 27 | before power | Resistance V_D2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 28 | before power | Resistance V_D3 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 29 | before power | Resistance V_DCO to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 30 | before power | Resistance V_DH1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 31 | before power | Resistance V_DH2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 32 | before power | Resistance V_DISM to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | K2 |  |
| 33 | before power | Resistance V_DISN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J6-4, K2 |  |
| 34 | before power | Resistance V_DISR to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J6-3, K2 |  |
| 35 | before power | Resistance V_GI to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 36 | before power | Resistance V_HLDO to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 37 | before power | Resistance V_HV to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F3, J7-2, K3, TP8 |  |
| 38 | before power | Resistance V_INP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 39 | before power | Resistance V_KEY to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J8-1, J8-2, K3 |  |
| 40 | before power | Resistance V_KEYM to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | K3 |  |
| 41 | before power | Resistance V_L1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 42 | before power | Resistance V_L2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 43 | before power | Resistance V_L3 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 44 | before power | Resistance V_L4 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 45 | before power | Resistance V_LEDN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J6-6 |  |
| 46 | before power | Resistance V_LEDP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J6-5 |  |
| 47 | before power | Resistance V_M to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | F4, TP9 |  |
| 48 | before power | Resistance V_O1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 49 | before power | Resistance V_OA2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 50 | before power | Resistance V_OK2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 51 | before power | Resistance V_ON1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 52 | before power | Resistance V_ON2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 53 | before power | Resistance V_PRE to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J7-1, K1 |  |
| 54 | before power | Resistance V_REF1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 55 | before power | Resistance V_REF2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 56 | before power | Resistance V_SGND to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J8-3, J8-4, J8-8, TP13 |  |
| 57 | before power | Resistance V_SI to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 58 | before power | Resistance V_SNS to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 59 | before power | Resistance V_SPARE to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 60 | before power | Resistance V_THO to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 61 | before power | Resistance V_THR to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω | J8-7 |  |
| 62 | before power | Resistance V_TN to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 63 | before power | Resistance V_TP to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 64 | before power | Resistance V_Z1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 65 | before power | Resistance V_Z2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 66 | before power | Resistance V_ZF1 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 67 | before power | Resistance V_ZF2 to GND (board unpowered, meter on ohms) | > 100 Ω | >= 100 Ω |  |  |
| 68 | sources | No supply input could be named with certainty from the netlist: find in the schematic where power enters, then set `source = true` on that [[net]] in parts.toml. Do not feed any rail listed below |  |  |  |  |
| 69 | regulators | U1 (TPS7B6950, regulator from VSDC): +5VS at the output pin; supply limit 1 A | 5 V | 4.75 to 5.25 V |  |  |
| 70 | regulators | U2 (LMR16006X, switching regulator from +12V): +5V at TP4; supply limit 1 A | 5 V | 4.75 to 5.25 V | TP4 |  |
| 71 | regulators | Ripple on +5V at TP4 (scope, AC coupled, 20 MHz bandwidth, ground spring) | < 100 mVpp | <= 100 mVpp | TP4 |  |
| 72 | regulators | Switching node BUCK_SW of U2 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating | square wave |  |  |  |
| 73 | other rails | +12V at TP3: measure only, do not feed (it is on no connector) | 14 V | 13.3 to 14.7 V | TP3 |  |
| 74 | other rails | VEH_OUT at J3-8: measure only, do not feed (nothing says whether J3 brings it in or takes it out) |  |  | J3-8 |  |
| 75 | other rails | VMIN at any pin of the net: measure only, do not feed (it is on no connector) | 5 V | 4.75 to 5.25 V |  |  |
| 76 | other rails | VREF at any pin of the net: measure only, do not feed (it is on no connector) | 5 V | 4.75 to 5.25 V |  |  |
| 77 | other rails | VSDC at K1, K2, K3, TP1: measure only, do not feed (it is on no connector) | 14 V | 13.3 to 14.7 V | K1, K2, K3, TP1 |  |
| 78 | other rails | V_5 at TP12: measure only, do not feed (U154 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V | TP12 |  |
| 79 | other rails | V_AGND at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V |  |  |
| 80 | other rails | V_AN at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 81 | other rails | V_AP at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 82 | other rails | V_BUSN at F4, J6-2: measure only, do not feed (U6 makes it (through F4, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V | F4, J6-2 |  |
| 83 | other rails | V_BUSP at F3, J6-1: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | F3, J6-1 |  |
| 84 | other rails | V_CANH at J8-5: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V | J8-5 |  |
| 85 | other rails | V_CANL at J8-6: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V | J8-6 |  |
| 86 | other rails | V_CAN_T at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V |  |  |
| 87 | other rails | V_D1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -169 V | -177.45 to -160.55 V |  |  |
| 88 | other rails | V_D2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -202 V | -212.1 to -191.9 V |  |  |
| 89 | other rails | V_D3 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -236 V | -247.8 to -224.2 V |  |  |
| 90 | other rails | V_DCO at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V |  |  |
| 91 | other rails | V_DH1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -200 V | -210 to -190 V |  |  |
| 92 | other rails | V_DH2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -200 V | -210 to -190 V |  |  |
| 93 | other rails | V_DISM at K2: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V | K2 |  |
| 94 | other rails | V_DISN at J6-4, K2: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V | J6-4, K2 |  |
| 95 | other rails | V_DISR at J6-3, K2: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | J6-3, K2 |  |
| 96 | other rails | V_GI at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V |  |  |
| 97 | other rails | V_HLDO at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 98 | other rails | V_HV at F3, J7-2, K3, TP8: measure only, do not feed (nothing says whether J7 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | F3, J7-2, K3, TP8 |  |
| 99 | other rails | V_INP at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -269 V | -282.45 to -255.55 V |  |  |
| 100 | other rails | V_KEY at J8-1, J8-2, K3: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | J8-1, J8-2, K3 |  |
| 101 | other rails | V_KEYM at K3: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | K3 |  |
| 102 | other rails | V_L1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -151 V | -158.55 to -143.45 V |  |  |
| 103 | other rails | V_L2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -149 V | -156.45 to -141.55 V |  |  |
| 104 | other rails | V_L3 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -147 V | -154.35 to -139.65 V |  |  |
| 105 | other rails | V_L4 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -141 V | -148.05 to -133.95 V |  |  |
| 106 | other rails | V_LEDN at J6-6: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -153 V | -160.65 to -145.35 V | J6-6 |  |
| 107 | other rails | V_LEDP at J6-5: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -153 V | -160.65 to -145.35 V | J6-5 |  |
| 108 | other rails | V_M at F4, TP9: measure only, do not feed (U6 makes it (through FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V | F4, TP9 |  |
| 109 | other rails | V_O1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -179 V | -187.95 to -170.05 V |  |  |
| 110 | other rails | V_OA2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V |  |  |
| 111 | other rails | V_OK2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V |  |  |
| 112 | other rails | V_ON1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -258 V | -270.9 to -245.1 V |  |  |
| 113 | other rails | V_ON2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -258 V | -270.9 to -245.1 V |  |  |
| 114 | other rails | V_PRE at J7-1, K1: measure only, do not feed (nothing says whether J7 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -135 V | -141.75 to -128.25 V | J7-1, K1 |  |
| 115 | other rails | V_REF1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 116 | other rails | V_REF2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 117 | other rails | V_SGND at J8-3, J8-4, J8-8, TP13: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V | J8-3, J8-4, J8-8, TP13 |  |
| 118 | other rails | V_SI at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -269 V | -282.45 to -255.55 V |  |  |
| 119 | other rails | V_SNS at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -269 V | -282.45 to -255.55 V |  |  |
| 120 | other rails | V_SPARE at any pin of the net: measure only, do not feed (U156 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -270 V | -283.5 to -256.5 V |  |  |
| 121 | other rails | V_THO at any pin of the net: measure only, do not feed (U156 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V |  |  |
| 122 | other rails | V_THR at J8-7: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -265 V | -278.25 to -251.75 V | J8-7 |  |
| 123 | other rails | V_TN at any pin of the net: measure only, do not feed (U155 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 124 | other rails | V_TP at any pin of the net: measure only, do not feed (U155 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -267 V | -280.35 to -253.65 V |  |  |
| 125 | other rails | V_Z1 at any pin of the net: measure only, do not feed (U6 makes it (through D100, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -258 V | -270.9 to -245.1 V |  |  |
| 126 | other rails | V_Z2 at any pin of the net: measure only, do not feed (U6 makes it (through D120, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -258 V | -270.9 to -245.1 V |  |  |
| 127 | other rails | V_ZF1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -197 V | -206.85 to -187.15 V |  |  |
| 128 | other rails | V_ZF2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching | -197 V | -206.85 to -187.15 V |  |  |
| 129 | loads | D6 (LED on +5V) lit | lit |  |  |  |
| 130 | loads | D10 (LED driven by RUN (Q3 pin G, Q4 pin G)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 131 | loads | D11 (LED driven by PLUS (Q5 pin G, U12 pin Q)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 132 | loads | D12 (LED driven by nRUN (U12 pin Q)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 133 | loads | D102 (LED driven by V_LEDP (J6 pin PIN_5)): switch it on from what drives it, then off | follows its driver |  |  |  |
| 134 | loads | D103 (LED driven by V_L2): switch it on from what drives it, then off | follows its driver |  |  |  |
| 135 | loads | D104 (LED driven by V_L3): switch it on from what drives it, then off | follows its driver |  |  |  |
| 136 | loads | Supply current with every load running (the bench supply's current readout) | < 3000 mA | <= 3000 mA |  |  |
| 137 | requirements | ISO-1: Pack side, vehicle side and 12 V side are three separate copper groups; at least 5.0 mm between each pair, all layers laid on top of each other (EV.7.5.7, EV.5.4.3) | checked by hand |  |  | ISO-1 |
| 138 | requirements | PRE-1: The plus relay closes only when the vehicle side has at least 90 % of the pack voltage, measured, with every tolerance (EV.5.6.1, EV.5.6.2); nominal 94 % | checked by hand |  |  | PRE-1 |
| 139 | requirements | PRE-2: If the voltage is not reached in 5.5 s (4.6 to 6.4 s) everything opens and stays open until the shutdown circuit has been cycled | checked by hand |  |  | PRE-2 |
| 140 | requirements | DIS-1: Discharge through a normally closed relay without a fuse, active whenever the shutdown circuit is open: at most 60 V after 5 s with 5 and 20 mF (EV.5.6.3, EV.8.2.2) |  | <= 60 V |  | DIS-1 |
| 141 | requirements | OFF-1: Both isolation relays open within 50 ms after the shutdown circuit opens (250 ms allowed, EV.5.4.5) |  | <= 50 ms |  | OFF-1 |
| 142 | requirements | IND-1: High Voltage Present light on at 60 V or more, off below 50 V, powered by the vehicle side alone, no software (EV.5.7) |  | <= 50 V |  | IND-1 |
| 143 | requirements | RTM-1: Ready to Move light 1 Hz +-25 %, 50 % duty at 60 V or more, off below 50 V, steady during the lamp check; hardware only, two lamps of up to 0.5 A on separate switches (EV.6.2, EV.6.3) | checked by hand |  |  | RTM-1 |
| 144 | requirements | SEV-1: CAN to the Sevcon isolated, 250 kbit/s, terminator selectable; the bus cannot lock up | checked by hand |  |  | SEV-1 |
| 145 | requirements | SEV-2: Key contact and 0-5 V throttle at battery minus; the key opens with the plus relay, a lost throttle signal or supply gives 0 V | checked by hand |  |  | SEV-2 |

## Go / no-go

1. **Resistance +5VS to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
2. **Resistance +5V to GND (board unpowered, meter on ohms)** Probe: TP4-1 (testpoint, top, 90.0, 72.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
3. **Resistance +12V to GND (board unpowered, meter on ohms)** Probe: TP3-1 (testpoint, top, 95.0, 74.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
4. **Resistance VEH_B to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
5. **Resistance VEH_OUT to GND (board unpowered, meter on ohms)** Probe: J3-8 (connector, both, 61.0, 95.8 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
6. **Resistance VEH_V to GND (board unpowered, meter on ohms)** Probe: TP11-1 (testpoint, top, 59.0, 74.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
7. **Resistance VH_AN to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
8. **Resistance VH_AP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
9. **Resistance VH_CMP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
10. **Resistance VH_HYS to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
11. **Resistance VH_LDO to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
12. **Resistance VH_ON to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
13. **Resistance VH_OP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
14. **Resistance VMIN to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
15. **Resistance VREF to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
16. **Resistance VSDC to GND (board unpowered, meter on ohms)** Probe: K1-A1 (tht, both, 53.8, 64.5 mm); K2-A1 (tht, both, 83.5, 64.5 mm); K3-A1 (tht, both, 68.4, 64.5 mm); TP1-1 (testpoint, top, 26.0, 75.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
17. **Resistance V_5 to GND (board unpowered, meter on ohms)** Probe: TP12-1 (testpoint, top, 71.3, 28.6 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
18. **Resistance V_AGND to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
19. **Resistance V_AN to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
20. **Resistance V_AP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
21. **Resistance V_BUSN to GND (board unpowered, meter on ohms)** Probe: F4-1 (tht, both, 74.8, 28.9 mm); F4-1 (tht, both, 74.8, 34.0 mm); J6-2 (connector, both, 91.2, 4.2 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
22. **Resistance V_BUSP to GND (board unpowered, meter on ohms)** Probe: F3-1 (tht, both, 113.2, 22.7 mm); F3-1 (tht, both, 113.2, 17.6 mm); J6-1 (connector, both, 87.0, 4.2 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
23. **Resistance V_CANH to GND (board unpowered, meter on ohms)** Probe: J8-5 (connector, both, 64.6, 9.7 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
24. **Resistance V_CANL to GND (board unpowered, meter on ohms)** Probe: J8-6 (connector, both, 68.8, 9.7 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
25. **Resistance V_CAN_T to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
26. **Resistance V_D1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
27. **Resistance V_D2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
28. **Resistance V_D3 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
29. **Resistance V_DCO to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
30. **Resistance V_DH1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
31. **Resistance V_DH2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
32. **Resistance V_DISM to GND (board unpowered, meter on ohms)** Probe: K2-11 (tht, both, 83.5, 44.5 mm); K2-21 (tht, both, 76.0, 44.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
33. **Resistance V_DISN to GND (board unpowered, meter on ohms)** Probe: J6-4 (connector, both, 87.0, 9.7 mm); K2-22 (tht, both, 76.0, 49.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
34. **Resistance V_DISR to GND (board unpowered, meter on ohms)** Probe: J6-3 (connector, both, 95.4, 4.2 mm); K2-12 (tht, both, 83.5, 49.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
35. **Resistance V_GI to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
36. **Resistance V_HLDO to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
37. **Resistance V_HV to GND (board unpowered, meter on ohms)** Probe: F3-2 (tht, both, 74.8, 22.7 mm); F3-2 (tht, both, 74.8, 17.6 mm); J7-2 (connector, both, 56.4, 9.7 mm); K3-14 (tht, both, 68.4, 39.5 mm); TP8-1 (testpoint, top, 89.0, 49.0 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
38. **Resistance V_INP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
39. **Resistance V_KEY to GND (board unpowered, meter on ohms)** Probe: J8-1 (connector, both, 64.6, 4.2 mm); J8-2 (connector, both, 68.8, 4.2 mm); K3-24 (tht, both, 60.9, 39.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
40. **Resistance V_KEYM to GND (board unpowered, meter on ohms)** Probe: K3-13 (tht, both, 68.4, 44.5 mm); K3-23 (tht, both, 60.9, 44.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
41. **Resistance V_L1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
42. **Resistance V_L2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
43. **Resistance V_L3 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
44. **Resistance V_L4 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
45. **Resistance V_LEDN to GND (board unpowered, meter on ohms)** Probe: J6-6 (connector, both, 95.4, 9.7 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
46. **Resistance V_LEDP to GND (board unpowered, meter on ohms)** Probe: J6-5 (connector, both, 91.2, 9.7 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
47. **Resistance V_M to GND (board unpowered, meter on ohms)** Probe: F4-2 (tht, both, 113.2, 28.9 mm); F4-2 (tht, both, 113.2, 34.0 mm); TP9-1 (testpoint, top, 107.0, 50.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
48. **Resistance V_O1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
49. **Resistance V_OA2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
50. **Resistance V_OK2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
51. **Resistance V_ON1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
52. **Resistance V_ON2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
53. **Resistance V_PRE to GND (board unpowered, meter on ohms)** Probe: J7-1 (connector, both, 56.4, 4.2 mm); K1-14 (tht, both, 53.8, 39.5 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
54. **Resistance V_REF1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
55. **Resistance V_REF2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
56. **Resistance V_SGND to GND (board unpowered, meter on ohms)** Probe: J8-3 (connector, both, 73.0, 4.2 mm); J8-4 (connector, both, 77.2, 4.2 mm); J8-8 (connector, both, 77.2, 9.7 mm); TP13-1 (testpoint, top, 71.3, 31.6 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
57. **Resistance V_SI to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
58. **Resistance V_SNS to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
59. **Resistance V_SPARE to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
60. **Resistance V_THO to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
61. **Resistance V_THR to GND (board unpowered, meter on ohms)** Probe: J8-7 (connector, both, 73.0, 9.7 mm). No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
62. **Resistance V_TN to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
63. **Resistance V_TP to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
64. **Resistance V_Z1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
65. **Resistance V_Z2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
66. **Resistance V_ZF1 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
67. **Resistance V_ZF2 to GND (board unpowered, meter on ohms)** No-go: a short or a few ohms: stop, find the solder bridge or reversed part.
68. **No supply input could be named with certainty from the netlist: find in the schematic where power enters, then set `source = true` on that [[net]] in parts.toml. Do not feed any rail listed below** No-go: feeding a rail a regulator makes can destroy the board.
69. **U1 (TPS7B6950, regulator from VSDC): +5VS at the output pin; supply limit 1 A** No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
70. **U2 (LMR16006X, switching regulator from +12V): +5V at TP4; supply limit 1 A** Probe: TP4-1 (testpoint, top, 90.0, 72.0 mm). No-go: outside ±5 %: wrong feedback part, dropout (input too low), or a load; 0 V: enable pin, input missing.
71. **Ripple on +5V at TP4 (scope, AC coupled, 20 MHz bandwidth, ground spring)** Probe: TP4-1 (testpoint, top, 90.0, 72.0 mm). No-go: large ripple or a subharmonic: output capacitor value/ESR, compensation, inductor saturating.
72. **Switching node BUCK_SW of U2 (scope, 10x probe, short ground): a clean square wave at the switching frequency, overshoot below the switch rating** No-go: ringing above the rating or no switching: layout loop, snubber, enable/UVLO.
73. **+12V at TP3: measure only, do not feed (it is on no connector)** Probe: TP3-1 (testpoint, top, 95.0, 74.0 mm). No-go: outside the limits: what makes this rail, or a load on it.
74. **VEH_OUT at J3-8: measure only, do not feed (nothing says whether J3 brings it in or takes it out)** Probe: J3-8 (connector, both, 61.0, 95.8 mm). No-go: 0 V: what makes this rail is off; set `voltage` on a [[net]] entry in parts.toml for a limit.
75. **VMIN at any pin of the net: measure only, do not feed (it is on no connector)** No-go: outside the limits: what makes this rail, or a load on it.
76. **VREF at any pin of the net: measure only, do not feed (it is on no connector)** No-go: outside the limits: what makes this rail, or a load on it.
77. **VSDC at K1, K2, K3, TP1: measure only, do not feed (it is on no connector)** Probe: K1-A1 (tht, both, 53.8, 64.5 mm); K2-A1 (tht, both, 83.5, 64.5 mm); K3-A1 (tht, both, 68.4, 64.5 mm); TP1-1 (testpoint, top, 26.0, 75.0 mm). No-go: outside the limits: what makes this rail, or a load on it.
78. **V_5 at TP12: measure only, do not feed (U154 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: TP12-1 (testpoint, top, 71.3, 28.6 mm). No-go: outside the limits: what makes this rail, or a load on it.
79. **V_AGND at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
80. **V_AN at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
81. **V_AP at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
82. **V_BUSN at F4, J6-2: measure only, do not feed (U6 makes it (through F4, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: F4-1 (tht, both, 74.8, 28.9 mm); F4-1 (tht, both, 74.8, 34.0 mm); J6-2 (connector, both, 91.2, 4.2 mm). No-go: outside the limits: what makes this rail, or a load on it.
83. **V_BUSP at F3, J6-1: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: F3-1 (tht, both, 113.2, 22.7 mm); F3-1 (tht, both, 113.2, 17.6 mm); J6-1 (connector, both, 87.0, 4.2 mm). No-go: outside the limits: what makes this rail, or a load on it.
84. **V_CANH at J8-5: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J8-5 (connector, both, 64.6, 9.7 mm). No-go: outside the limits: what makes this rail, or a load on it.
85. **V_CANL at J8-6: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J8-6 (connector, both, 68.8, 9.7 mm). No-go: outside the limits: what makes this rail, or a load on it.
86. **V_CAN_T at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
87. **V_D1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
88. **V_D2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
89. **V_D3 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
90. **V_DCO at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
91. **V_DH1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
92. **V_DH2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
93. **V_DISM at K2: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: K2-11 (tht, both, 83.5, 44.5 mm); K2-21 (tht, both, 76.0, 44.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
94. **V_DISN at J6-4, K2: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J6-4 (connector, both, 87.0, 9.7 mm); K2-22 (tht, both, 76.0, 49.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
95. **V_DISR at J6-3, K2: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J6-3 (connector, both, 95.4, 4.2 mm); K2-12 (tht, both, 83.5, 49.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
96. **V_GI at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
97. **V_HLDO at any pin of the net: measure only, do not feed (U6 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
98. **V_HV at F3, J7-2, K3, TP8: measure only, do not feed (nothing says whether J7 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: F3-2 (tht, both, 74.8, 22.7 mm); F3-2 (tht, both, 74.8, 17.6 mm); J7-2 (connector, both, 56.4, 9.7 mm); K3-14 (tht, both, 68.4, 39.5 mm); TP8-1 (testpoint, top, 89.0, 49.0 mm). No-go: outside the limits: what makes this rail, or a load on it.
99. **V_INP at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
100. **V_KEY at J8-1, J8-2, K3: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J8-1 (connector, both, 64.6, 4.2 mm); J8-2 (connector, both, 68.8, 4.2 mm); K3-24 (tht, both, 60.9, 39.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
101. **V_KEYM at K3: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: K3-13 (tht, both, 68.4, 44.5 mm); K3-23 (tht, both, 60.9, 44.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
102. **V_L1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
103. **V_L2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
104. **V_L3 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
105. **V_L4 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
106. **V_LEDN at J6-6: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J6-6 (connector, both, 95.4, 9.7 mm). No-go: outside the limits: what makes this rail, or a load on it.
107. **V_LEDP at J6-5: measure only, do not feed (nothing says whether J6 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J6-5 (connector, both, 91.2, 9.7 mm). No-go: outside the limits: what makes this rail, or a load on it.
108. **V_M at F4, TP9: measure only, do not feed (U6 makes it (through FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: F4-2 (tht, both, 113.2, 28.9 mm); F4-2 (tht, both, 113.2, 34.0 mm); TP9-1 (testpoint, top, 107.0, 50.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
109. **V_O1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
110. **V_OA2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
111. **V_OK2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
112. **V_ON1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
113. **V_ON2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
114. **V_PRE at J7-1, K1: measure only, do not feed (nothing says whether J7 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J7-1 (connector, both, 56.4, 4.2 mm); K1-14 (tht, both, 53.8, 39.5 mm). No-go: outside the limits: what makes this rail, or a load on it.
115. **V_REF1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
116. **V_REF2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
117. **V_SGND at J8-3, J8-4, J8-8, TP13: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J8-3 (connector, both, 73.0, 4.2 mm); J8-4 (connector, both, 77.2, 4.2 mm); J8-8 (connector, both, 77.2, 9.7 mm); TP13-1 (testpoint, top, 71.3, 31.6 mm). No-go: outside the limits: what makes this rail, or a load on it.
118. **V_SI at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
119. **V_SNS at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
120. **V_SPARE at any pin of the net: measure only, do not feed (U156 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
121. **V_THO at any pin of the net: measure only, do not feed (U156 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
122. **V_THR at J8-7: measure only, do not feed (nothing says whether J8 brings it in or takes it out); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** Probe: J8-7 (connector, both, 73.0, 9.7 mm). No-go: outside the limits: what makes this rail, or a load on it.
123. **V_TN at any pin of the net: measure only, do not feed (U155 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
124. **V_TP at any pin of the net: measure only, do not feed (U155 makes it); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
125. **V_Z1 at any pin of the net: measure only, do not feed (U6 makes it (through D100, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
126. **V_Z2 at any pin of the net: measure only, do not feed (U6 makes it (through D120, FB62)); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
127. **V_ZF1 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
128. **V_ZF2 at any pin of the net: measure only, do not feed (it is on no connector); HAZARDOUS VOLTAGE: insulated probe rated for it, hands off the board, let the capacitors discharge before touching** No-go: outside the limits: what makes this rail, or a load on it.
129. **D6 (LED on +5V) lit** No-go: dark: polarity, series resistor, or the rail it hangs from.
130. **D10 (LED driven by RUN (Q3 pin G, Q4 pin G)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
131. **D11 (LED driven by PLUS (Q5 pin G, U12 pin Q)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
132. **D12 (LED driven by nRUN (U12 pin Q)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
133. **D102 (LED driven by V_LEDP (J6 pin PIN_5)): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
134. **D103 (LED driven by V_L2): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
135. **D104 (LED driven by V_L3): switch it on from what drives it, then off** No-go: dark: polarity, series resistor, or its driver not running yet.
136. **Supply current with every load running (the bench supply's current readout)** No-go: above the limit: something hot; thermal camera on the regulators and the MCU.
137. **ISO-1: Pack side, vehicle side and 12 V side are three separate copper groups; at least 5.0 mm between each pair, all layers laid on top of each other (EV.7.5.7, EV.5.4.3)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give ISO-1 min / max / unit in requirements.toml.
138. **PRE-1: The plus relay closes only when the vehicle side has at least 90 % of the pack voltage, measured, with every tolerance (EV.5.6.1, EV.5.6.2); nominal 94 %** No-go: no single limit could be read from the text: judge it and set pass by hand, or give PRE-1 min / max / unit in requirements.toml.
139. **PRE-2: If the voltage is not reached in 5.5 s (4.6 to 6.4 s) everything opens and stays open until the shutdown circuit has been cycled** No-go: no single limit could be read from the text: judge it and set pass by hand, or give PRE-2 min / max / unit in requirements.toml.
140. **DIS-1: Discharge through a normally closed relay without a fuse, active whenever the shutdown circuit is open: at most 60 V after 5 s with 5 and 20 mF (EV.5.6.3, EV.8.2.2)** No-go: outside the limits: record the value and open a finding.
141. **OFF-1: Both isolation relays open within 50 ms after the shutdown circuit opens (250 ms allowed, EV.5.4.5)** No-go: outside the limits: record the value and open a finding.
142. **IND-1: High Voltage Present light on at 60 V or more, off below 50 V, powered by the vehicle side alone, no software (EV.5.7)** No-go: outside the limits: record the value and open a finding.
143. **RTM-1: Ready to Move light 1 Hz +-25 %, 50 % duty at 60 V or more, off below 50 V, steady during the lamp check; hardware only, two lamps of up to 0.5 A on separate switches (EV.6.2, EV.6.3)** No-go: no single limit could be read from the text: judge it and set pass by hand, or give RTM-1 min / max / unit in requirements.toml.
144. **SEV-1: CAN to the Sevcon isolated, 250 kbit/s, terminator selectable; the bus cannot lock up** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SEV-1 min / max / unit in requirements.toml.
145. **SEV-2: Key contact and 0-5 V throttle at battery minus; the key opens with the plus relay, a lost throttle signal or supply gives 0 V** No-go: no single limit could be read from the text: judge it and set pass by hand, or give SEV-2 min / max / unit in requirements.toml.
