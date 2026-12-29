# Traceability: FSAE EV vehicle controller rev A

16 requirements: **16 covered**, 0 uncovered, 0 measured, 0 failed. 241 DFMEA rows (56 tracing to no requirement), 100 test points (11 on rails no requirement names), 63 bring-up steps, 10 documents.

Inputs: dfmea `review/dfmea.json`, testpoints `review/testpoints.csv`, bringup `hardware/vehicle_controller/test/bringup.json`, mech `hardware/vehicle_controller/mech`, docs `docs, hardware/vehicle_controller/docs`.

Not read: mech hardware/vehicle_controller/mech (not found).

| requirement | status | verify | DFMEA rows | test points | bring-up | documents | measured | coverage |
|---|---|---|---|---|---|---|---|---|
| **PWR-1** Runs from the car's 12 V battery, 9 to 16 V on +12V, survives a reversed battery and 40 V transients (TVS clamps below 35 V) | open | test | J7.esd, F8.rating, Q1.thermal, U3.output-overvoltage +59 | F1.1 (+12V), F1.1 (+12V), F2.1 (+12V), F2.1 (+12V) +27 | req_pwr_1 | datasheet.md, manual.md | - | ok |
| **PWR-2** +5V output 4.75 to 5.4 V at 2.5 A for logic and display | open | test | J14.esd, J3.esd, J4.esd, J7.esd +70 | TP3.1 (+5V), TP8.1 (5V_BL) | req_pwr_2 | datasheet.md, manual.md | - | ok |
| **PWR-3** +3V3 output 3.3 V within 2 % at 300 mA | open | test | J16.esd, SW1.esd, U13.bus-fault, J16.hot-plug +28 | J16.4 (+3V3), J17.1 (+3V3), TP4.1 (+3V3) | req_pwr_3 | datasheet.md, manual.md | - | ok |
| **PWR-4** Pump and fan 10 A each, brake light 1.5 A, buzzer 1 A, two spares 2 A each; every branch behind its own blade fuse (EV.7.6) | open | test | J11.esd, J12.esd, J13.esd, J5.esd +16 | - | req_pwr_4 | datasheet.md, manual.md | - | ok |
| **SAFE-1** T.4.2: two accelerator sensors with their own connector, supply and converter; more than 10 % apart, open or shorted for more than 100 ms: motor power off | open | test | Q1.thermal, Q1.short, VIN.overvoltage, J1.hot-plug +25 | J15.A4 (VBUS), J15.A9 (VBUS), J15.B4 (VBUS), J15.B9 (VBUS) +9 | req_safe_1 | datasheet.md, manual.md | - | ok |
| **SAFE-2** T.4.3: brake sensor fault for more than 100 ms: motor power off; J5 can be unplugged without touching board S | open | test | J5.esd, J6.esd, J9.esd, J10.esd +12 | J5.4 (GND) | req_safe_2 | datasheet.md, manual.md | - | ok |
| **SAFE-3** EV.4.7: brake on and accelerator above 25 %: motor power off at once until the accelerator is below 5 % | open | test | J5.esd, J5.hot-plug, J5.open, J5.mismate | - | req_safe_3 | datasheet.md, manual.md | - | ok |
| **SAFE-4** EV.10.6: ready to drive only with high voltage on, brake held and start button pressed; again after every shutdown | open | test | J5.esd, J6.esd, J5.hot-plug, J6.hot-plug +4 | - | req_safe_4 | datasheet.md, manual.md | - | ok |
| **SAFE-5** EV.10.7: sound once for 1 to 3 s | open | test | - | - | req_safe_5 | datasheet.md, manual.md | - | ok |
| **SAFE-6** EV.3.1.1, EV.3.1.3, EV.3.3.3: torque is only ever reduced; never backwards, never regenerating | open | analysis | - | - | - | datasheet.md, manual.md | - | ok |
| **SAFE-7** Brake light comes on from the brake pressure (5 to 13 bar) with the controller chip dead | open | test | - | - | req_safe_7 | datasheet.md, manual.md | - | ok |
| **SAFE-8** Lost messages, a hung program or a stopped clock: no torque request, key relay open, every switch off within 25 ms (watchdog), 100 ms (motor controller silent) or 250 ms (battery silent) | open | test | Q1.thermal, Q1.short, VIN.overvoltage, J1.hot-plug +25 | J15.A4 (VBUS), J15.A9 (VBUS), J15.B4 (VBUS), J15.B9 (VBUS) +9 | req_safe_8 | datasheet.md, manual.md | - | ok |
| **IO-1** CAN 1 at 250 kbit/s to the battery management and charger, CAN 2 to the motor controller through board T; 120 ohm on each, can be cut | open | test | J6.esd, J9.esd, Q1.thermal, Q1.short +37 | J15.A4 (VBUS), J15.A9 (VBUS), J15.B4 (VBUS), J15.B9 (VBUS) +9 | req_io_1 | INTERFACE.md (1, 120, 2), datasheet.md, manual.md | - | ok |
| **IO-2** Four wheel speeds, two water temperatures, ten status lines, start button with lamp | open | test | J8.esd, J8.hot-plug, J8.mismate, J8.open | - | req_io_2 | INTERFACE.md (button, lines, status), datasheet.md, manual.md | - | ok |
| **IO-3** microSD log, USB-C service port, serial display with 5 V, LED bar, SWD | open | test | J14.esd, J16.esd, J16.esd, J17.esd +108 | TP3.1 (+5V), TP8.1 (5V_BL), J15.A4 (VBUS), J15.A9 (VBUS) +11 | req_io_3 | INTERFACE.md (5), datasheet.md, manual.md | - | ok |
| **MECH-1** 120 x 100 mm, four M4 holes, locking connectors that cannot be plugged into each other's place | open | inspection | - | - | - | BENCH_TEST.md (100, 4, connectors), CALCULATIONS.md (100, 4, holes), CONNECTORS.md (4, connectors, locking), INTERFACE.md (100, 120, 4) +4 | - | ok |

## Not traced

- DFMEA rows tracing to no requirement: Q2.short, Q5.short, SW2.esd, Q2.thermal, Q5.thermal, J2.hot-plug, Y1.no-start, J2.open, R60.heat, Y1.accuracy, C10.short, C31.short +44.
- Test points on rails no requirement names (ground points are references, not counted): J17.10 (NRST), J6.9 (RESET_SW), J16.5 (SD_CLK), J17.4 (SWCLK), J17.2 (SWDIO), J15.A5 (USB_CC1), J15.B5 (USB_CC2), J15.A7 (USB_CN), J15.B7 (USB_CN), J15.A6 (USB_CP), J15.B6 (USB_CP).

A requirement verified by test is covered by a test point on a rail it names or a bring-up step carrying its id; one verified by analysis, inspection or demo by a document naming its id or a report of its family sharing its figures. DFMEA rows show the risks on what it names; they do not count as coverage.
