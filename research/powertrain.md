# Electric powertrain and driveline research

Read date for every source: **28 Dec 2026**. Prices are USD unless marked. Nobody was contacted and nothing was bought.

Evidence marks used in every table:
- **[D]** read directly from the maker's document, CAD file or seller page.
- **[S]** seen only as a search-engine extract of the page. The site refused automated reading, so open the page before ordering.
- **EST** my estimate. **CALC** calculated here. **NOT FOUND** searched, not found.

Rules quoted: `rules_pdf/FSAE_Rules_2027_V1.pdf` (1 Sept 2026). Files I downloaded are in `the makers' own files (not in this repo)/` (emrax, motenergy, sevcon, bms_imd, relays, enepaq, drexler, rcv).

## 0. Choice in one page

| Item | Choice | Why |
|---|---|---|
| Motor + controller | **Motenergy ME1616 + Sevcon Gen4 Size 6 (634A85203)**, sold as one bench-tested system by Electric Motorsport, SKU DSME1616 | The only pair found that is sold together, programmed and tested, to anyone, below 120 V, with public drawings |
| Pack | **24s14p Molicel P45B, 86.4 V nominal, 100.8 V max, 63 Ah, 5.44 kWh**, 4 identical 6s14p modules, 48 Enepaq 1s7p bricks | Fits the 6 MJ and 12 kg module limits and leaves 15 V below the seller's 116 V controller limit |
| BMS | **Orion BMS 2, 96-cell "-S" version** + Thermistor Expansion Module | It has 4 cell connectors isolated from each other, one per module, as EV.8.3.2 needs |
| Insulation monitor | **Bender IR155-3204** while stock lasts, else **iso175C-42-SB (B91068204)** or **iso165C-1 (B91068176)** | All three are on the FSAE approved list |
| Relays, fuse, MSD | 2 x GIGAVAC GV200MA-1, Bussmann FWA-300B, Amphenol MSD XL | DC rated, buyable singly |
| Charger | ThunderStruck TSM2500, 96 V version | CAN, 120/240 V input, built into the Orion software |
| Differential | **Taylor Race MK4 (Quaife ATB)**, second choice Drexler V2 | Complete with bearings, sprocket flange and tripod housings |
| Axles and rear hubs | **RCV** hollow shafts and rear hub with integral tripod housing | In stock, sold to anyone, full STEP files |
| Final drive | ANSI 50 / 530 chain, **14:48 (3.43)** on 10 inch tyres, **14:54 (3.86)** on 13 inch | Limits motor speed for the back-EMF reason in section 1.4 |

Expected result (CALC): about **37 kW at the shaft for short bursts, 13-20 kW continuous**, 75 m in about 5.5-5.8 s, 0-100 km/h in about 7 s, at 330 kg with driver. That is lively but not a competitive FSAE EV (those use up to 80 kW). More power means 300-400 V and roughly two to three times the drive cost.

### Things the design must respect
1. **The Sevcon controller has no isolated low-voltage side.** Its logic runs from the traction battery through the key input, and every input, the encoder and the CAN ground are referenced to B- (manual p. 3-6, 3-7, 3-15). For the rules it is entirely a Tractive System part. Every signal needs isolation: isolated CAN, relay contacts for the key line, no direct pedal wiring. See section 4.
2. **Back-EMF.** With the maker's 0.026 V/rpm, the motor makes 116 V at 4460 rpm, 120 V at 4615 rpm and 132 V (controller overvoltage limit) at 5077 rpm. If the relays open while the motor spins faster than about 4600 rpm, it can overcharge the controller. Limit speed to **4600 rpm** in software and choose the gear ratio for that.
3. **Coolant.** The motor sheet asks for 50/50 glycol, but rule T.5.4.2 allows only plain water or oil. Use plain water and drain it before frost.
4. **Module temperature sensors are not standard thermistors**, so the Orion BMS cannot read them (section 2.3).
5. **No reverse** (EV.3.1.1) and **no regeneration below 5 km/h** (EV.3.3.3). The kit normally ships with a forward/reverse switch: order it without.

## 1. Motor and controller

### 1.1 Comparison

