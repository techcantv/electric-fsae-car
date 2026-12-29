# Traceability: FSAE EV shutdown board rev A

13 requirements: **13 covered**, 0 uncovered, 5 measured, 0 failed. 249 DFMEA rows (214 tracing to no requirement), 20 test points (3 on rails no requirement names), 22 bring-up steps, 12 documents.

Inputs: dfmea `review/dfmea.json`, testpoints `review/testpoints.csv`, bringup `hardware/fsae_ev_shutdown_board/test/bringup.json`, mech `hardware/fsae_ev_shutdown_board/mech`, docs `docs, hardware/fsae_ev_shutdown_board/docs`.

Not read: mech hardware/fsae_ev_shutdown_board/mech (not found).

| requirement | status | verify | DFMEA rows | test points | bring-up | documents | measured | coverage |
|---|---|---|---|---|---|---|---|---|
| **SAFE-1** BSPD without any programmable part opens the shutdown circuit when hard braking (30 bar default) and 5 kW of battery power last more than 0.5 s; trip between 0.40 and 0.48 s, below 57.9 A (EV.8.7.1, EV.8.7.2) | met | analysis | J2.hot-plug, J2.open, J2.mismate, J2.esd | - | - | safety.md (battery, circuit, shutdown), datasheet.md, manual.md | worst case 47.1 to 53.1 A, timer 0.405 to 0.463 s (docs/CALCULATIONS.md) | ok |
| **SAFE-2** An open or shorted wire on any sensor input opens the shutdown circuit (EV.8.7.3) | met | analysis | - | - | - | safety.md (circuit, shutdown), datasheet.md, manual.md | 22 faults of sensor wires simulated (docs/SIMULATION.md) | ok |
| **SAFE-3** BSPD, IMD and BMS each have their own normally open output, own 5 V supply and own latch; no path back into the shutdown circuit (EV.8.1.4, EV.8.1.5) | open | inspection | J2.hot-plug, J3.hot-plug, J4.hot-plug, J8.hot-plug +12 | - | - | safety.md (circuit, shutdown), assembly.md, datasheet.md, manual.md | - | ok |
| **SAFE-4** After a trip the circuit stays open until the button at the car is pressed and let go with the fault gone; buttons, TSMS or a stuck reset button cannot close it (EV.8.2.3) | open | test | J8.hot-plug, J8.open, J8.mismate, U27.damage +1 | - | req_safe_4 | safety.md (circuit, until), datasheet.md, manual.md | - | ok |
| **SAFE-5** No single welded contact, shorted relay driver or stuck latch keeps a real fault from opening the circuit | open | test | U27.damage | - | req_safe_5 | datasheet.md, manual.md | - | ok |
| **SAFE-6** Healthy, open and shorted BMS and IMD wires are told apart; open and shorted wires read as a fault | open | test | J3.hot-plug, J4.hot-plug, J8.hot-plug, J3.open +9 | - | req_safe_6 | datasheet.md, manual.md | - | ok |
| **IO-1** Contacts carry the coil current of the isolation relays: 7.5 A for 75 ms, 0.3 A steady; rated 16 A at 24 V DC (EV.8.1.2) | met | analysis | J7.hot-plug, J7.open, J7.mismate, J7.esd | - | - | datasheet.md, manual.md | Omron G2RL-1A-E, 16 A at 24 V DC; copper checked at 10 A | ok |
| **IO-2** Status light: green on and red off without fault; green off and red flashing 2.5 to 5 Hz at 50 % after a BMS or IMD fault until reset (EV.6.1.7) | open | test | J3.hot-plug, J4.hot-plug, J8.hot-plug, J3.open +10 | - | req_io_2 | datasheet.md, manual.md | - | ok |
| **IO-3** All four lamps and the signal to the tractive board come on within 1 s of 12 V for 2 to 6 s (EV.6.3) | met | analysis | J1.hot-plug, J8.hot-plug, J9.hot-plug, J1.open +12 | J1.1 (+12V_IN) | - | datasheet.md, manual.md | 3.9 to 5.7 s worst case (docs/CALCULATIONS.md) | ok |
| **IO-4** The red roll hoop light does not flash falsely while the IMD starts (FAQ 387): blanked for the first 7.7 to 10.8 s | open | test | J3.hot-plug, J3.open, J3.mismate, U24.damage +2 | - | req_io_4 | datasheet.md, manual.md | - | ok |
| **IO-5** Status lines and pressure copies to the vehicle controller, connector pins as in its INTERFACE.md; faults on those wires do not change this board's thresholds | open | test | - | - | req_io_5 | datasheet.md, manual.md | - | ok |
| **PWR-1** Works from 9 to 16 V; survives reversed 12 V and 40 V load dump; every branch fused | open | test | J1.hot-plug, J8.hot-plug, J1.open, J8.open +8 | J1.1 (+12V_IN) | sources_12v_in | datasheet.md, manual.md | - | ok |
| **MECH-1** 120 x 100 mm, four M4 holes, locking Micro-Fit 3.0 connectors at the edges | met | inspection | - | - | - | CALCULATIONS.md (100, 4), SIMULATION.md (100, 4, four), assembly.md, datasheet.md +2 | board file | ok |

## Not traced

- DFMEA rows tracing to no requirement: K1.contact-weld, J10.hot-plug, J11.hot-plug, J5.hot-plug, J6.hot-plug, C4.loss, C61.loss, D1.leakage, J10.open, J11.open, J5.open, J6.open +202.
- Test points on rails no requirement names (ground points are references, not counted): J7.1 (VS_I), J5.1 (VS_P1), J6.1 (VS_P2).

A requirement verified by test is covered by a test point on a rail it names or a bring-up step carrying its id; one verified by analysis, inspection or demo by a document naming its id or a report of its family sharing its figures. DFMEA rows show the risks on what it names; they do not count as coverage.
