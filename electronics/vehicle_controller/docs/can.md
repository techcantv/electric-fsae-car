# CAN: what to type into the other units

Nothing here works by itself. The Orion has no default messages (its maker says so: "Editing Custom CANBUS Messages"), and no Sevcon document we have lists the identifiers of its messages. The numbers below are ours; they live in one file, `fw/src/needs_confirmation.h`. Until every line of that file is checked and `VCU_CONFIRMED` is set to 1, the firmware gives no torque.

## CAN 1, 250 kbit/s (the TSM2500 charger speaks nothing else)

Orion BMS 2 utility, CANBUS Settings, Edit CANBUS Messages. Standard identifiers, transmit, two-byte fields **big endian**:

| ID | Speed | Byte 0-1 | 2-3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 0x6B0 | 48 ms | Pack Current, signed, 0.1 A, + = discharge | Pack Inst. Voltage, 0.1 V | Pack SOC, 0.5 % | Custom Flag #1 | Blank | Checksum |
| 0x6B1 | 48 ms | Pack DCL, 1 A | Pack CCL, 1 A | High Temperature, C, signed | Low Temperature | Blank | Checksum |
| 0x6B2 | 104 ms | Low Cell Voltage, 0.1 mV | High Cell Voltage, 0.1 mV | Blank | Blank | Blank | Checksum |

Custom Flag #1, bit 0x01 = Discharge Relay Enabled. Expected checksum: low byte of (identifier + 8 + bytes 0 to 6). That formula is an assumption drawn from Orion's thermistor module (sum of all bytes + 0x39 + length); if the console's "bad checksums" counts up, read Orion's help page and change `can_proto.c`, or set `CFG_BMS_CHECKSUM` to 0.
Charger: the BMS talks to it (0x18E54024); board V only listens to its answer 0x18EB2440 (TSM2500 protocol, confirmed).

## CAN 2, 250 kbit/s, to the Sevcon Gen4 through board T's isolator

What the Gen4 manual (Rev 3.4) confirms: CANopen DS301 and DS402; node ID and baud rate in 5900h; SYNC 80h (1005h); emergency 80h + node (1014h); heartbeat 1016h, 1017h; PDO identifiers and contents free (1400h.., 1600h.., 1800h.., 1A00h..); RPDO time-out 5902h, off by default; torque mode 2900h and 6060h; rated torque 6076h.
What is ours, by CiA 301 and CiA 402 custom, to be loaded into the controller or changed to match the kit:

| ID | From | Every | Contents, low byte first |
|---|---|---|---|
| 0x201 | board V | 10 ms, and at once when power goes off | 6040h controlword, 6071h target torque in 0.1 % of 6076h, 6080h maximum speed 4600 (32 bit) |
| 0x080 | board V | 10 ms | SYNC, empty |
| 0x70A | board V | 50 ms | heartbeat, 05 |
| 0x000 | board V | 1 s while the controller is silent | start node 1 |
| 0x181 | Sevcon | 10 ms | 6041h statusword, 606Ch speed (32 bit, rpm), 6077h torque |
| 0x281 | Sevcon | 20 ms | 5100h battery voltage and current (1/16 V, 1/16 A), heatsink C, motor C (4600h) |
| 0x081 | Sevcon | on a fault | emergency |

Set in the controller, because board V must not be the only guard: **RPDO time-out 5902h = 100 ms to zero torque**, heartbeat consumer on node 10, maximum speed 4600 rpm forwards, 0 reverse, regeneration 0 (at least below 5 km/h, EV.3.3.3), battery current 500 A.

Sequence of the controlword: 06, 07, 0F as the statusword answers; any stop sends 06 (bridge off, motor free). Board V never resets a controller fault by itself: switch the key off.
