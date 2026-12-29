# FSAE EV shutdown board, rev A

Board S of an electric Formula SAE style car. It opens the shutdown circuit, and with it the battery relays, when the brake system plausibility device (BSPD), the battery management system (BMS) or the insulation monitor (IMD) says so.
It drives the BMS and IMD cockpit lamps and the green and red status light. 12 V only, no programmable part: comparators, gates, flip-flops, relays.
120 x 100 mm, 4 layers, all parts on top. Designed 28 December 2026 from Formula SAE Rules 2027 V1.0. **Nothing is built or measured yet.**

## What it does

| Function | How | Worst case on paper |
|---|---|---|
| BSPD | (front or rear brake above 30 bar) and (battery above 50 A) for 0.43 s. Two channels side by side, each with its own comparators, timer, latch and relay | 47 to 53 A (5 kW is 57.9 A at 86.4 V), 0.405 to 0.463 s, contact open by 0.482 s |
| Sensor wires | Any open or shorted wire of the three sensors opens the circuit | margins 42 mV or more |
| BMS, IMD | Healthy = a middle voltage, made by a resistor in the far plug. Open and shorted wires are both faults | |
| Contacts | Two relay contacts in series for each of the three, 16 A at 24 V DC, isolated from everything else | |
| Reset | One button at the car, not in the cockpit. Acts when it is let go, so a stuck button resets nothing | |
| Status light | Green = no fault. Red flashes after a BMS or IMD fault until reset | 3.1 to 4.2 Hz, 50 % |
| Lamp check | All four lamps and the signal to the tractive board | 3.9 to 5.7 s from switching on |
| Start | The red light ignores the first 8 s, while BMS and IMD start | 7.7 to 10.8 s |

**After switching on, the circuit is open until the reset button is pressed.** The rules (EV.8.2.3) ask that a person at the car resets a trip. If the board closed by itself at power-up, a short drop of the 12 V while driving would erase a trip.
Green then only means "no fault stored"; it does not mean the circuit is closed.

A BSPD trip has no lamp of its own (the rules ask for none): see the BSPD light on the board or the line to the vehicle controller.

## Connectors (Molex Micro-Fit 3.0; pins 1..n are the row at the edge, n+1..2n the row behind it)

| Connector | Pins | Mating housing |
|---|---|---|
| J1 12 V IN | 1 +12 V after the master switch, 2 chassis ground. Feed fuse 10 A or less | 43645-0200 |
| J2 BSPD contact | 1, 3 from the 12 V feed; 2, 4 to J3 | 43025-0400 |
| J3 IMD contact | 1, 3 from J2; 2, 4 to the inertia switch and the three buttons | 43025-0400 |
| J4 BMS contact | 1, 3 from the buttons; 2, 4 to the over-travel switch, then the TSMS | 43025-0400 |
| J5 BRAKE 1 front, J6 BRAKE 2 rear | 1 +5 V, 2 0 V, 3 signal | 43645-0300 |
| J7 CURRENT | 1 +5 V, 2 output +-75 A, 3 0 V, 4 0 V, 5 output +-500 A, 6 free | 43025-0600 |
| J8 BMS IMD RESET | 1 BMS (through **2.2 k in the plug at the Orion**, discharge enable), 2 0 V, 3 IMD OKHS (through **1.0 k in the plug at the IMD**), 4 0 V, 5 and 6 reset button, 7 sense after the over-travel switch, 8 sense after the TSMS, 9 sense after the interlocks, 10 0 V | 43025-1000 |
| J9 LAMPS | 1 status green, 2 status red, 3 BMS lamp, 4 IMD lamp (12 V, 0.5 A each), 5 to 7 0 V, 8 lamp check out: 12 V through 1 k during the check | 43025-0800 |
| J10 TO VCU | 1 BSPD, 2 IMD, 3 BMS ok; 4 to 8 SDC1 to SDC5; 9 reset button; 10, 11 0 V; 12 free. 5 V through 1 k, high = ok | 43025-1200 |
| J11 BRAKE COPY | 1 brake 1, 2 brake 2, 3 the 5 V they refer to, 4 0 V | 43645-0400 |

J2, J3 and J4 fit each other's plugs. A swap still works, because all three contacts are in series, but the sense lines then name the wrong place. Mark the plugs.
J10 and J11 follow the vehicle controller's `docs/INTERFACE.md`. One difference: SDC3 is sensed at J8 pin 7, by a wire from behind the over-travel switch. Without that wire, SDC3 reads "not ok".