| Pair | Battery V | Peak / continuous power | Peak / continuous torque | Peak phase A | Mass (motor) | Cooling | Price | Verdict |
|---|---|---|---|---|---|---|---|---|
| **ME1616 + Gen4 Size 6** | 48-120 | 48-49 / 17 kW [D sheets] (seller page says 55 / 20) | 120 / 45 Nm | 600-660 motor, **550 controller** | 24 kg | Water 6 l/min | **$3,225** motor + controller + harness [D] | **Chosen** |
| ME1507/ME1905 + Gen4 Size 6 | 48-120 | 47 / 18 kW | 134 / 44 Nm | 550 | 21.4 kg (family sheet) | Air | $1,150 motor [D] | Same electrics, but air cooled. Fallback |
| EMRAX 188 LV | up to 160 for full power | 60 / 23-33 kW | 100 / 34-48 Nm | 900 | 7.1-7.9 kg | Air, liquid or both | NOT FOUND | At 86 V and 550 A it is speed and torque limited |
| EMRAX 208 LV | 170 for full power | 86 / 33-52 kW | 150 / 53-83 Nm | 1000 | 9.4-10.3 kg | Same | NOT FOUND | With 550 A gives about 82 Nm (CALC). 14 kg lighter, no kit at this voltage |
| EMRAX 228 LV / MV | 250 / 630 for full power | 124 / 48-75 kW | 220 / 83-130 Nm | 920 / 360 | 12.9-13.5 kg | Same | $4,600 or GBP 3,909 new on eBay [S] | Best FSAE motor, needs 300-600 V |
| Zero Z-Force 75-7 / 75-10 + Gen4 Size 6 | about 102-116 | 75-10 in SR: 64 kW, 166 Nm at bike level [S] | see left | 550-775 | NOT FOUND | Air | Used only: 75-7 about $600-800, controller $400-650 [S] | Cheap and strong, but used, no drawing found, controller needs a matching file |
| QS180 90H + Fardriver | 72-96 | "8-9 kW" rated, "20 kW max" version [S] | NOT FOUND | NOT FOUND | NOT FOUND | Air | about $2,076-2,368 kit [S] | Too weak, thin documents |
| EMRAX 208/228 + Cascadia PM100DX | about 300-400 | up to the 80 kW rule limit | - | - | - | Liquid | PM100DX $6,240 (EV West, now factory order only), $7,600 (Stealth EV, out of stock) [S] | Proven class in FSAE. Choose if more power is wanted later |
| EMRAX + Bamocar D3-400 | up to 400 | same class | - | - | - | Liquid | about EUR 3,000 (old), used EUR 1,490 [S] | Same remark |

EMRAX warning: its Aug 2026 datasheets say the current 188/208/228 models "will gradually be out of production" as it moves to new motors [D]. EMRAX sells by quote.

Sources: EMRAX datasheets v1.7 https://emrax.com/wp-content/uploads/2026/08/EMRAX_208_datasheet_v1.7.pdf (also 188 and 228), eBay https://www.ebay.co.uk/itm/356224951542, Cascadia https://evwest.com/controller-cascadia-rinehart-pm100dxdz-100kw-ac-motor-controller and https://stealthev.com/product/rinehart-pm100dx/, Zero https://zerologs.bike/bikes/sr/guide and https://endless-sphere.com/sphere/threads/zero-75-7-spm-motor-600-us.122622, QS https://e-smartway.com/products/qsmotor-180-8000w-72v-90h-encoder-mid-drive-motor-conversion-kit-with-fardriver-nd721200-controller.

**Proof the chosen pair works together:** Electric Motorsport sells it as "ME1616 Liquid-Cooled Motor Drive System, 72V to 96V, 550A", states it is fully assembled and bench tested, and offers the same controller at 48, 72, 84 and 96 V settings [D] https://electricmotorsport.com/me1616-liquid-cooled-motor-drive-system.html. A published FSAE team using this exact pair: NOT FOUND.

### 1.2 ME1616 dimensions (maker drawing, `vendor_cad/motenergy/me1616-mechanical-drawing.pdf`) [D]

| Feature | Value (mm) |
|---|---|
| Body diameter / largest dimension to coolant block | 256 / 135 from shaft centre to the coolant block face, fittings extend beyond |
| Body length | 172, and 178 including the front boss |
| Mounting face | **4 x 5/16-18 UNC, 19 deep, on a 149.2 bolt circle** (NEMA 143TC pattern) |
| Locating register | diameter **114.3** (+0 / -0.05), 3.2 high |
| Shaft | diameter **22.23** (+0 / -0.02) = 7/8 inch, 42.6 long |
| Keyway | 4.78 wide (3/16 inch), 36 long, 19.58 from key seat to far side |
| Shaft end thread | 7/16-20 UNF-2B, 30 deep |
| Coolant ports | two, 55 apart, 33 from the rear face, marked diameters 18 and 22 |
| Phase leads | 3 x 2 AWG orange, 510 long, lugs with 8.2 hole |
| Sensor plug | Metri-Pack 150 8-way 12047937, terminals 12084200, 300 lead |

Note: ThunderStruck's page says 1/4 inch key. The maker drawing says 4.78 mm. Measure before buying the sprocket. A STEP file: NOT FOUND, so model it from the drawing.

Electrical data [D]: 5 pole pairs, 0.0027 ohm phase resistance, 62-110 uH, 0.22 Nm/A, 0.026 V/rpm, sine/cosine 5 V encoder, KTY84-130 temperature sensor, rotor inertia 0.00911 kg m2, 6 l/min coolant at 5 psi (7 psi max), IP65. Peak 48 kW at 600 A and 29 kW at 350 A with 100 V supply. Sources: `me1616-data-sheet.pdf`, https://www.e-kart.fr/images/stories/technique/motenergy/ME1507-Motor-Data-2018.pdf.

