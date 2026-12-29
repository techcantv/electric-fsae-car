# What is whose

Our own work (the car, the boards, the scripts, the firmware in `fw/src` and `fw/test`, the documents) is under Apache 2.0, see `LICENSE`.

Not ours, under their own licences:

| What | Where | Licence |
|---|---|---|
| CMSIS core (Arm), CMSIS device files for STM32G4 (ST) | `electronics/vehicle_controller/fw/third_party/cmsis_*` | Apache 2.0 |
| TinyUSB | `electronics/vehicle_controller/fw/third_party/tinyusb` | MIT |
| FatFs (ChaN) | `electronics/vehicle_controller/fw/third_party/fatfs` | FatFs licence (BSD style) |
| Symbols, footprints and 3-D bodies from the KiCad libraries, inside the board files and board STEP files | `electronics/*/hardware`, `electronics/*/3d` | CC-BY-SA 4.0 with KiCad's exception for use in designs |

Left out on purpose, because they belong to others: the Formula SAE rules (free at https://www.fsaeonline.com), datasheets, and the makers' own drawings and CAD files. `research/` and the board documents name the sources.
The bought parts in the 3-D models (motor, controller, dampers, wheels, hubs and so on) are simplified bodies we drew from published dimensions. They are not the makers' models: get those from the maker before you machine a part that touches one.

Formula SAE is a trademark of SAE International. This project is not connected with or approved by SAE. Other brand names belong to their owners and are used only to name parts.
