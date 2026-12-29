# Calculations, board V

Made by calc/vcu_calc.py: change the numbers there. Worst case: every tolerance at its corner, all against us.


## Accelerator sensors

| | Value | Allowed | |
|---|---|---|---|
| sensor 2, open wire reads (of supply) | 0.9815  | at least 0.97 | 4.7 k pull-up against the 250 k divider; must be above the fault limit |
| sensor 1, open wire reads, with 1 Mohm of dirt to 5 V | 0.004592  | at most 0.03 | 4.7 k pull-down |
| sensor 1, largest reading error | 2.972 % of travel | at most 5 | half of the 10 % allowed between the two sensors; the end points are learned on the car, which removes most of it |
| sensor 1, room between a good signal and the lower fault limit | 96.5 mV | at least 20 |  |
| sensor 1, room between a good signal and the upper fault limit | 296.5 mV | at least 20 |  |
| sensor 2, largest reading error | 3.529 % of travel | at most 5 | half of the 10 % allowed between the two sensors; the end points are learned on the car, which removes most of it |
| sensor 2, room between a good signal and the lower fault limit | 286.5 mV | at least 20 |  |
| sensor 2, room between a good signal and the upper fault limit | 86.48 mV | at least 20 |  |
| both signals apart at full travel, sensor errors against us | 13 % of 5 V | at least 10 | T.4.2.3 |
| sensor output current into the pull resistor | 1.064 mA | at most 8 | Hall sensor output drivers of this kind give 8 mA; not in the Euro-XPD sheet: measure |
| fault to 'bridge off' message on the bus, longest | 105.7 ms | at most 110 | 100 ms rule time + 1 ms tick + 3 filter time constants + conversion + the message (T.4.2.5: more than 100 ms, then at once) |
| fault to trip, shortest | 100 ms | at least 100 |  |

## Brake pressure

| | Value | Allowed | |
|---|---|---|---|
| zero pressure reads at most | 5.749 bar | at most 6 | software: engaged above 7 bar, released below 5 bar |
| zero pressure stays below 'engaged' | 1.251 bar | at least 0.5 | a worn sensor must not cut the torque |
| open wire: distance to the lowest good signal | 91.81 mV | at least 50 |  |
| brake light comes on, lowest, circuit only | 6.189 bar | 5 to 12 | LM2903B, 1 % resistors |
| brake light comes on, nominal, circuit only | 7.364 bar | 5 to 12 | LM2903B, 1 % resistors |
| brake light comes on, highest, circuit only | 8.562 bar | 5 to 12 | LM2903B, 1 % resistors |
| brake light on, lowest, with the sensor's error | 1.253 bar | at least 1 | never on with the brake released |
| brake light on, highest, with the sensor's error | 13.5 bar | at most 18 | light braking is 10 to 20 bar at the front (chassis.md 6: locking needs 62 bar) |
| brake light goes off, lowest | 4.805 bar | at least 2 |  |
| hysteresis | 1.403 bar | 0.5 to 3 |  |

## 12 V input and switches

| | Value | Allowed | |
|---|---|---|---|
| all loads together | 27.8 A | at most 30 | 30 A fuse at the battery, 12 AWG |
| Q1 loss, everything on | 1.793 W | at most 2.5 | BSC014N06NS 1.45 mohm at 10 V, x 1.6 hot |
| Q1 drop: ideal diode fully on | 64.5 mV | at least 20 | LM74700 regulates below 20 mV |
| highest voltage on the switches: TVS clamp | 29.2 V | at most 35 | SMDJ18CA at 102.7 A; BTS7004 and BTS7040: 35 V load dump, 28 V continuous |
| Q1 voltage, negative pulse with 16 V behind it | 45.2 V | at most 60 |  |
| TVS lowest breakdown over a charging battery | 5 V | at least 3 |  |
| aluminium box, every load at its rating, 40 C outside | 61.54 C | at most 70 | 10.8 W |
| pump or fan switch at 10 A, back on the box floor: junction | 83.32 C | at most 125 | 0.87 W through 12 holes and 150 mm2 of pad |
| spares, 2 x 2 A, back on the box floor: junction | 80.42 C | at most 125 | 0.71 W through 12 holes and 150 mm2 of pad |
| Q1 at all loads, back on the box floor: junction | 90.81 C | at most 125 | 1.79 W through 20 holes and 150 mm2 of pad |
| 10 A blade fuse, back on the box floor | 104.7 C | at most 125 | 0.108 V at 10 A, about 40 K/W to the board and air; Littelfuse 297: 125 C. A fuse at 10 A is at its limit: 15 A when the pump really draws 10 A without a break |
| controller chip, air in the box | 77.79 C | at most 85 | STM32G473VET6: 85 C grade |
| sense voltage at 10 A | 0.5 V | at most 3 | ratio 20000, 1 k |
| sense voltage at 3.5 A | 1.944 V | at most 3 | ratio 1800, 1 k |
| sense fault into the clamp | 1.787 mA | at most 5 | 10 mA fault current x 1 k, limited by VS |
| 12 V reading at 16 V | 2.885 V | at most 3.2 |  |
| current per Micro-Fit contact, pump | 5 A | at most 6.5 | two contacts each way; 8.5 A is the maker's best case, derated for 4 circuits |

## Supplies

| | Value | Allowed | |
|---|---|---|---|
| 5 V, lowest | 4.826 V | at least 4.75 | LMR14030-Q1 0.750 V +-2 %; the display wants 4.75 V |
| 5 V, highest | 5.305 V | at most 5.4 | TCAN1042 and the gate allow 5.5 V |
| switching frequency | 497.8 kHz | 450 to 550 |  |
| inductor peak at full load | 1.695 A | at most 3.5 | 1.35 A load, 0.69 A ripple; MWSA1004S 10 uH saturates at 8.5 A, above the chip's current limit |
| 5 V ripple, 3 x 22 uF at half value | 5.254 mV | at most 50 |  |
| 3.3 V regulator loss | 0.325 W | at most 0.6 | AP7361C SOT-223: 110 K/W |
| 3.3 V regulator, input over what it needs | 0.85 V | at least 0.2 | Schottky 0.45 V, dropout 0.15 V at 0.25 A |
| sensor regulator, short circuit: junction limited by its own shutdown; PTC trips at | 0.25 A | at most 0.5 |  |
| sensor regulator loss, 20 mA from 14.4 V | 0.188 W | at most 0.3 | TPS7B6950 SOT-23-5, 210 K/W: 40 K |
| sensor supply at the connector, 20 mA through a tripped-once PTC | 4.6 V | at least 4.5 | BSMD1206-010: 1.6 to 15 ohm; the reading is a ratio, so the drop does no harm |

## Inputs and timing

| | Value | Allowed | |
|---|---|---|---|
| status line of 3.3 V logic at the pin | 2.256 V | at least 2.25 | lowest high level; needs 2.31 V |
| status line at 14.4 V: current into 3.3 V | 3.6 mA | at most 20 | eleven lines together; the 3.3 V rail draws at least 40 mA |
| buzzer | 2 s | 1 to 3 | EV.10.7.2; crystal, 1 ms steps |
| watchdog, longest | 21.28 ms | at most 25 | LSI -6 %; then every output is off |
| bit clock error, crystal, ageing included | 30 ppm | at most 1000 | 250 kbit/s and sample point 85 %, SJW 3 of 20 |
| CAN 2 load at 250 kbit/s | 15.86 % | at most 30 | torque each 10 ms, speed each 10 ms, sync, heartbeat, voltages each 20 ms |
| control tick, conversions only | 12.05 % of 1 ms | at most 20 |  |