Conflicts between sources: weight 21.4 / 24 / 25 kg, maximum speed 6000 (ThunderStruck) / 8000 rpm (maker), continuous power 13 / 17 / 20 kW. The seller's 100 V chart shows about 2950 rpm no-load at 100 V, while a 2021 factory test shows 2996 rpm at 71.6 V, which agrees with 0.026 V/rpm. Measure the voltage constant on the bench before setting the speed limit.

### 1.3 Sevcon Gen4 Size 6 (manual Rev 3.4 in `vendor_cad/sevcon/`) [D]

| Item | Value |
|---|---|
| Part | 634A85203 (also sold as "G8055") |
| Voltage | 72/80 V class. Working limits 39.1-120 V on the latest firmware, overvoltage 132 V. ThunderStruck lists 36-116 V |
| Current | 550 A rms for 2 min, 210-220 A for 1 h with a 0.2 C/W heatsink. ThunderStruck lists 660 A for 10 s |
| Size, mass | 305 x 170 x 86 mm, 4.6 kg |
| Mounting | 4 holes diameter 7.0 on 290 x 155 mm |
| Power terminals | M8: M1, B-, M2, + and M3 in a row at 33 mm pitch, B+ is the fuse post |
| On-board fuse | 500 A, DIN 43560/1, Sevcon 858/32043 |
| Interface | CANopen (DS301, DS401, DSP402), sine/cosine, KTY input, IP66 |
| Battery cable | 70 mm2 or 2/0 AWG for 350 A |
| Price | $1,200, in stock at ThunderStruck (needs programming, from $100). $1,295 inside the kit |

ThunderStruck page: https://www.thunderstruck-ev.com/sevcon-g8055.html. Its 187 x 165 x 71 mm size matches a smaller controller, so use the manual's drawing.

### 1.4 Performance and gear ratio (CALC)
Assumptions: 330 kg with driver, cells at 60 % charge, pack resistance 31 mohm, power factor 0.85, motor efficiency 0.92, chain 0.95.

| Motor : wheel | Loaded tyre radius (mm) | Speed at 4600 rpm | 75 m | 0-100 km/h |
|---|---|---|---|---|
| **14 : 48** | 203 (10 inch wheel) | 103 km/h | 5.5 s | 6.7 s |
| 14 : 52 | 225 | 105 km/h | 5.5 s | 6.8 s |
| **14 : 54** | 255 (13 inch wheel) | 115 km/h | 5.8 s | 7.2 s |

This is a simple model with constant power above base speed. Treat times as plus or minus 10 %. At full current the pack sags to about 75 V and gives about 560 A, so set the controller battery limit to 500 A and confirm on a dyno.

## 2. Battery

### 2.1 Pack

| Property | Value |
|---|---|
| Cell | Molicel INR-21700-P45B: 4.5 Ah, 3.6 V, 2.5-4.2 V, 45 A (80 C cut-off), 13.5 A max charge, 15 mohm DC, 70 g max, -40 to 60 C discharge, 0 to 60 C charge [D] |
| Layout | 24s14p, 336 cells, 4 modules of 6s14p |
| Voltage | 60 min by cell sheet (set the BMS cut-off at 2.8 V/cell = 67 V), **86.4 nominal, 100.8 max** |
| Capacity and energy | 63 Ah, **5.44 kWh** |
| Current | 630 A at the cell limit. Plan 500 A for 10 s, about 130-180 A average (EST) |
| Mass | cells 23.5 kg max. Bricks about 26 kg (EST), pack with box 38-42 kg (EST) |

Check per module (EV.5.1.1): 25.2 V (limit 120 V), 25.2 V x 63 Ah = **5.72 MJ** (limit 6 MJ), about 6.5 kg of bricks (limit 12 kg). All pass.

Why not 28s12p for 100.8 V nominal: same cell count and about 4 kW more, but 117.6 V when full, over the 116 V the seller lists and only 2.4 V under the manual's 120 V.

### 2.2 Bricks to buy

| Option | Data | Price and availability |
|---|---|---|
| **Enepaq 1s7p Molicel P45B**, 48 needed + 2 spare | Range is 1s1p to 1s10p, screw-together, two fuses per cell, optional built-in temperature sensor. 1s10p is 230 +/-0.6 mm long and 777 g [S]. 1s7p: length about 162 mm, mass about 0.54 kg (EST by scaling) | P45B price **NOT FOUND**, quote only. Comparable 1s7p VTC6 brick: $129.64 on DigiKey, ships in about 60 days [S]. **EST $150 each** |
| Enepaq 1s7p VTC6 | 21 Ah. Needs 21p, 72 bricks, for the same energy | about $9,300 |
| Energus 18650 bricks (Li8P25RT) | Same idea. Datasheet saved in `vendor_cad/enepaq/` | Price NOT FOUND, site down for me |
| Canadian custom builder, Spider Battery Systems | P45B packs 7s to 24s, made in Canada, $100 CAD deposit [D] https://www.spiderbatterysystems.ca/product/custom-molicel-p45b-battery | Could weld 6s14p modules and avoids importing. Per-cell fusing, flame rating and sensor position must be specified. Not confirmed |

