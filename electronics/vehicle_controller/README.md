# FSAE EV vehicle controller and dash board (board V), rev A

Reads the pedals, the shutdown status, the wheels and the water; asks the motor controller for torque over CAN; drives the brake light, ready-to-drive sound, pump and fan; shows and logs. 12 V only, no high voltage. 120 x 100 mm, four layers, parts on one side. It cannot close the shutdown circuit and is not needed for it to open.

| | |
|---|---|
| Controller | STM32G473VET6, crystal, 20 ms watchdog |
| Input | 9 to 16 V, M4 studs, 26 A with everything on; reversed battery blocked, surges clamped at 29 V |
| Outputs | pump and fan 10 A each **with the board's bare back on the aluminium floor of its box** through a 2 mm soft pad (3 W/mK); without it 7 A and 8 A in a vented box at 40 C; brake light 1.5 A (also without software), buzzer 1 A, two spares 2 A: short-circuit proof, current measured, one blade fuse per branch |
| Inputs | two accelerator sensors each with its own supply, two brake pressures, ten status lines, four wheels, two water temperatures, start button |
| Networks | CAN 1 (battery, charger), CAN 2 (motor controller through board T), serial display, USB-C, microSD |

## Read next

- [docs/CONNECTORS.md](docs/CONNECTORS.md) pins and fuses, [docs/INTERFACE.md](docs/INTERFACE.md) wiring to boards S and T
- [docs/can.md](docs/can.md) what to type into the Orion BMS and the Sevcon
- [docs/theory.md](docs/theory.md) how it works, rule by rule
- [docs/CALCULATIONS.md](docs/CALCULATIONS.md) thresholds, timing and heat at worst case
- [docs/BENCH_TEST.md](docs/BENCH_TEST.md) first power-up and the rule tests

## Make it

```
make -C fw test       29 rule tests, the whole 1 ms tick against a stand-in chip, and the pin check, on this PC
make -C fw mutants    30 planted mistakes: the tests must catch each one
make -C fw            the program for the STM32G473 (arm-none-eabi-gcc)
make -C fw flash      over USB: hold BOOT, press RESET
```
Board files: `manufacturing/`. JLCPCB places the surface-mount parts. By hand: the two studs, the twelve Micro-Fit connectors and the four fuse holders (`manufacturing/hand_solder.csv`, all through-hole). Fuses (Littelfuse 297 series: 2 x 10 A, 7.5 A, 3 A) are bought apart.
At the order: 4 layers, 1 oz, 1.6 mm, vias filled and capped (61 sit in pads). In the placement preview compare pin 1 of every IC with the board, above all Q1, U4, U9 to U12, J16 and J17: nobody has checked the angle the factory uses for those packages.
Circuit: `hardware/sheets_*.py`, board: `hardware/gen_pcb.py` and `studio.toml`, all through Product Studio.

## Open before the car moves

1. `fw/src/needs_confirmation.h`: every CAN identifier and scale of the Sevcon, the Orion checksum, sensor values. The firmware gives no torque until `VCU_CONFIRMED` is 1.
2. Whether the kit can be ordered with torque control over CAN is not known. If not: `CFG_TORQUE_BY_CAN 0` uses the 0 to 5 V output, but then board V cannot see the motor's speed and the 4600 rpm limit is the Sevcon's alone.
3. The RPDO time-out (5902h) must be set in the Sevcon. Board V failing silent is only safe if the controller stops by itself.
4. Pedal end points: learn them on the car.
5. Nothing was built. Not measured: heat, interference from the motor controller, the sensor's behaviour with the 4.7 k pull resistor (its sheet gives no load limit).
6. Two brake pressure limits are our choice, the rules give none: 7 bar "brake on", 10 bar to start.
7. The box is not designed: aluminium, floor flat under the lower left quarter (fuses and switches), pad cut out round the through-hole pins, connectors not facing up (rain test).
8. Conformal coating after the bench test; the connectors are not sealed.