## What the harness needs

- The shutdown circuit branch needs its own fuse of 10 A or less, slow, right after the feed. The 20 A battery fuse is too big for these plugs (8.5 A per contact, two in parallel).
- Current sensor LEM DHAB S/124 around battery plus or minus. The direction does not matter, the board reads both. Add a 10 turn test coil to two 4 mm jacks marked CS+ and CS-, not red, not black.
- Keep other high current cables 50 mm away from it.
- Orion BMS 2: set discharge enable (pin 7) to switch off on every fault the rules list. Bender iso175: do not start its self test while driving, it drops OKHS for 5 s and trips.
- Brake threshold: change the 37.4 k resistor of each circuit. docs/CALCULATIONS.md has the values for 20 to 50 bar, for the 0-3000 psi and a 0-1500 psi sensor.

## Bench test, before it goes in the car

Current limited 12.6 V supply at 1 A. Pots or a second supply for the sensors. The three contacts wired in series with a 12 V lamp. Write the numbers down.

1. **No plugs but J1.** Draw should be below 0.1 A. +5VB, +5VI, +5VM, +5VL each 4.90 to 5.10 V. Reversed supply: no current.
2. **Lamp check.** Lamps on J9: all four on at once, off after 3.9 to 5.7 s. Then BMS and IMD lamps on (nothing plugged in), red flashing after 8 to 11 s at 3.1 to 4.2 Hz.
3. **Healthy inputs.** 2.2 k from J8.1 to 0 V, 1.0 k from J8.3 to 12 V. 0.5 V on both brake inputs, 2.5 V on J7.2 and J7.5. Press and let go the button: six relays click, lamp in the contact circuit on, green on.
4. **Wires.** Open and short each input to 0 V, 5 V and 12 V, one at a time. The circuit must open every time and stay open until the button.
5. **BSPD threshold.** 60 bar (1.66 V) on brake 1. Raise J7.2 slowly from 2.5 V with J7.5 left at 2.5 V: trip between 3.80 and 3.87 V. Then J7.5 alone: 2.66 to 2.71 V. Downwards from 2.5 V: 1.15 to 1.22 V on J7.2, 2.30 to 2.36 V on J7.5. (Board alone, without the error of the LEM sensor.)
6. **BSPD delay.** Scope on TIMER_A or TRIP_A_N and on the contact. Step the brake input: contact open after 0.40 to 0.48 s. Same for channel B.
7. **Brake threshold.** J7.2 at 4.5 V, raise brake 1: the circuit opens 0.43 s after it passes 1.07 to 1.10 V. Same for brake 2.
8. **Contacts one by one.** Circuit closed, touch GATE1 to GATE6 to 0 V in turn: the lamp in the circuit must go out each time.
9. **Stuck button.** Button held pressed, cause a fault, remove it: stays open.
10. **In the car.** Coil test with 7 A x 10 turns and the brake pedal; IMD test with the resistor from battery to chassis; BMS test by unplugging a temperature sensor.

Then coat the board (acrylic, by brush around the relays, they are not sealed). Keep it out of connectors and off the test pads.

## Files

| | |
|---|---|
| docs/CALCULATIONS.md | worst case numbers, from `calc/thresholds.py`; `calc/check_values.py` compares its values with the netlist |
| docs/SIMULATION.md | the whole netlist in ngspice, normal use and one fault at a time, from `sim/board_sim.py` |
| docs/TESTPOINTS.md | where the test pads are |
| docs/FAULTS.md | one page: single faults, what still hides, tests before driving |
| hardware/ | `gen_sch.py` and `gen_pcb.py` make the KiCad project; `lib/` the parts KiCad lacks |
| manufacturing/ | what goes to the board house |

`studio.toml` runs everything with Product Studio.

## Open points

1. Nothing is measured. The simulation uses simple chip models.
2. The LEM and Honeywell outputs with a broken ground wire are not in their datasheets. Test 4 must include the 0 V wires.
3. Honeywell says the MLH sensors are not for safety stops. The rules need two brake circuits read, which covers one dead sensor, not both.
4. Relays: 10 g shock rating while closed. Mount the board on rubber, long side across the car. A contact that bounces does not reset the latch.
5. Six relay coils take 0.21 A and make 2.6 W all the time. In a small closed box the air around it may be 45 C at most (computed); above that, give the box openings.
6. The high current path was checked at 10 A on paper.