Links: https://enepaq.com/product/molicel-p45b-21700-li-ion-battery-module/ , https://enepaq.com/wp-content/uploads/2025/02/Datasheet_with_P45B_Rev_J.pdf , https://www.digikey.com/en/products/detail/enepaq/Li1x7p-VTC6-Battery-Pack/21665759 , cell sheet https://www.molicel.com/wp-content/uploads/INR21700P45B_1.2_Product-Data-Sheet-of-INR-21700-P45B-80109.pdf.

**Fuse rule (EV.7.6.5):** the pack fuse must be at most one third of the summed cell links. The P42A sheet lists 490 A for 1s7p, about 70 A per cell [S]. 14 x 70 / 3 = **326 A, so a 300 A pack fuse is allowed**. The P45B value was NOT FOUND: check it in Rev J. If it is only 45 A per cell, the limit falls to 210 A.

### 2.3 Temperature sensing
- Rule EV.8.5: at least 20 % of cells, measured at the negative terminal or within 10 mm of the weld, limit 60 C.
- The built-in brick sensor is a special voltage shunt that reports the hottest point, 1.30-2.44 V with a pull-up of about 680 ohm (read in the Energus sheet; the Enepaq text describes the same scheme). Orion needs **10 kohm NTC, B 3380** [D]. They are not compatible.
- Choice: one insulated 10 kohm NTC per brick on the negative busbar between two cells. 48 sensors x 2 cells = 96 of 336 = **28.6 %**, read by one Orion Thermistor Expansion Module (80 inputs). The sensor insulation must stand the pack voltage because Orion's thermistor inputs are not isolated.
- Alternative: our own isolated board that reads the brick sensors and reports on CAN. This covers every cell but needs design and test.

### 2.4 Shipping to Canada
- Loose bricks are UN3480, Class 9. Canada forbids them as cargo on passenger aircraft (Special Provision 149) [S] https://tc.canada.ca/sites/default/files/2025-07/SA-020-EN-2025-P-transporting-batteries.pdf.
- Air freight is cargo aircraft only at 30 % charge or less. The seller must hold a UN38.3 test summary. A 1s7p brick is 113 Wh, over the 100 Wh small-battery limit, so it ships as fully regulated goods. A 1s6p brick is 97 Wh.
- Ask the seller to be shipper of record. Freight cost: NOT FOUND, not in the total.

## 3. Battery management, safety and charging parts

### 3.1 BMS

| Part | Code | Price | Note |
|---|---|---|---|
| Orion BMS 2, 96 cell, **-S** | order as "96-S": groups 1, 2, 4, 5, 7, 8, 10, 11 | $1,225 list for 96 cell [D]. -S price not stated | 6 cells in groups 1, 4, 7 and 10. Four connectors with 2.5 kV between them. Minimum 4 cells and 11 V per group: 6 cells pass above 1.84 V/cell |
| Cell harness | one per connector. 36-cell gold version CWH366G is $64.50 [S] | EST $50 x 4 | Must be the gold-contact type |
| Main harness | CWHMIO3 | EST $50 | |
| Current sensor harness | CWHCUR8 | from $19 [S] | |
| Current sensor | Orion +/-800 A dual range | from $48 [S] | |
| CANdapter | USB programming tool | $89 [S] | |
| Thermistor Expansion Module | 80 inputs, CAN | $257 [S] | Ground note: NTC inputs are GLV referenced |
| Thermistor harness, 20 lead | CWHTHEX202 x 3 | $28 each [S] | |

A standard 24 or 36 cell Orion is **not** enough: all its taps share one connector, so there is no isolation at the module boundaries, and pulling a maintenance plug could drive current through the BMS (wiring manual, "Safety Disconnects and Fuse Position"). The 96-S comes in the large 15.52 x 6.72 x 2.37 inch case, 4.8 lb. Voltage-tap fuses are also needed at the cell end (EV.8.4.3).
Sources: https://www.orionbms.com/products/orion-bms-standard/ , `orionbms2_purchasing_guide.pdf`, https://amprevolt.com/collections/battery-management-systems , https://evolveelectrics.com/pages/orion-bms-product-catalog.

### 3.2 Insulation monitor
Approved: IR155-3203, IR155-3204, iso165C-1, iso175. **Not** approved: iso165C, Sendyne SIM100, Orion's own detector [D] https://www.fsaeonline.com/cdsweb/rqa/ViewFAQ.aspx?faqnum=329.

| Model | Part number | Price | Note |
|---|---|---|---|
| **IR155-3204** | B91068139V4 in one listing, B91069134V4 in others: check | $328.64 AI Electrical, $599-998 Radwell [S] | Discontinued by Bender, so buy early or use the next row |
| iso175C-42-SB | B91068204 | NOT FOUND | 500 kBaud Bender CAN, factory trip 100 kohm, hardware output OKHS on pin 8 [D] |
| iso165C-1 | B91068176 | NOT FOUND | 0-600 V, 12 V supply, hardware Error and Warning outputs, factory Error 400 kohm [D] |

