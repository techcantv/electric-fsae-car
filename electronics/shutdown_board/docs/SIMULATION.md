# Simulation of the whole board

Written by `sim/board_sim.py`: ngspice on the netlist exported from the KiCad schematic, one run per line, simple models of the chips.
Time zero = 12 V on. BMS healthy from 0.8 s, IMD from 1.5 s, reset button let go at 6.3 s, brakes from 10.5 s unless the line says otherwise.

## Normal behaviour

| Case | Result |
|---|---|
| Switch on, healthy after 0.8 s (BMS) and 1.5 s (IMD), reset | all four lamps on from the start until 4.12 s, red never flashes, circuit open until the button is let go (6.30 s), then closed; green on |
| Braking with 60 bar and 100 A | opens after 0.436 s, stays open; BSPD ok line low: True |
| Braking with 60 bar for 0.35 s only, 100 A | stays closed |
| Braking with 60 bar at 40 A | stays closed |
| Light braking, 20 bar, 100 A | stays closed |
| 400 A without brakes (LEM output 1 saturated) | stays closed, saturation is not taken for a wire fault |
| Front brake circuit only, 60 bar, 100 A | opens after 0.436 s |
| BSPD trip, brakes released, then the button | stays open until the button, then closes |
| Button pressed while brakes and current are still there | stays open |
| BMS fault for 1 s | opens after 0.008 s; its lamp stays on although the fault is gone at 12 s; green off, red flashes at 4.13 Hz, 49 % on |
| IMD fault for 1 s | opens after 0.011 s; its lamp stays on although the fault is gone at 12 s; green off, red flashes at 4.13 Hz, 49 % on |
| IMD bad from the start | cockpit lamp on at once, red roll hoop light only from about 8 s, circuit cannot be closed |
| 12 V drops to 0 for 1 s (master switch) | circuit open until the next reset, lamp check runs again |
| Battery at 9.5 V | works, delay 0.435 s |

## One wire fault at a time

| Case | Result |
|---|---|
| Brake pressure 1: wire open | the circuit cannot be closed |
| Brake pressure 1: short to 0 V | the circuit cannot be closed |
| Brake pressure 1: short to its 5 V | the circuit cannot be closed |
| Brake pressure 1: short to 12 V | the circuit cannot be closed |
| Brake pressure 2: wire open | the circuit cannot be closed |
| Brake pressure 2: short to 0 V | the circuit cannot be closed |
| Brake pressure 2: short to its 5 V | the circuit cannot be closed |
| Brake pressure 2: short to 12 V | the circuit cannot be closed |
| Current, +-75 A output: wire open | the circuit cannot be closed |
| Current, +-75 A output: short to 0 V | the circuit cannot be closed |
| Current, +-75 A output: short to its 5 V | the circuit cannot be closed |
| Current, +-75 A output: short to 12 V | the circuit cannot be closed |
| Current, +-500 A output: wire open | the circuit cannot be closed |
| Current, +-500 A output: short to 0 V | the circuit cannot be closed |
| Current, +-500 A output: short to its 5 V | the circuit cannot be closed |
| Current, +-500 A output: short to 12 V | the circuit cannot be closed |
| Supply of pressure sensor 1: short to 0 V | the circuit cannot be closed |
| Supply of pressure sensor 1: short to 12 V | the circuit cannot be closed |
| Supply of pressure sensor 2: short to 0 V | the circuit cannot be closed |
| Supply of pressure sensor 2: short to 12 V | the circuit cannot be closed |
| Supply of the current sensor: short to 0 V | the circuit cannot be closed |
| Supply of the current sensor: short to 12 V | the circuit cannot be closed |
| BMS wire open | the circuit cannot be closed |
| BMS wire shorted to 0 V | the circuit cannot be closed |
| BMS wire shorted to 12 V | the circuit cannot be closed |
| IMD wire open | the circuit cannot be closed |
| IMD wire shorted to 0 V | the circuit cannot be closed |
| IMD wire shorted to 12 V | the circuit cannot be closed |
| Reset wire shorted to 12 V, BMS fault from 8 s to 9 s | opens and stays open: a stuck button cannot reset |
| Reset wire open or shorted to 0 V | the circuit cannot be closed |

## One fault on the board at a time

| Case | Result |
|---|---|
| 5 V of the BSPD missing | the circuit cannot be closed |
| 5 V regulator of the BSPD shorted through | braking with current still opens the circuit, after 0.436 s |
| 5 V of the IMD part missing | the circuit cannot be closed, IMD lamp on, red flashing |
| 5 V of the BMS part missing | the circuit cannot be closed, BMS lamp on, red flashing |
| 5 V of the lamps missing | all lamps dark (seen at the lamp check); the shutdown functions work: braking with current still opens the circuit, after 0.436 s |
| Comparator U14 dead (channel A) | braking with current still opens the circuit, after 0.436 s |
| Comparator U15 dead (channel B) | braking with current still opens the circuit, after 0.436 s |
| Pressure 1 comparator never sees the brake | braking with current still opens the circuit, after 0.436 s |
| Current comparator A never sees the current | braking with current still opens the circuit, after 0.436 s |
| Timer comparator A never trips | braking with current still opens the circuit, after 0.436 s |
| Current comparator A stuck at current on | braking with current still opens the circuit, after 0.436 s |
| Timer comparator A stuck at trip | braking with current still opens the circuit, after 0.436 s |
| Window comparator stuck at fault | the circuit cannot be closed |
| Gate U16 dead (channel A) | braking with current still opens the circuit, after 0.436 s |
| Flip-flop A stuck on | braking with current still opens the circuit, after 0.436 s |
| Driver Q1 shorted: relay K1 always on | braking with current still opens the circuit, after 0.436 s |
| Contact K1 welded | braking with current still opens the circuit, after 0.436 s |
| Contact K2 welded | braking with current still opens the circuit, after 0.436 s |
| Pressure comparator stuck at brake on | opens 0.438 s after the current passes 50 A, without any braking: the car cannot be driven |
| Window comparators U12 dead, pressure wire 2 open | two faults: the other window chip still opens the circuit |
| Window comparators U12 dead, pressure wire 1 open | two faults: not detected. The dead chip alone changes nothing, only the wire test before driving finds it |
| BMS: contact K5 welded | a real fault still opens the circuit, after 0.007 s; it stays open after the fault goes |
| BMS: contact K6 welded | a real fault still opens the circuit, after 0.007 s; it stays open after the fault goes |
| BMS: driver Q5 shorted | a real fault still opens the circuit, after 0.007 s; it stays open after the fault goes |
| BMS: latch flip-flop stuck on | a real fault still opens the circuit, after 0.007 s; it closes again when the fault goes: the memory is lost, the lamp and the test before driving show it |
| BMS: input comparator stuck at healthy | NOT DETECTED: this input no longer trips. Only the unplug test before driving finds it |
| BMS: input comparator stuck at fault | the circuit cannot be closed |
| IMD: contact K3 welded | a real fault still opens the circuit, after 0.011 s; it stays open after the fault goes |
| IMD: contact K4 welded | a real fault still opens the circuit, after 0.011 s; it stays open after the fault goes |
| IMD: driver Q3 shorted | a real fault still opens the circuit, after 0.011 s; it stays open after the fault goes |
| IMD: latch flip-flop stuck on | a real fault still opens the circuit, after 0.011 s; it closes again when the fault goes: the memory is lost, the lamp and the test before driving show it |
| IMD: input comparator stuck at healthy | NOT DETECTED: this input no longer trips. Only the unplug test before driving finds it |
| IMD: input comparator stuck at fault | the circuit cannot be closed |
