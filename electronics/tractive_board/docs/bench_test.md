# Bench test, before the pack ever touches the board

Needed: 12 V supply with current limit, isolated 0-110 V DC supply (limit 0.1 A for steps 5 to 7, 1.5 A for steps 8 to 11), multimeter, oscilloscope with an isolated or battery powered front end, 500 V insulation tester, two 12 V lamps, a capacitor bank of about 5 mF rated 160 V, two GV200MA or two 12 V car relays, a 100 ohm and a 470 ohm power resistor (50 W).

**Danger:** steps 5 to 10 use up to 101 V DC. Work with one hand, wear class 0 gloves above 60 V, discharge the bank and measure before touching.

| # | Do | Expect |
|---|---|---|
| 1 | Nothing connected. Insulation tester 500 V between J5 pin 1+4 joined, J6 all joined, J1 pin 3: each pair | over 100 Mohm, three times |
| 2 | Ohmmeter: J6 pin 3 to 4 | under 1 ohm (discharge relay closed). J5 pin 1 (after F1, TP6) to J7 pin 1: open |
| 3 | 12 V, limit 0.3 A, on J3 pin 1 and 2 | 0.05 to 0.15 A; TP4 4.75 to 5.2 V; TP12 to TP13 4.6 to 5.4 V |
| 4 | 12 V on J3 pin 7; lamps on J4, J9 | both on. Remove: both off |
| 5 | 0 to 110 V slowly on J6 pin 1 (+) and 2 (-) | HIGH VOLTAGE PRESENT on between 55.6 and 59.0 V, Ready to Move lamps flash 0.86 to 1.19 Hz from the same range; going down, off between 55.2 and 50.8 V |
| 6 | Same, 100.0 V | J3 pin 8: 3.26 to 3.35 V |
| 7 | 100.0 V on J5 pin 1 (+) and 4 (-) | J3 pin 9: 3.26 to 3.35 V, pins 8 and 9 within 2 % of each other |
| 8 | 100 ohm on J7, 470 ohm from J6 pin 1 to pin 3. JP1 closed (or contacts wired). 100 V on J5; capacitor bank between J6 pin 1 and 2, bank's minus joined to J5 pin 4 through the minus relay's contact. 12 V, 6 A, on J1 | after 0.3 s K1 and K2 click, minus relay closes; bank rises; PLUS light and plus relay at 90 to 98 V. Record both voltages: at least 90 % |
| 9 | Take J1 away | relays open: contact opens under 50 ms after the 12 V goes (scope). Bank under 60 V in 5 s |
| 10 | Repeat 8 with J7 unplugged | after 4.6 to 6.4 s everything opens, STOP light. Stays so until J1 is cycled |
| 11 | Repeat 8, then pull J5 while PLUS is lit | all off in under 0.25 s |
| 12 | JP1 open, no contact wired, J1 on | nothing starts |
| 13 | CAN: two adapters at 250 kbit/s, one on J3 pins 3, 4, one on J8 pins 5, 6. Send 100 000 frames each way at once | no error frames, no bus-off |
| 14 | 2.50 V on J3 pin 6 | J8 pin 7 to 8: 2.40 to 2.60 V. Remove: under 0.05 V |
| 15 | KEY_EN 5 V while PLUS is lit | J8 pin 1 carries the voltage of J6 pin 1; gone when either goes |

**In the car, wheels off the ground:** first start with 47 ohm and 330 ohm. Record VEH_OUT. The time from 0 to 63 % of the pack voltage divided by 47 ohm is the capacitance. Then choose the resistors from the README table and repeat 9 with the real controller.