Trip level needed: 500 ohm/V x 100.8 V = 50.4 kohm or higher, so a 100 kohm setting passes.

### 3.3 Relays, fuse, disconnects, wiring

| Part | Exact part | Rating | Price | Status |
|---|---|---|---|---|
| Isolation relays, 2 | Sensata GIGAVAC **GV200MA-1** | 12-800 V DC, 350 A with 2/0 cable, M8 studs, 12/24 V coil, 1.7 W hold, 3.6 A pull-in for 75 ms, 0.38 kg [D] | $172 each, 4 in stock [D] https://dc-components.com/product/gigavac-gv200ma-1-dc-contactor/ | EU seller. The version with an auxiliary contact is useful for weld detection |
| Precharge relay + resistor | Mechanical relay, 12 V coil, 5 A at 150 V DC or more. 100 ohm 50 W wirewound | Rule EV.5.6.5 needs a mechanical relay | EST $40 | **Relay part NOT CHOSEN**. Controller capacitance NOT FOUND: measure it, then size for 90 % in 1-3 s |
| Discharge resistor + normally closed relay | 470 ohm, 50 W | 21.6 W at 100.8 V, continuous | EST $40 | Confirm after measuring capacitance |
| Pack fuse | Eaton Bussmann **FWA-300B** | 150 V DC, 20 kA at 150 V DC, 100 kA at 80 V DC [S] | $163.69-205 | Pack short-circuit about 4-8 kA (CALC from 15 mohm DC and 7 mohm AC cell impedance), so it can break it. Check 560 A for 10 s on the curve |
| Service disconnect plug | Amphenol **MSDXLM000**, no fuse | 1500 V. 350 A by catalogue, 300 A by TTI. Internal interlock contact [S] | NOT FOUND, EST $100. Fused MSDXLM350 is $143-188 | |
| Service disconnect base | Amphenol **MSDXLF000F** | front mount | $97.07, 46 in stock at Mouser [S] | |
| Maintenance plugs, 3 | Tool-less, locking, insulated, 300 A or more | EV.5.3 | EST $80 each | **NOT CHOSEN** |
| Pack-to-controller connection | Needs 300 A or more, with interlock | EV.7.4.4, EV.7.6.2 | EST $200 | **NOT CHOSEN**. SurLok Plus 50 mm2 (SLPPB50BSO0EH, $29) is only 200 A, below the 300 A fuse. Use a 300 A class connector or bolted joints in an interlocked box |
| Cable | 70 mm2 orange shielded, HUBER+SUHNER RADOX 155S 84100298 | 150 C, 1/1.5 kV | Price NOT FOUND, EST $28/ft. The 50 mm2 is $21/ft [S] | https://bigorangecable.com/products/70mm-radox-cable |
| DC-DC, optional | Mean Well **SD-500H-12** | 72-144 V in, isolated 12 V 40 A | $199.10 [S] https://www.trcelectronics.com/products/mean-well-sd-500h-12 | Stops below 3.0 V/cell. The rules require the 12 V system to work without the pack, so a 12 V battery is needed anyway |

Barriers: UL 94 V-0 or Nomex type sheet rated 90 C between and on top of modules (EV.5.2.3), a barrier around relays and fuse (EV.5.4.4), and 20 mm spacing between Tractive System and 12 V parts, or a barrier (EV.7.5.5, 100-200 V band).

Lights: rule EV.6 now names a green/red **Tractive System Status Indicator** and two amber **Ready to Move lights** (hard-wired, flashing 0.66-1.33 Hz at 60 V or more). It no longer describes one old-style TSAL. A lamp that is on at 60 V or more is also required on the pack.

### 3.4 Charger
**ThunderStruck TSM2500, 96 V nominal version**, $555, in stock [D] https://www.thunderstruck-ev.com/tsm2500-charger-only.html

| Supply | Output for this pack | Full charge time (CALC) |
|---|---|---|
| 120 V, under 15 A | 1.5 kW, 12.5 A | about 4.5 h |
| 240 V | 3 kW, 12.5 A below 80 V, 20 A to 85 V, 25 A above | about 2.5 h |

- 90-260 V input, 11 x 9 x 3.5 inch, 11 lb, IP66, CAN at 250 kbit/s.
- Orion's software has this charger built in, but Orion requires a **second, independent shut-off** [S]. Our charging shutdown circuit (EV.9.3) does that with an AC contactor driven by the BMS, the insulation monitor and the stop button.
- Set the limit to 100.8 V (4.20 V/cell), or 98.4 V (4.10 V/cell) for longer life. The maker's manual states more than 2 megohm between input and output terminals [D] (`vendor_cad/bms_imd/TSM2500_manual.pdf`). The word "galvanic" is not used, so confirm for EV.9.2.1.

## 4. Vehicle controller and signals

