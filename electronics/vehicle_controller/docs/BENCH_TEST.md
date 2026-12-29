# Bench test, board V

Needs: 12 V supply with current limit, multimeter, oscilloscope, two 1 k potentiometers, USB cable, CAN adapter, a 12 V lamp. No high voltage anywhere in this test.

## 1. Before power
1. Look at Q1, U9 to U12, D1 and the two electrolytic capacitors: right way round. Fuses out.
2. +12V to 0V with the multimeter: more than 1 k after the capacitors charged. +5V, +3V3, each sensor 5 V to GND: no short.

## 2. Supplies
Marks on the board: TP1 = GND, TP2 = 12V, TP3 = 5V, TP4 = 3V3, TP5 = A1, TP6 = A2, TP7 = WS, TP8 = BL. The switch marked RST is RESET (lower), BOOT is the upper one.
1. 12 V, limit 0.3 A, on J1 (+) and J2, no fuses: under 5 mA, TP2 = 12 V. Swap the two wires, limit 0.1 A: no current. That is the reverse protection.
2. Fit F4 only: TP3 4.83 to 5.31 V, TP4 3.23 to 3.37 V, TP5, TP6, TP7, TP8 4.9 to 5.1 V. Total under 0.15 A.
3. Short J3 pin 1 to GND for 10 s: TP5 falls, TP6 does not move, the 3V3 lamp stays on. The same with J4 the other way round.

## 3. Load the firmware
Hold BOOT, press and release RESET, release BOOT. `make -C fw flash` over USB. RUN blinks at 1 Hz. Open the serial port: `?` lists the commands, `i` shows the longest control tick: it must be under 500 us.

## 4. Pedal and brake inputs
Potentiometers on J3 and J4 between pins 1 and 3, slider on pin 2. For J5: 5 V on pin 3 (from TP3), 0.50 V on pins 1 and 2.
Press `c` for the raw ratios: pin voltage divided by pin 1 voltage, within 1 %.
1. Slider 1 at 0.35 V, 2 at 4.65 V: pedal 0. 1.25 V and 3.75 V: 50 %. 2.15 V and 2.85 V: 100 %.
2. Unplug J3, then J4, then J5: `f` shows APPS1, APPS2, BRAKE SENSOR.

## 5. Rules, with the test build
Build with `make clean all DEFINES=-DVCU_CONFIRMED=1`, never leave this version in the car before needs_confirmation.h is signed off.
Feed CAN 1 and CAN 2 from the adapter (docs/can.md: 0x6B0 and 0x6B1 each 48 ms with 90 V, 300 A, flag 1; 0x181 each 10 ms with statusword 0x27). Put 5 V on J6 pins 1, 2, 3, 8 and on J10 pin 9, and 2.9 V on J10 pin 8 (= 88 V).

| Do | Expect | Rule |
|---|---|---|
| Start button alone; brake alone | stays "HV ON" | EV.10.6 |
| Both pressures above 0.70 V (10 bar), then the button | READY, buzzer output 1 to 3 s (scope), KEY_5V = 5 V | EV.10.6, .7 |
| Pedal 50 % | 0x201 carries torque above 0 and controlword 0F | |
| Move slider 2 by 12 % quickly | torque 0 and controlword 06 between 100 and 110 ms after the step (scope on the slider, trigger the CAN adapter) | T.4.2.5 |
| Pedal 30 %, pressure 0.70 V | torque 0 at once; pressure back to 0.5 V: still 0; pedal under 5 % and again 30 %: torque | EV.4.7 |
| Unplug J3, J4, J5 in turn | torque 0 | T.4.2.7, T.4.3.2 |
| Take 5 V off J6 pin 8 | torque 0 at once, HV OFF, KEY_5V = 0; back on: button needed again | EV.10.6 |
| Stop 0x181; stop 0x6B1 | torque 0 after 100 ms; after 250 ms | |
| Hold RESET | every output 0 V, KEY_5V 0 V | |

## 6. Brake light without software
Hold RESET down (controller dead). F3 in, lamp on J13 pin 7. Raise the voltage on J5 pin 1 slowly from 0.50 V: the lamp comes on between 0.62 and 0.67 V, goes off about 0.03 V lower. The same with pin 2.

## 7. Outputs
F1, F2, F3 in. Lamp or 10 A load on J11, J12: on when high voltage is present (step 5). Pump and fan at 10 A only with the board on its aluminium floor and pad (else 7 A and 8 A): after 10 minutes U9, U10 and the fuses stay under 105 C. Short J13 pin 8 to GND while the buzzer sounds: the switch cuts off, nothing burns, the fuse holds.

## 8. Before the car
Sensors on the pedal: read the four end points with `c`, write them in car_config.h, make test, load. Then coat the board (not the connectors, USB, card, switches, studs). Rule checks on the car with the wheels off the ground.
