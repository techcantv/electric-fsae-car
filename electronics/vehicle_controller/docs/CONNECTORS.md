# Connectors of board V (rev A)

Molex Micro-Fit 3.0, right angle, locking. Every size is used once, so a plug fits only its own place; the two exceptions are harmless: APPS1 and APPS2 (swapped = both sensors read out of range = no torque) and PUMP and FAN (same circuit). Two-row parts: pins 1..n are the row at the board edge, n+1..2n the inner row (Molex numbering). Pin 1 has the square pad.
Wire: 18 AWG for PUMP, FAN and LIGHTS (contact 43030-0038 class), 20 to 24 AWG elsewhere. Plugs: 43025-xx00 two rows, 43645-xx00 one row.

| Ref | Name | Size | Molex header | Where |
|---|---|---|---|---|
| J1, J2 | +12V, 0V | M4 stud | Wuerth 74651194 | left; ring terminals, all-metal lock nuts, 12 AWG, 30 A fuse at the battery |
| J3, J4 | APPS1, APPS2 | 1x3 | 43650-0300 | top |
| J5 | BRAKE PRESSURE | 1x4 | 43650-0400 | top |
| J14 | DISPLAY | 1x5 | 43650-0500 | top |
| J8 | WHEELS + WATER | 2x8 | 43045-1600 | top |
| J9 | BMS CAN | 2x3 | 43045-0600 | right |
| J7 | COCKPIT | 1x6 | 43650-0600 | right |
| J15 | USB-C | | service only | right |
| J16 | microSD | | FAT32 card | right |
| J6 | SHUTDOWN BOARD | 2x6 | 43045-1200 | bottom |
| J10 | TRACTIVE BOARD | 2x5 | 43045-1000 | bottom |
| J13 | LIGHTS | 2x4 | 43045-0800 | bottom |
| J12, J11 | FAN, PUMP | 2x2 | 43045-0400 | bottom |
| J17 | SWD | 2x5, 1.27 mm | Cortex debug | middle |

## Pins

| J3 APPS1 | | J4 APPS2 | |
|---|---|---|---|
| 1 | 5 V, own regulator and 0.1 A fuse | 1 | 5 V, another regulator and fuse |
| 2 | signal, rising 0.35 to 2.15 V, 4.7 k to ground | 2 | signal, falling 4.65 to 2.85 V, 4.7 k to 5 V |
| 3 | GND | 3 | GND |

Variohm Euro-XPD: which wire colour is supply, ground or signal is only drawn in its sheet, not written: check with the maker's drawing before crimping.

| J5 | | J14 | | J7 | |
|---|---|---|---|---|---|
| 1 | front pressure copy | 1 | 5 V, 1.1 A fuse | 1 | start button to GND |
| 2 | rear pressure copy | 2 | GND | 2 | GND |
| 3 | 5 V reference of the sensors | 3 | TX, 3.3 V, to the display's RX | 3 | start lamp minus, up to 0.5 A |
| 4 | GND | 4 | RX, 3.3 or 5 V | 4 | +12 V for the lamp, 0.5 A fuse |
| | | 5 | GND | 5 | LED bar 5 V, 1.1 A fuse |
| | | | | 6 | LED bar data (WS2812) |

| J8 | | | |
|---|---|---|---|
| 1 to 4 | 5 V for the wheel sensors, 0.1 A in total | 9 | front left signal |
| 5, 6 | GND | 10 | front right signal |
| 7 | water sensor 1 | 11 | rear left signal |
| 8 | water sensor 2 | 12 | rear right signal |
| | | 13 to 16 | GND |

| J9 | | J11, J12 | | J13 | |
|---|---|---|---|---|---|
| 1, 4 | CAN 1 high | 1, 2 | GND | 1 to 4 | GND |
| 2, 5 | CAN 1 low | 3, 4 | switched +12 V, 10 A | 5 | spare 1, 2 A |
| 3, 6 | GND | | | 6 | spare 2, 2 A |
| | in and out, for a chain | | | 7 | brake light, 1.5 A |
| | | | | 8 | buzzer, 1 A |

J6, J10 and J5 to the other boards: [INTERFACE.md](INTERFACE.md).

## Fuses (mini blade, 32 V)

F1 pump 10 A, F2 fan 10 A, F3 lights, buzzer and spares 7.5 A, F4 logic 3 A. A pump or fan that really draws 10 A without a break needs a 15 A fuse: the board, the two contacts and two 18 AWG wires carry it; measure first.
