# One fault at a time: what happens

"Opens" = the shutdown circuit opens, or cannot be closed. Every line marked S was run on the real netlist (docs/SIMULATION.md). Nothing has been tried on a real board yet.

| Fault | What happens | Found by |
|---|---|---|
| **Wires to the board** | | |
| Brake pressure 1 or 2: open, shorted to 0 V, to its 5 V, to 12 V | Opens (S) | itself |
| Current sensor, either output: open, shorted to 0 V, 5 V, 12 V | Opens (S) | itself |
| Sensor supply shorted to 0 V or 12 V | Opens; the trackers survive 40 V, the sensor may not (S) | itself |
| BMS wire: open, 0 V, 12 V | Opens, BMS lamp, red flashing (S) | itself |
| IMD wire: open, 0 V, 12 V | Opens, IMD lamp, red flashing (S) | itself |
| Reset wire: open or 0 V | Cannot be reset (S) | itself |
| Reset wire shorted to 12 V, button stuck | Nothing resets; a trip stays (S) | next reset fails |
| Lamp wire shorted to 0 V | That lamp off, the switch limits the current; the rest works | lamp check |
| Status or copy wire shorted to 0 V or 12 V | Wrong display at the vehicle controller; thresholds do not move | vehicle controller |
| 12 V missing, fuse blown | All relays drop, all lamps dark | itself |
| **On the board** | | |
| 5 V of BSPD, IMD or BMS missing | Its two relays drop (S) | itself |
| 5 V regulator shorted through | Zener diode holds 5.6 V, still works (S) | not noticed |
| 5 V of the lamps missing | Lamps dark, shutdown works (S) | lamp check |
| One BSPD comparator chip, gate, timer or flip-flop dead or stuck at "no" | The other channel opens the circuit, same delay (S) | test 1 |
| BSPD comparator stuck at "yes" | Opens at once, or as soon as the car draws 50 A (S) | itself |
| BSPD window chip dead (U12 or U13) | Trip function works. An open wire on its two inputs is no longer seen, on the other two it is (S) | test 2 |
| One contact welded, or one relay driver shorted | The second contact in series still opens (S) | test 3 |
| BMS or IMD flip-flop stuck on | A fault still opens one relay directly, but it closes again when the fault goes (S) | test 4 |
| **BMS or IMD input comparator stuck at "healthy"** | **That input no longer trips. Not noticed while driving (S)** | test 2 |
| Net BRAKE_N shorted to 5 V, or the reset wire's three filters all failed | The BSPD does not trip. Not noticed while driving | test 1 |
| Status lamp clock stopped | Lamps stay on, or red does not flash | lamp check |

**What one fault can still hide.** Everything after the comparators is doubled, but each BMS and IMD input has one comparator chip, and both BSPD channels share the "brake" line and the 5 V.
A failure there is safe in most directions, not in all. So do these tests before every day of driving, power stage off:

1. BSPD: 7 A through a 10 turn test coil on the current sensor, press the brake: the circuit must open in under half a second. Once a month also measure GATE1 and GATE2 on the board: both must be at 0 V, else one of the two channels is dead.
2. Unplug, one after the other: each brake sensor, the current sensor, the BMS wire, the IMD wire. Each time the circuit must open and stay open after plugging back.
3. Touch GATE1 to 0 V on the board: the circuit must open. Same for GATE2 to GATE6. This finds a welded contact or a shorted driver. Once a month is enough.
4. After test 2, plug the BMS wire back: the circuit must stay open until the button is pressed.

This is a one-off board designed from datasheets and simulation. It is not certified and has no safety integrity level.