| Signal | From | To | How |
|---|---|---|---|
| Torque request | Two-sensor pedal -> vehicle controller (12 V side) | Sevcon CAN, pins 13/16 high, 2/24 termination | **Isolated CAN**, CANopen DSP402 torque mode. CAN ground on the Sevcon side joins B- |
| Key supply | B+ after the isolation relays | Sevcon pins 1, 6 and 10 | 7 A fuse rated 125 V DC or more, then a relay contact with isolated coil |
| Encoder, motor temperature | Motor plug | Sevcon | Treat as Tractive System wiring, keep in orange conduit. The screen goes to B-, not to chassis |
| Contactor outputs | Sevcon | not used | The shutdown circuit alone must drive the isolation relays (EV.8.1.2) |
| Current limit | Orion | Vehicle controller, then Sevcon | CAN, reduces torque only (EV.3.1.3) |

Ask Electric Motorsport for: 84 V setting, torque control by CAN, forward only, no regeneration below 5 km/h, 4600 rpm limit, 500 A battery limit, and the configuration file. **Whether the kit can be supplied with CAN torque control is not confirmed.** The listed options are throttle types only. If not, use an isolated 0-5 V output into pin 22 plus an isolated enable contact.

Pedal rules (T.4.2): two separate sensors with different slopes, 10 % disagreement for 100 ms stops power. Pressing the brake with more than 25 % pedal stops power until the pedal is under 5 % (EV.4.7).

BSPD (EV.8.7, must be non-programmable): trips when hard braking and 5 kW happen together for more than 0.5 s. 5 kW at 86.4 V is **58 A**.

| Sensor | Part | Price |
|---|---|---|
| Current | LEM **DHAB S/124**, two ranges +/-75 A and +/-500 A | $61.70, 10-week lead time [S] https://www.digikey.ca/en/products/detail/lem-usa-inc/DHAB-S-124/22117976 |
| Brake pressure, 2 | Lowdoller 899-series 8991500, 0-1500 psi, 0.5-4.5 V, 1/8 NPT | $64.07 [S] https://www.jegs.com/i/lowdoller-motorsports-457-8991500-8991500-899-series-pressure-sensor-0-1500-psi |

58 A sits inside the 75 A range, but that channel saturates above 75 A. The open/short detection must not mistake saturation for a fault, or the circuit should use the 500 A channel.

## 5. Cooling
- One water loop: tank, pump, controller plate, motor, radiator. Heat about 1.5-2 kW average (EST).
- Bought from the kit options [D]: pump $250, radiator with fan $225, liquid plate for the Size 6 controller $250. Their dimensions: NOT FOUND, so measure on arrival or ask.
- Cheaper pump: Bosch 0392023004, $44-171 [S]. Its flow figure was NOT FOUND, so check against 6 l/min.
- **Plain water only** (T.5.4.2). Hoses follow the motor fittings (18/22 mm). A catch can on the vent is required (T.5.6).
- The battery uses air through sealed, filtered ducts (EST). Cells make about 6.4 kW of heat at 500 A and about 0.6 kW at 150 A (CALC from 15 mohm), so 500 A is for bursts only.

## 6. Driveline

### 6.1 Differential

| | **Taylor Race MK4** | Drexler V2 | Drexler V2 adjustable |
|---|---|---|---|
| Type | Quaife ATB gears, Torsen type | Clutch plates | Same, preload adjustable from outside |
| Price | **$3,050** [S] | $4,156.25 [D] | $5,062.50 [D] |
| Included | Bearings, sprocket flange, tripod "tulips" or CV flanges [S] | Splined 7075 sprocket blank | Same, plus hook wrench |
| Sprocket mount | **6 x 3/8 inch on 5.5 inch (139.7 mm) circle**, or 8 x 10 mm on 133 mm [S] | Machine it yourself from the 7.25 lb blank | Same |
| Mounting dimensions | **NOT FOUND.** The page mentions installation drawings, but the site refused me | Bearing spacing 140, overall 215, bores 29, distance MD 85, 25 spline teeth [D] | Bearing seats 50 / 50, bores 35, spacing 140, overall 215, MD 64.35 [D] |
| Mass | MK2 is 8.9 lb with bearings and housings [S]. MK4 NOT FOUND | about 2.4-2.6 kg bare | same |
| Torque limit | NOT FOUND (MK3: 1220 Nm) | 1200 Nm | 1200 Nm |

Peak torque at the differential is only 390-440 Nm (CALC), so all are strong enough. MK4 wins on price and because it needs no spline cutting. If its drawing cannot be obtained, switch to the Drexler V2 adjustable, whose bearing sizes are known, with RCV inner housings at $399.99 each. Drexler V1 has 120 mm bearing spacing, V3 160 mm.
Sources: https://www.taylor-race.com/products/mk4-tre-quaife-atb-chain-drive-differential-for-fsae-and-firman-rfr-f1000 , https://autotech.com/i-30499381-drexler-fsae-differential-v1-v2-v3.html , https://autotech.com/i-30499382-drexler-adjustable-fsae-differential-v2-v3.html , https://www.drexler-automotive.com/en/products/m-diff-formula-student-v3.

