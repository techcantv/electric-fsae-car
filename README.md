# Electric Formula SAE style car

![The car](images/car.jpg)

> ## ⚠️ This is a design, not a proven car
> **Nobody has built it, measured it or driven it.** Every strength, speed and weight here is calculated.
> It can injure or kill through a crash, a fire or an electric shock. Before anyone drives it, a certified welder must make or inspect
> the welds, a qualified engineer must check the frame, suspension and brakes, and someone trained in high voltage must check the battery
> and wiring. Closed courses only.

A complete one-seat electric race car, designed by Claude (an AI) to the Formula SAE Rules 2027, electric class: frame, suspension, brakes, battery,
driveline, body, three circuit boards with firmware, a parts list with prices, and a build book.

**Video: https://youtu.be/yaxO2hHS370**

**Start with the [build book (PDF)](docs/Electric_FSAE_car_build_book_rev_A.pdf).**

| | Calculated |
|---|---|
| Weight without driver | 256 kg |
| Battery | 24s14p, 86 V nominal, 5.4 kWh |
| Peak power at the shaft | 27 to 35 kW |
| 0 to 50 km/h | about 3 s |
| Top speed | 83 to 116 km/h, depending on the motor controller's settings |
| Wheelbase, track front / rear | 1600 mm, 1200 / 1180 mm |
| Parts | about C$88,000 before tax; 37 % of that is our estimate |

## STEP files

**The whole car: [`manufacturing/step/whole_car.step`](manufacturing/step/whole_car.step)** (20 MB, 430 bodies). Click it, then "Download raw file". It opens in
FreeCAD, Fusion, SolidWorks, Onshape and so on.

| Files | What |
|---|---|
| [`whole_car.step`](manufacturing/step/whole_car.step) | everything in place, bought parts as simplified bodies |
| [`frame_welded_tubes.step`](manufacturing/step/frame_welded_tubes.step) | the frame, every tube notched, for a tube shop |
| [`manufacturing/step/`](manufacturing/step) | 61 more: one for every made part (uprights, arms, brackets, battery box, body panels) |
| `electronics/*/3d/*.step` | the three circuit boards with their parts: [shutdown](electronics/shutdown_board/3d), [tractive](electronics/tractive_board/3d), [vehicle controller](electronics/vehicle_controller/3d) |

Millimetres. x points to the driver's left, y rearward from the front axle, z up from the ground at ride height. Parts used on both sides
are drawn for one side: mirror them for the other. All files were read back in a second CAD kernel (Open CASCADE), with no invalid body.

| Exploded | Frame |
|---|---|
| ![Exploded view](images/exploded.jpg) | ![Frame](images/frame.jpg) |
| **Drive** | **Battery** |
| ![Drive](images/drive.jpg) | ![Battery](images/battery.jpg) |

## What's in here

| Folder | What |
|---|---|
| [`docs/`](docs) | the build book, its source, wiring diagrams |
| [`manufacturing/`](manufacturing) | STEP, DXF for laser cutting, drawings, tube cut list, full-size notch templates |
| [`bom/`](bom) | parts list with sellers and prices ([xlsx](bom/bom.xlsx)) |
| [`calc/`](calc) | geometry (`car.py`, which everything reads), suspension, loads, frame strength, clearances, rules check, performance |
| [`cad/`](cad) | the scripts that draw the car, and the model as text (`model_files/`) |
| [`electronics/`](electronics) | three KiCad 10 boards: Gerbers, assembly files, calculations, bench tests, reviews |
| [`electronics/vehicle_controller/fw/`](electronics/vehicle_controller/fw) | the firmware (C, STM32G473) and its tests |
| [`research/`](research) | notes on rules, parts and prices with their sources |

## The three boards

![The boards](images/boards.jpg)

| Board | Job |
|---|---|
| [Shutdown](electronics/shutdown_board) | cuts the battery on a brake, insulation or battery fault. No software |
| [Tractive](electronics/tractive_board) | in the battery box: precharge, discharge, high voltage lights, isolated signals |
| [Vehicle controller](electronics/vehicle_controller) | pedals, torque requests, buzzer, cooling, display, log |

They pass KiCad's design rule check and the simulations. None has been made. Each folder's README lists its open points.

## Run it yourself

```
cd calc && python3 rules_check.py      # 29 rule checks; also frame_fea.py, loads.py, perf.py, clear.py
cd cad  && CAD_OUT=out python3 body_cad.py      # writes the model as text
cd electronics/vehicle_controller && make -C fw test
```

Python needs numpy (matplotlib for the drawings, openpyxl for the parts list, build123d and ezdxf for the DXF files).
The model text was turned into STEP by the CAD tool in Claude, which isn't in this repo: if you change `car.py`, the text updates but the STEP files don't.
The boards' generator scripts need [Product Studio](https://product-studio.ca)'s library, which isn't here either. KiCad opens the boards without it.

## Before you spend money

- **Ask first:** a track or club (will they let it run?), your home insurer (may the battery be stored there?).
- **Still unknown:** the exact battery brick datasheet, the inner housings that join differential and shafts, the wheels' load rating, and whether the motor kit
  takes torque commands over CAN.
- **Measure the real hubs, differential and wheels before machining anything.**
- **Not calculated:** weld strength, bolt fatigue, crash forces on the body, vibration, motor and battery heat on a hot day.
- **The firmware gives no torque** until its CAN settings are checked against the real motor controller and a switch in the code is set.

The full lists are in the build book. Found a mistake? Please open an issue: that is why this is public.

## License

Apache 2.0 ([`LICENSE`](LICENSE)), as is, with no warranty. Third-party parts and what was left out: [`NOTICE.md`](NOTICE.md). Not connected with SAE International.
