# Interfaces of board V to boards S and T (rev A)

For whoever wires the harness or designs the other two boards. All signals here are on the 12 V side, referenced to chassis ground.
Molex Micro-Fit 3.0, right angle. In a two-row connector pins 1..n are one row, n+1..2n the other (Molex numbering).

## J6 SHUTDOWN BOARD (Micro-Fit 2x6, Molex 43045-1200), from board S

| Pin | Name | What board V expects |
|---|---|---|
| 1 | BSPD_OK | high = ok |
| 2 | IMD_OK | high = ok |
| 3 | BMS_OK | high = ok |
| 4 | SDC1 | shutdown circuit after the BSPD and IMD contacts |
| 5 | SDC2 | after the inertia switch and the three buttons |
| 6 | SDC3 | after the BMS contact and the over-travel switch |
| 7 | SDC4 | after the TSMS |
| 8 | SDC5 | after the interlocks (what feeds the relay coils) |
| 9 | RESET_SW | high while the reset button at the car is pressed |
| 10, 11 | GND | |
| 12 | not connected | |

Levels: 0 V or open wire = not ok; anything from 3.3 V logic to 14.4 V = ok. Input = 33 k in series, 100 k to ground, so board S sees at least 33 k.
Lines are only shown and logged, except SDC5 and the three "ok" lines: any of them low ends ready-to-drive.
Matches connector J10 "TO VCU" of board S (28 Dec 2026), pin for pin; J5 here matches its J11 "BRAKE COPY".

## J5 BRAKE PRESSURE (Micro-Fit 1x4, Molex 43650-0400), from board S

| Pin | Name | |
|---|---|---|
| 1 | BP1 | front circuit, buffered copy, 0.5 to 4.5 V |
| 2 | BP2 | rear circuit, buffered copy, 0.5 to 4.5 V |
| 3 | BP_REF | the 5 V that feeds the sensors, buffered or through at most 1 k |
| 4 | GND | |

Load: 71 k on BP_REF, 250 k on BP1 and BP2 (the comparators take a few nA). The copy must follow the sensor down to 0 V and up to 5 V so that an open or shorted sensor shows.
Unplugging J5 is the check asked by T.4.3.2: it disturbs nothing on board S.

## J10 TRACTIVE BOARD (Micro-Fit 2x5, Molex 43045-1000), to J3 of board T

| Pin | Name | To board T, J3 | |
|---|---|---|---|
| 1, 2 | CAN2_H, CAN2_L | 3 CANH, 4 CANL | twisted pair. 120 ohm at both ends (JP2 here, JP3 there) |
| 3 | GND | 2 GND | |
| 4 | KEY_5V | 5 KEY_EN | 5 V through 100 ohm = close the relay that feeds the motor controller's key input. 0 V in reset |
| 5 | PACK_SENSE | 9 PACK_OUT | battery side voltage, 0 to 4.5 V = 0 to 136 V. Log only |
| 6 | THR_OUT | 6 THR_IN | 0 to 5 V through 100 ohm, only used without CAN torque control. 0 V in reset |
| 7 | GND | 12 GND | |
| 8 | HV_SENSE | 8 VEH_OUT | vehicle side voltage, same scale |
| 9 | ST_PLUS | 11 ST_PLUS | high = plus relay closed, precharge finished |
| 10 | ST_RUN | 10 ST_RUN | high = shutdown circuit has reached board T |

Board T's pin 1 (12 V behind the master switch) comes straight from the fuse box, and pin 7 (LAMP_CHK) from board S: neither passes through board V.
Inputs: 250 k on the two voltages, 133 k on the two status lines. Written against the board T schematic of 28 Dec 2026: check again when it is frozen.
