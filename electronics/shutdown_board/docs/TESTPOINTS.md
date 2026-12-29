# Test pads

Written by hardware/gen_pcb.py. x from the left edge, y from the top edge, seen from the front, mm.

| Signal | x | y | Side | |
|---|---|---|---|---|
| +12VP | 95.5 | 27.8 | front | 12 V behind fuse and reverse protection |
| +5VB | 43.0 | 91.5 | front | 4.90 to 5.10 V |
| +5VI | 61.5 | 62.5 | front | 4.90 to 5.10 V |
| +5VL | 89.8 | 44.2 | front | 4.90 to 5.10 V |
| +5VM | 50.2 | 88.0 | front | 4.90 to 5.10 V |
| BMS_MID | 80.7 | 20.0 | back | between the two contacts |
| BRAKE_N | 46.8 | 89.8 | front | low = brake above 30 bar |
| BSPD_MID | 26.3 | 20.0 | back | between the two contacts |
| GATE1 | 19.6 | 44.6 | front | touch to 0 V: relay K1 must drop |
| GATE2 | 33.0 | 44.6 | front | touch to 0 V: relay K2 must drop |
| GATE3 | 46.8 | 44.6 | front | touch to 0 V: relay K3 must drop |
| GATE4 | 60.2 | 44.6 | front | touch to 0 V: relay K4 must drop |
| GATE5 | 74.0 | 44.6 | front | touch to 0 V: relay K5 must drop |
| GATE6 | 87.4 | 44.6 | front | touch to 0 V: relay K6 must drop |
| GND | 113.0 | 18.0 | front | 0 V |
| GND | 117.6 | 84.0 | front | 0 V |
| IA_N | 52.5 | 88.2 | front | low = more than 50 A, channel A |
| IB_N | 45.2 | 92.0 | front | low = more than 47 A, channel B |
| IMD_MID | 53.5 | 20.0 | back | between the two contacts |
| OK_I | 78.0 | 65.0 | front | high = IMD healthy |
| OK_M | 62.0 | 83.2 | front | high = BMS healthy |
| RANGE_N | 43.0 | 93.8 | front | low = a sensor wire is open or shorted |
| S_IA | 39.8 | 95.0 | front | current, 26.7 mV/A around 2.5 V |
| S_IB | 38.8 | 97.2 | front | current, 4 mV/A around 2.5 V |
| S_P1 | 25.2 | 44.0 | front | brake 1, filtered |
| S_P2 | 36.5 | 96.5 | front | brake 2, filtered |
| TIMER_A | 57.8 | 44.2 | front | ramp, trips at 3.31 V, use a 10 M probe |
| TIMER_B | 28.8 | 62.2 | front | ramp, trips at 3.31 V, use a 10 M probe |
| TRIP_A_N | 49.0 | 90.2 | front | low = channel A tripped |
| TRIP_B_N | 45.2 | 94.2 | front | low = channel B tripped |
