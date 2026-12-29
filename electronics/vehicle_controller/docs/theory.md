## How it works

**Power.** The 12 V comes in on two M4 studs. Q1 with U2 is an ideal diode: a reversed battery is blocked, the loss at 26 A is about 1.6 W. D1 clamps surges to 29 V, under the 35 V the high-side switches stand. The car has no alternator, so the classic load dump cannot happen; if one is ever fitted, D1 is too small for it. Each branch has its own blade fuse.

**Sensor supplies.** Each accelerator sensor has its own 40 V regulator, resettable fuse and connector. A cable shorted to ground or to 12 V takes out one sensor, not two. The controller reads each sensor's signal and its supply with the same divider and the same converter and works with the ratio, so the exact 5 V does not matter. Sensor 1 uses ADC 1, sensor 2 uses ADC 2.

**Open wires.** Sensor 1 rises and has 4.7 k to ground: open reads 0 V. Sensor 2 falls and has 4.7 k to its 5 V: open reads 98 % of 5 V. Both are "0 % travel" and outside the valid band. If the two signals touch each other, no voltage satisfies both bands: tested over the whole range.

**Brake light.** Two comparators with their own regulator compare the pressures with 12.5 % of the shutdown board's 5 V reference (about 7 bar) and pull the switch on through Q3. The controller can only add to it through Q2. If the reference wire breaks, the light stays on: visible, not hidden.

**Shutdown.** Board V is not in the shutdown circuit and cannot close it. It only reads it, through 33 k. Losing board V removes torque and the motor controller's key supply, not the protection.

**Failure of the controller.** All outputs have pull-downs; reset, a lost crystal or a hung program (20 ms watchdog, fed only when the control loop and the main loop both run) leaves every switch off, KEY_5V at 0 V and both CAN transceivers silent.

**Heat.** With every load at its rating the board makes about 11 W, most of it in Q1, the two big switches and the fuses themselves. In a closed plastic box that is too much (the thermal model gives over 150 C). The back carries no parts so that it can lie on an aluminium floor: then the hottest chip stays near 90 C at 40 C outside. Without the floor, 7 A and 8 A in a vented box.

## Firmware

`vcu_logic.c` has all the rules and no hardware; `can_proto.c` the messages; `hw.c` the chip; `main.c` calls the logic every millisecond from the tick interrupt. Log, display and console run in the main loop and may be late without harm.

| Rule | In the logic |
|---|---|
| T.4.2.4, .5 | more than 10 % apart, or a sensor out of its band, for more than 100 ms: bridge off. A sensor out of band also gives zero request from the first millisecond. Torque returns only after the pedal was released (stricter than the rule) |
| T.4.3.3 | a brake sensor or its reference out of band for more than 100 ms: bridge off |
| EV.4.7 | brake above 7 bar in either circuit and more than 25 % on either sensor: bridge off in the same millisecond, until both sensors read less than 5 % |
| EV.10.6 | shutdown circuit closed, precharge finished, at least 60 V, brake above 10 bar for 200 ms, pedal released, battery and motor controller answering, then a new press of the button |
| EV.10.7 | 2.0 s, once |
| EV.3.1.3 | the request comes from the lower sensor; speed, battery current, 80 kW and ramp can only lower it |
| EV.3.1.1, EV.3.3.3 | torque is never negative; the message cannot carry a negative number |
