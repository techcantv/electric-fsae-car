# Connectors

Seen from above, pin 1 is the square pad. High voltage: Molex Mini-Fit Jr (4.2 mm, 600 V, 9 A), terminals 39-00-0039. 12 V: Molex Micro-Fit 3.0 (3 mm, 8.5 A), terminals 43030-0007.

## 12 V side

| Plug | Pin | Signal | Level |
|---|---|---|---|
| **J1 SHUTDOWN** (43025-0400) | 1, 2 | Shutdown circuit, after the last interlock | 12 V, 3.9 A for 75 ms per relay, then 0.5 A |
| | 3, 4 | Ground | return of all coils |
| **J2 RELAYS** (43025-0600) | 1, 2 | Minus isolation relay, coil + and - | 12 V, limited to 5 A |
| | 3, 4 | Plus isolation relay, coil + and - | 12 V, limited to 5 A |
| | 5, 6 | Normally closed auxiliary contacts of both relays, in series | 1.3 mA; without them close JP1 |
| **J3 SIGNALS** (43025-1200) | 1 | 12 V behind the master switch, own wire from the fuse box | 1.2 A |
| | 2, 12 | Ground | |
| | 3, 4 | CAN high, CAN low from the vehicle controller | 120 ohm here (JP3) |
| | 5 | KEY_EN: high closes the Sevcon's key, once the plus relay is ordered | 3.3 to 12 V = on, open = off |
| | 6 | Throttle in | 0 to 5 V, open = 0 |
| | 7 | Lamp check from the shutdown board | 12 V = both lamps on |
| | 8 | Vehicle side voltage | 0 to 4.5 V = 0 to 136 V (30.27 V per volt), 1 k |
| | 9 | Pack voltage | same |
| | 10 | RUN: minus relay ordered | 5 V, 1 k |
| | 11 | PLUS: plus relay ordered | 5 V, 1 k |
| **J4, J9 LAMP** (43025-0200) | 1, 2 | Ready to Move lamp + and ground, one plug per lamp | 12 V, 0.5 A, limited to 1.5 A |

## High voltage

| Plug | Pin | Signal | Fuse |
|---|---|---|---|
| **J5 PACK** (39-01-2040) | 1 | Pack plus, stud of the plus relay on the battery side | F1, 4 A |
| | 2, 3 | empty | |
| | 4 | Pack minus, stud of the minus relay on the battery side | F2, 1 A |
| **J6 VEHICLE** (39-01-2060) | 1 | Vehicle plus, stud of the plus relay on the car side | F3, 6 A |
| | 2 | Vehicle minus, stud of the minus relay on the car side | F4, 1 A |
| | 3 | Discharge resistor; its other end is on the vehicle plus stud | none, by rule |
| | 4 | Discharge return: a second wire to the vehicle minus stud | none, by rule |
| | 5, 6 | "High Voltage Present" lamp outside: +, -, one to eight red LEDs in series, 6 mA | behind F3 |
| **J7 PRECHARGE R** (39-01-2020) | 1, 2 | Precharge resistor | F1 and F3 |
| **J8 SEVCON** (39-01-2080) | 1, 2 | Key, to AMPSEAL pin 1 or 6 | F3 |
| | 3, 4 | Minus, from the controller's own B-, nowhere else | |
| | 5, 6 | CAN high, low, to AMPSEAL pins 16, 27 (or 13, 24); link pins 2 and 24 if the controller is the end of the bus, else keep JP4 closed as the only terminator there | |
| | 7, 8 | Throttle and its minus, to AMPSEAL pin 22 and B- | |

J8 wires are high voltage: orange, in conduit, away from every 12 V wire (EV.7.3, EV.7.5.3).

## Lights on the board

RUN, PLUS (green) and STOP (red: not running, also for the first 0.3 s); 5 V (right edge); three red ones "HIGH VOLTAGE PRESENT".