### 6.2 Axles, tripods and rear hub
RCV sells to anyone. Every part below showed "in stock" [D]. STEP files are in `vendor_cad/rcv/`. Dimensions are measured from those files.

| Part | RCV no. | Price each | Measured data |
|---|---|---|---|
| Hollow axle shaft, 11 to 23 inch | 2020-1100 to 2020-2300 (D5158, D5157, D5115, D5159, D5160...) | $299.99 | **20 teeth, 22.10 major / 20.19 minor**, body 20.32, bore 12.7. 17 inch = 431.8 mm, 0.70 kg. Cut to length and cut your own ring grooves |
| Lightened tripod | D4672-TA | $149.99 | 20-tooth bore, 25.5 mm rollers, 0.16 kg |
| **Rear hub with built-in tripod housing**, bearings, boot, 220 mm rotor | RT220WHA (hub D5580, rotor D5284) | $1,599.99 | **4 x 100 mm wheel bolt circle**, 3/8-24 studs, 63.5 mm (2.5 inch) bearing seats, flange diameter 117.35, 102 mm long, hub about 1.18 kg |
| Rear hub kit without bearings or rotor | D5580-HA | $899.99 | |
| Rear bearing kit, 2 per hub | FSAE-BP-R | $259.99 | 2.5 inch bore, 3.7175 inch cup |
| Inner housing for Drexler, short / medium / long | D4630 / D4824 / D4825 | $399.99 | 25 teeth, 27.56 major / 25.9 minor, 27.99 seal journal, shoulder-to-end 73.8 / 104.9 / 116.3 mm. Which length goes on which side: NOT FOUND |
| Boot, inner | 615-3 | $12 in 2020, current NOT FOUND, EST $30 | |
| Snap ring, 10 | 214-54 | $2.95 | |

Taylor Race equivalents [S]: 20-tooth GKN tripod 02002011, 22 mm major, 172 g, $79. 20-tooth halfshaft $215. Outer tulip stub 02004132 (Polaris 20-tooth) $235, or 02004131 (VW spline) $251.

**Mixing brands:** the Taylor tripod and RCV shaft are both 20 teeth and 22 mm, so they should fit, but no maker states it. Trial-fit one Taylor tripod on one RCV shaft before cutting. Otherwise use one brand from end to end.

Limits from RCV: 12 degrees maximum joint angle, and no centring device, so set the length with both tripods centred at ride height. Shaft length depends on the track and differential position: not yet known, probably 15 to 19 inch (EST).

RCV sources: https://rcvperformance.com/axle-parts/fsae/ and https://cdn.shopify.com/s/files/1/0368/1989/files/FSAE_Brochure.pdf (2020, old prices).

### 6.3 Chain and sprockets
- **ANSI 50 / 530 chain** (5/8 inch pitch) instead of 520, because finished 7/8 inch bore motor sprockets exist only for ANSI 50. A 520 chain would need the motor sprocket faced thinner.
- Motor sprocket: 50BS14 with 7/8 inch bore and 3/16 inch key. The 13-tooth 50BS13 7/8 is $41.90 [S] https://www.motion.com/products/sku/00169657. Electric Motorsport sells the same type from $39.34 [D] https://electricmotorsport.com/finished-bore-drive-sprocket.html. Hold it with a 7/16-20 bolt and thick washer in the shaft end, not only set screws.
- Rear sprocket: custom 530 aluminium, 48 or 54 teeth, 6 holes for 3/8 inch on 139.7 mm: from GBP 86.39, about one week [S] https://www.motorcycleraceparts.co.uk/530-pitch-custom-bespoke-rear-motorcycle-sprocket.
- Pitch diameters: 14T 71.3, 48T 242.7, 54T 273.0 mm. Outside diameters: 48T 252, 54T 282 mm.
- Chain pull at 120 Nm: **3.4 kN**. Key shear about 63 MPa (CALC), which is fine for steel.
- Tension: no maker solution found. Slot the four motor plate holes 15 mm and add two M8 jacking bolts, keeping the differential fixed so the axle angles do not change.
- Carriers: two machined 7075 plates to the differential bearing size, bolted to a welded frame box. **Not buyable. We design them after the drawing arrives.**
- Chain guard: **2.66 mm steel minimum, three times the chain width**, M6 critical fasteners, from sprocket to sprocket, with no gap over 3 mm (T.5.2). Finger guards on both sprockets.

## 7. Parts and total

