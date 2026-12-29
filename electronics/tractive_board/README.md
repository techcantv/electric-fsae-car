# FSAE EV tractive board, rev A

Sits inside the battery container, beside the two isolation relays. It precharges and discharges the motor controller's capacitors, shows when high voltage is present, flashes the Ready to Move lights and connects the motor controller (Sevcon Gen4 Size 6) to the 12 V side without a galvanic path. No programmable part. **Never built, never tested. 101 V DC from a pack that can deliver about 4 kA.**

120 x 100 mm, 4 layers, 33 mm tall without plugs. Three copper areas: pack side, vehicle side, 12 V side.

| Question | Answer |
|---|---|
| Distance between the three areas | **5.23 mm at least**, all layers laid on top of each other (`hardware/spacing.py`, `docs/isolation.png`). The rule asks for 5.0 mm. Under every isolator 7.25 mm of bare board plus a slot |
| When does the plus relay close? | At 94 % of the pack voltage; 90.1 to 97.9 % with every tolerance |
| If that takes too long? | Everything opens after 5.5 s (4.6 to 6.4 s) and stays open until the shutdown circuit has been cycled |
| Voltage indicator, Ready to Move | On at 57 V (55.6 to 59.0), off at 53 V (50.8 to 55.2); flashing 1.0 Hz (0.86 to 1.19) |
| Shutdown | Both isolation relays open in 12 ms, 60 V after 3.4 s (20 mF, 330 ohm) |
| CAN | 250 kbit/s, not more, through a repeater: no wrong bit and no lock-up in simulation at every corner of the parts (`calc/can_sim.py`); at 500 kbit/s bits get lost |

## Resistors outside the board

The controller's capacitance is not published. Measure it at the first precharge (`docs/bench_test.md`, last step), then choose:

| Capacitance | Precharge (J7) | Time | Peak | Energy per precharge | Output shorted, until time limit | Discharge (stud to J6 pin 3) | Time to 60 V | Steady at 100.8 V |
|---|---|---|---|---|---|---|---|---|
| **20 mF** (fit this first) | **47 ohm, 100 W** | 2.6 s (3.3 with +20 % C) | 2.1 A, 216 W | 102 J | up to 1390 J | **330 ohm, 100 W** | 3.4 s (4.3) | 31 W |
| 5 mF | 100 ohm, 50 W or more | 1.4 s (1.8) | 1.0 A, 102 W | 25 J | up to 650 J | 470 ohm, 50 W or more | 1.2 s (1.6) | 22 W |

Not the 100 and 470 ohm of the specification with 20 mF: precharge would hit the time limit, discharge would take 4.9 s, 6.2 s with tolerances. Aluminium housed wirewound types (TE HSC100 or Arcol HS100) on a metal plate; the HSC100 may take 4.3 times its power for 6 s, here it is 2.2 times. Not 47 with 470 ohm: a discharge relay that sticks closed would then go unnoticed.

## Connectors

`docs/connectors.md` has every pin. High voltage plugs are Molex Mini-Fit Jr, 12 V plugs Micro-Fit 3.0: they do not fit each other. Every high voltage plug has its own number of contacts.

## Before use

1. **JP1.** The chosen relays, GV200MA-1, have no auxiliary contacts: close JP1, and a welded plus relay is **not** found. The next start then puts about 2900 A through the minus relay. Better: relays with a normally closed auxiliary contact (by GIGAVAC's number system GV200MAC-1, availability not checked), wired in series to J2 pins 5 and 6, JP1 open.
2. **JP2** stays open: the vehicle controller releases the key. Close it only for the bench.
3. **JP3, JP4**, the two CAN terminators, come closed.
4. Wires from the studs to J5, J6 pins 1, 2 and 4: **150 mm at most**. The fuses on the board only protect what comes after them. Longer wires need a fuse at the stud.
5. The discharge resistor goes directly on the vehicle plus stud. The path has no fuse, as the rules demand.
6. Conformal coating on both faces, plugs masked. Four M4 screws; metal ones are allowed, the copper keeps 5 mm from a 9 mm washer.

## Folder

`hardware/` generators, `manufacturing/` what a board maker needs, `calc/` calculation and simulations, `docs/` connectors, single faults, bench test, schematic, isolation picture. Fuses F1 to F4, relays and plugs are soldered by hand (`manufacturing/hand_solder.csv`); the fuses are not at LCSC (Digi-Key, Mouser, RS). About 114 USD a board at 5 pieces with assembly, without the four fuses (estimate).

Build: `product_studio.py studio.toml --run all`.

## Open points

- **The turning motor keeps the vehicle side alive.** At 0.026 V per rpm the ME1616 makes about 120 V at 4600 rpm. If the shutdown circuit opens at speed, the voltage only falls below 60 V when the motor is under about 2300 rpm; no resistor changes that. The 5 s rule can fail at speed. This is for the car, not for this board: limit the speed, or show the scrutineer.
- **Service disconnect.** Discharge must work with the MSD pulled (EV.5.6.3), so the MSD must sit on the pack side of the relays, not between this board and the controller.
- 12 V: a GV200MA needs 8.5 V to pull in and about 0.8 V is lost on this board at 3.6 A, so J1 needs 9.3 V or more while a coil pulls in.
- Heat: with 60 C air the board calculates to 91 C at the voltage indicator, and the air around K3 comes close to the 70 C Omron allows. Measure in the closed container.
- Fuse hole size (2.0 mm) is ours: Eaton's drawing gives the pins, not the holes. Try one fuse in the first board.
- JLCPCB: check the rotation of TO-252, SOT-223, TSOT-23-6 and HTSSOP-14 in its viewer; TO-252 parts may need a 0.84 mm shift.
- The Sevcon's key input was read from the manual (7 A contact rating, 1 A for its logic), its inrush was not measured. F3 is 6 A.