| Group | Contents | USD |
|---|---|---|
| A Drive | Kit base 1,930, controller 1,295, pump 250, radiator and fan 225, liquid plate 250 | 3,950 |
| B Cells | 50 bricks at EST 150 | 7,500 |
| C BMS | Orion 96 1,225, harnesses 269 (mostly EST), sensor 48, CANdapter 89, thermistor module 257, its harnesses 84, 48 NTC EST 96 | 2,068 |
| D Safety, wiring, charging | IMD 329, relays 344, precharge and discharge EST 80, fuse + spare 327, MSD EST 197, current sensor 62, DC-DC 199, 12 V battery EST 150, charger 555, 20 ft cable EST 560, lugs, conduit and glands EST 200, HV connection EST 200, maintenance plugs EST 240, pack box and insulation EST 400, brake sensors 128, isolation and vehicle controller boards EST 300 | 4,271 |
| E Driveline | Differential 3,050, 2 shafts 600, 2 Taylor tripods 158, 2 RCV tripods 300, 2 rear hub/bearing/rotor kits 3,200, boots EST 60, rings 30, sprockets EST 157, chain EST 90, carriers EST 300, guard steel EST 40 | 7,984 |
| **Total** | before freight, dangerous-goods fees, duty and tax | **about 25,800** |

About **C$35,000** at 1.357 CAD/USD, the rate implied by one eBay.ca listing. About 45 % of the total is EST, and the cell price is the largest unknown. Rear rotors and bearings are included here: do not count them again in the brake or hub list.

## 8. Tractive System wiring list

Cable codes: P = 70 mm2 orange shielded. M = motor's own 2 AWG orange leads in orange conduit. S = small wire rated 125 V or more and 90 C, with its own fuse. I = interlock or 12 V wire.

| # | From | To | Cable | Protection and note |
|---|---|---|---|---|
| 1 | Module 1 + | Maintenance plug 1 | P or busbar | Modules in series 4-3-2-1, each plug separates both poles |
| 2 | Plugs 1, 2, 3 | Modules 2, 3, 4 | P or busbar | Locking hardware, no lock washers or Loctite (EV.7.4.3) |
| 3 | Pack + | FWA-300B pack fuse | busbar | Inside the pack, behind a barrier |
| 4 | Pack fuse | Relay IR+ | busbar | |
| 5 | IR+ | Service disconnect | P | |
| 6 | Service disconnect | Pack + outlet | P | Interlock contact goes in the shutdown circuit |
| 7 | Pack - | Current sensors (Orion and LEM), then IR- | P | Both sensors on one pole |
| 8 | IR- | Pack - outlet | P | |
| 9 | Across IR+ | Precharge relay + resistor | S | Fused. Relay coil fed by the shutdown circuit |
| 10 | Pack outlets | Controller B+ (through its 500 A fuse) and B- | P | A real event also puts the Energy Meter here |
| 11 | Controller M1, M2, M3 | Motor A, B, C | M | Controller within 500 mm of the motor. Order sets direction |
| 12 | Controller B+ to B- | Discharge resistor + normally closed relay | S, **no fuse** | On whenever the shutdown circuit is open |
| 13 | Controller B+ | 7 A DC fuse, isolated relay contact, controller pins 1, 6, 10 | S | Close after precharge |
| 14 | Motor sensor plug | Controller signal plug | Screened, in orange conduit | Screen to B- at the controller |
| 15 | Controller CAN 13/16 | Isolated CAN board | Screened pair | Tractive side ground = B- |
| 16 | Controller B+ and B- | Measuring points HV+ and HV- | S | 5 kohm in each lead, no fuse, red shrouded 4 mm jacks |
| 17 | Vehicle side of relays | Pack voltage lamp, Ready to Move light circuit | S | Hard-wired, on at 60 V, off below 50 V |
| 18 | Vehicle side of relays | IMD HV+ and HV- | S | Fused, chassis sense wires separate |
| 19 | Vehicle side of relays | DC-DC input | S | 10 A DC fuse in **both** poles |
| 20 | Each module, 7 taps (28 in all, 4 connectors) | Orion 96-S | 22 AWG | Fuse at the cell end of every tap |
| 21 | 48 NTC sensors | Thermistor module | S rated | Insulated beads |
| 22 | Charger + and - | Pack outlets | Orange | Connector live only when mated. AC contactor in the charging shutdown circuit |
| 23 | 12 V master switch, BMS, IMD, BSPD, inertia switch, brake over-travel, 3 stop buttons, interlocks, TS master switch | IR+, IR- and precharge coils | I | Series circuit carries the coil current itself. GV200 draws 3.6 A each at pull-in, so size contacts for about 8 A for 75 ms |

Taps for row 20: each module needs 7 wires (6 cells plus its own negative), so 28 wires in all, never shared across a module boundary.

## 9. Open items, most serious first
1. **Drawing for the Taylor MK4** (bearing size, spacing, offsets). Without it the carriers and rear frame cannot be fixed. The Drexler V2 adjustable is the fallback.
3. **CAN torque mode** from Electric Motorsport. Design the isolation board for both CAN and analogue until confirmed.
4. **300 A pack connector, maintenance plugs and precharge relay**: no part chosen.
5. Real motor voltage constant and controller capacitance: measure.
6. FWA-300B time curve at 560 A: not read (file blocked).
7. RCV rear hub is 4 x 100 mm with 2.5 inch bearings: the wheel and upright choices must match, or this hub is dropped.
8. Charger galvanic isolation wording and the price of the IMD successors.
