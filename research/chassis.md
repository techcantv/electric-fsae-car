# Wheels, tyres, suspension, brakes, steering, pedals (FSAE EV car)

All pages were read on **28 Dec 2026** unless another date is given. Prices are USD unless marked. "EST" = our own estimate. "NOT FOUND" = searched, no source.
Vendor drawings and STEP files are saved in `the makers' own files (not in this repo)/` (rcv, keizer, tilton, wilwood, kaz, ohlins, oz, narrco, variohm_pg).
Dimensions marked **[STEP]** were measured from the maker's own STEP file, not read off a drawing.
Rule numbers are from Formula SAE Rules 2027 V1.0 (1 Sept 2026), `the rules PDFs from fsaeonline.com (not in this repo): text/FSAE_Rules_2027_V1.txt`.

Car mass used: 230-260 kg empty + 80 kg driver = **310-340 kg**.

---

## 0. The short answer

| System | Choice | Why |
|---|---|---|
| Tyre | Hoosier **43164**, 20.5x7.0-13, R20 | current FSAE list, sold through Hoosier Tire Canada |
| Wheel | Keizer 13" Slepen, 4x100, 0.5" drop centre, 1" outer + 6" "BC" inner half (13x7) | full drawings and CAD, in stock, room for a bought caliper |
| Hubs + bearings + discs | RCV **FW9HA** (front) and **RT9WHA** (rear) | the only complete FSAE hub sets found that anyone can add to a cart; the rear hub IS the outer tripod housing, so there is no hub spline to match |
| Uprights | **Nobody sells them.** Machine 4 from our own drawing | see section 3 |
| Calipers | Wilwood PS-1: 120-8373/8374 (1.12") front, 120-5453/5456 (1.00") rear | made for 6-9" discs, 0.15-0.20" thick: the RCV disc is 9.00" x 0.18" |
| Pedals | Tilton **72-618** (brake + throttle, underfoot) + **72-794** sensor linkage | the 72-618 is the Tilton 600 with exactly the two pedals an EV needs |
| Master cylinders | Tilton 76-625 (5/8") front, 76-750 (3/4") rear | only the 76-series fits the 72-618 |
| Rack | KAZ Technologies, $850 | price, drawing, CAD, U-joints and angle sensor all from one seller |
| Dampers | Ohlins TTX25 MkII FSAE, Essex 23.TTX25KIT, $2,860 for 4 | "2 In Stock: Ready to Ship" |
| Links | 5/8" x 0.058" 4130 tube, 5/16-24 Aurora rod ends inboard, 3/8" spherical bearings in weld cups outboard | all listed by Pegasus |

**Two things must be machined to join the bought parts:** the 4 uprights, and 4 wheel spacers of 10 mm (section 2.4). Everything else bolts together.

---

## 1. Tyres

### 1.1 Current Hoosier FSAE slicks
Source: https://www.hoosiertire.com/tires/circuit-racing (section "Approved Tire Sizes for FSAE").

| Item | Size | Compound | Tread | Section | OD | Rim range | Measured on | Weight |
|---|---|---|---|---|---|---|---|---|
| 43070 | 16.0x6.0-10 | R20 | 6.0" | 6.9" | 16.3" | 6-7" | 6" | 7 lb |
| 43075 | 16.0x7.5-10 | LCO, R20 | 7.3" | 8.4" | 16.2" | 6-8" | 8" | 8 lb |
| 41100 | 6.0/18.0-10 | LCO | 6.0" | 8.5" | 18.1" | 6-7" | 7" | 8 lb |
| 43100 | 18.0x6.0-10 | R20 | 6.2" | 8.1" | 18.1" | 6.5-7" | 6" | 9 lb |
| 43104 | 18.0x7.5-10 | R20 | 7.5" | 9.5" | 18.3" | 7-8" | 8" | 10 lb |
| **43164** | **20.5x7.0-13** | **R20** | 7.0" | 8.0" | 21.0" | **5.5-8"** | 6" | 11 lb |
| 44185 (wet) | 21.0x6.5-13 | W3 | 6.7" | 7.2" | 20.9" | 6-8" | 6" | 11 lb |

The old 13" part 43163 / R25B, which most student reports quote, is no longer on the list.
43164 is also sold in R60A (hard, for F2000). **Order must say R20** (same page, F2000 section: 43164 R60A, 12.4 lb).

### 1.2 Static spring rate, maker's figures (lb/in)
Same page. Zero preload.

| Tyre | Pressure | 200 lb | 300 lb | 400 lb |
|---|---|---|---|---|
| **43164 R20** | 14 psi | 736 | 767 | 835 |
| | 16 psi | 798 | 835 | 852 |
| | 18 psi | 842 | 905 | 976 |
| 43075 | 10 psi | 652 | 700 | 748 |
| | 12 psi | 724 | 774 | 824 |

736 lb/in = 129 N/mm. No 12 psi figure is published for the 13" tyre.

**Loaded radius:** maker's figure NOT FOUND. EST: free radius 266.7 mm (21.0" OD) minus 6.5 mm deflection at 85 kg = **260 mm static**. Rolling circumference 66.2" = 1,681 mm (published for 43164 in the F2000 table).

### 1.3 Grip and cornering stiffness
**NOT FOUND in public for 43164.** The force and moment data is in the FSAE Tire Test Consortium set, sold under licence (http://www.millikenresearch.com/fsaettc.html). The two theses that plot the 13" Hoosier refused automated reading (HTTP 403).

Usable stand-ins, clearly not this tyre:

| Quantity | Value | Source |
|---|---|---|
| Peak lateral friction, FSAE tyre on 10" rim, Magic Formula PDY1 | 1.65 at 600 N, falling with load (PDY2 = -0.147) | Apollo Vredestein / TU Delft, https://www.mdpi.com/2076-3417/9/24/5328 |
| Hoosier vs that tyre | about 5 % more lateral grip | same paper |
| Cornering stiffness at 600 N | about 310 N/deg, EST, computed from PKY1 = -85, PKY2 = 5, PKY4 = 1.79 | same paper |

**Use for design:** grip 1.5 for the tyre and brakes, 1.7 as the load case for strength (EST).
**Camber:** maker's advice for this tyre NOT FOUND. EST start: -2 deg front, -1.5 deg rear static, set from tyre temperatures.

### 1.4 Where to buy
| Seller | Price | Note |
|---|---|---|
| Hoosier Tire Canada, St. Catharines ON, 905-685-3184, www.hoosiertirecanada.com | NOT FOUND (phone order) | Hoosier tells Canadian FSAE buyers to use them |
| RS Racing, https://rsracing.com/rrslickbias.aspx | **$353.00** each | choice of R20 or R35B |

The 15 % FSAE discount is for teams; do not count on it.

### 1.5 Why 13" and not 10"
A 9" disc with a PS-1 caliper needs a circle of 2 x 138 = **276 mm**. The Keizer 13" barrel is 318 mm clear inside. A 10" rim (254 mm bead) cannot hold it, even with RCV's 220 mm disc (265 mm needed). So 10" wheels would force custom small discs and FSAE-only calipers.

---

## 2. Wheels

### 2.1 Options

| Wheel | Bolt pattern | Bore | Offset | Weight | Price | Load rating |
|---|---|---|---|---|---|---|
| **Keizer 13" Slepen** (3 piece) | 4x100 centre drawing exists; any pattern made to order | 56.0 mm (2.205") on drawing | choose the half widths | 8.6 lb (3.9 kg) + bolts, summed from drawings | $375 ea for 4, $325 for 8, "instock" | **NOT FOUND** |
| Keizer 13" Kosmo billet | to order | to order | same halves | NOT FOUND | $425 | NOT FOUND |
| **OZ cast aluminium 7x13 4H** W01668059_YLG | 4x100 | 50.0 +0.08 mm | ET 22 | 3.4 kg | **EUR 137**, minimum 4 | **785 N per wheel**, life 3 years / 2000 km |
| OZ cast magnesium 7x13 4H 2222138001_R487 | 4x100 | 50.0 +0.08 mm | ET 30 | 2.45 kg | EUR 350, minimum 4 | **785 N per wheel** |
| Braid Sturace FSAE 13" | any, to order | any | any | NOT FOUND | from $581 (Rennline), $587 (PMB) | "vehicles with 500 kg total weight" incl. driver |

Sources: https://keizerwheels.com/product/13-fsae-slepen/ , https://keizerwheels.com/product/kosmo-4-spoke-billet/ , https://ozracing.com/motorsport/formula-student/wheels and its linked section drawing PDFs, https://www.rennline.com/braid-sturace-fsae-sku-brd-sturacefsae , https://pmbperformance.com/products/braid-sturace-fsae-wheels (the last two refuse automated reading; figures come from search excerpts of those pages).

### 2.2 Warning about the OZ wheels
They are the cheapest and fit best on paper (the 50.0 mm bore matches the RCV rear hub's 49.96 mm pilot). But the OZ drawing says **max wheel load 785 N = 80 kg**. Our rear corners carry 82-90 kg standing still (EST, 53 % rear). **Do not use them unless OZ confirms in writing**, or unless the whole car with driver is under about 300 kg.

### 2.3 Keizer 13" build to order
- Centre: Slepen 0.5" drop, 4x100, 6061-T6, 3.27 lb, drawing KA_01_40_5. Lug holes 12.7 mm with 60 deg seat, pad thickness 13.0 mm, pad diameter about 2 x 75 mm [STEP].
- Outer half 13x1: KA-08-010-11, 1.514 lb. Inner half 13x6"BC (brake clearance type): KA-08-09-11, 3.806 lb.
- Inside of the BC half: **12.520" (318 mm) brake clearance**, 15 bolts on 9.744".
- Rim centre is about 46 mm inboard of the wheel's mounting pad (EST, +/-6 mm: it depends on which side of the centre the two halves are stacked. Ask Keizer).
- The centre drawing is titled "Drag Wheel", so the same centre is sold for full-size drag cars. That is encouraging, not a rating. **Ask Keizer for the load rating of the FSAE halves.**

### 2.4 Clearance check: caliper against wheel (done with the makers' CAD)
| Item | Front | Rear |
|---|---|---|
| Disc centre plane, inboard of hub wheel face [STEP] | 22.16 mm | 21.53 mm |
| PS-1 outboard half beyond disc centre (2.4 + 27.7) | 30.1 mm | 30.1 mm |
| **Caliper sticks out past the wheel face by** | **7.9 mm** | **8.6 mm** |
| Radial zone of that part | 84 to 138 mm | same |
| Slepen centre's back surface there [STEP] | 3.0 mm at R 80-85, 4.0 at R 85-90, 8.1 at R 95-100, 20.6 beyond R 120 | same |

So without a spacer the caliper **hits the spokes** near its lower edge. With a **10 mm spacer** the gap is 4.4 mm rear and 5.1 mm front at the tightest radius. Good.

**Spacer to machine (4 off, 7075-T6 or 6061-T6):** 10.0 mm thick, OD 150 mm, 4 holes 10 mm on 100 mm, inside bore to the hub pilot (50.80 mm front, 49.96 mm rear), outside spigot 56.0 mm x 5 mm to centre the wheel. This one part fixes both the caliper clearance and the mismatch between hub pilot and wheel bore.
Stud length: the RCV stud has 1.613" (41.0 mm) from its shoulder to the tip. After the spacer and the wheel's nut seat about 22 mm of thread is left for the nut (EST). Check on the real parts.

Rim centre then sits about 36 mm inboard of the hub face (EST).

---

## 3. Hubs, bearings, uprights

### 3.1 RCV Performance hubs (sold to anyone, Rockford IL)
Category page: https://rcvperformance.com/axle-parts/fsae/wheel-hubs/ . Shop cart, no team check seen. Stock is not shown; the resale page says hubs are usually made to order (https://reach.dog/shop/fsaepartscom/products/rcv-fsae-wheel-hub-kit). RCV's own brochure says 1 day to 3 weeks (2020).

| Part | What | Price now |
|---|---|---|
| **FW9HA** | front: hub D5116, nut D5117, 4 Ti studs, 2 bearings, 9" disc kit | **$1,299.99** each |
| **RT9WHA** | rear: hub/tripod housing D5580, nut D5239, 4 studs, boot 185-10C, 2 bearings, 9" disc kit | **$1,599.99** each |
| D5116-HA / D5580-HA | hub kit without bearings and disc | $899.00 / $899.99 |
| FSAE-BP-F / FSAE-BP-R | one bearing + race, front / rear | $99.99 / $259.99 |
| D5107-RA | 9" disc + 6 bobbins + 6 clips | $299.99 |
| D5284-RA / D7352-RA | 220 mm disc kit, 4.5 / 4 mm | $199.99 / $249.99 |
| D4672-TA | tripod (rear hub needs one each side) | $149.99 |
| 2020-1100 to -2300 | half shafts 11" to 23", cut to length | $299.99 each |
| .375X24LUG | 3/8-24 lug nut, 60 deg seat | $5.99 |

The 2020 brochure (dimensioned drawings, older prices): https://cdn.shopify.com/s/files/1/0368/1989/files/FSAE_Brochure.pdf

### 3.2 Hub dimensions (mm, distance measured inboard from the wheel face) [STEP]
| | Front D5116 | Rear D5580 |
|---|---|---|
| Bolt pattern | 4 x 100, studs 3/8-24 | 4 x 100, studs 3/8-24 |
| Pilot diameter x length | **50.80** x 11.4 | **49.96** x 11.4 |
| Flange OD / thickness | 117.3 / 8.26 | 117.3 / 8.26 |
| Disc bobbin circle | 87.0 mm, 6 bobbins 10.74 mm | same |
| Disc centre plane | 22.16 | 21.53 |
| Bearing shoulder | 35.44 | 32.39 |
| Journal diameter | **31.75** | **63.50** |
| Thread starts / thread | 67.82 / 1.25"-20 (pitch measured) | 71.44 / 2.5"-16 (pitch measured) |
| Inboard end | 80.52 | 90.49 |
| Mass | 1.7 lb | 2.6 lb |
| Material | 4340 | 4340 |

### 3.3 Bearings
| | Front | Rear |
|---|---|---|
| Type | Timken 08125 cone / 08231 cup (named on RCV's page) | Timken **L610549 / L610510** (our inference: 2.5" bore, 3.7188" OD, 0.75" wide, 1 lb; RCV gives bore 2.5", OD "3.7175", 0.96 lb and the land length fits) |
| Bore x OD x width T | 31.750 x 58.738 x 14.684 | 63.500 x 94.458 x 19.050 |
| Cup width C | 10.716 | 15.083 |
| Static rating C0 | 35.0 kN | 108 kN |
| Dynamic C1 / C90 | 31.7 / 8.22 kN | 67.0 / 17.4 kN |

Source: https://cad.timken.com (items 08125-08231 and L610549-L610510).

**Load check (EST):** 1700 N on the outer front wheel, grip 1.7, radius 258 mm gives 746 Nm on the hub. The effective bearing spread is only about 30 mm in front, so each bearing sees about **25 kN against 35 kN static: factor 1.4**. It passes, but with little margin, and kerbs or slides into a stop would eat it. Rear: about 18 kN against 108 kN. Inspect the front bearings often.

### 3.4 Uprights: not sold
Searched Kaz, Taylor, RCV, Pegasus, FSAEParts and general web. Kaz sells dampers and racks only. Taylor: no FSAE upright found. Pegasus had a 1985 Reynard upright marketed as a base for FSAE cars, but its product page now returns 404. RCV sells everything except the upright.

**Best alternative: machine 4 from 7075-T6 (or 6061-T6) plate.** Interfaces the drawing must have:

| Feature | Front | Rear |
|---|---|---|
| Bearing bore (press fit, take the interference from Timken's housing fit table) | 58.738 mm nominal | 94.458 mm nominal |
| Rib between the two cups | **3.0 mm** (stack 2 x 14.684 + 3.0 = 32.4 = shoulder to thread start, so the nut ends flush with the hub) | 1 mm by the same sum. 3.0 mm is possible if the inner cone overhangs the thread by 2 mm. **Decide with the real hub in hand** |
| Max bore in rib (clears cone) | 52.07 mm | 86.11 mm |
| Caliper bolt holes | 2 x M8 clearance, 63.5 mm apart, on a line 83.3 mm from the wheel axis (89.2 mm radius) | same spacing and radius, 5/16" or M8 bolt with nut through an 8.1 mm ear hole |
| Caliper pad face, inboard of hub wheel face | 43.3 mm | 42.6 mm |
| Upper and lower ball joint, steering arm or toe link | 3/8" bolt, double shear, for bearing 3071-6 (ball 10.3 mm wide, section 4.2) | same |

---

## 4. Links, bearings, tube ends

### 4.1 Rod ends (inboard ends, pushrods, tie rods)
Aurora PTFE-lined alloy steel, Pegasus catalogue p. 142-143, https://www.pegasusautoracing.com/2021/143.pdf . **Prices are April 2021**; a spot check of another Aurora bearing on the live site was 7 % higher ($22.79 then, $24.29 now).

| Part | Bore | Thread | Static radial load | Price |
|---|---|---|---|---|
| AB-AMT-4-R / -L | 1/4" | 1/4-28 | 5,260 lb (23.4 kN) | $18.29 |
| **AB-AMT-5-R / -L** | 5/16" | 5/16-24 | **7,639 lb (34.0 kN)** | $18.99 |
| 3063-4 (oversize shank) | 1/4" | 5/16-24 | 8,452 lb | $33.99 |

Same part at Aurora: AM-5T (right), AB-5T (left). AM-5: ball 0.437" wide, head 0.875", centre to end 1.875", thread length 1.25", 14 deg misalignment (https://cad.timken.com, item AM-5).
Second source: Motion lists AM-5T in stock at $87.32 list (https://www.motion.com). Do not use the cheap CM-5: 3,577 lb only.

### 4.2 Spherical bearings in weld cups (outboard ends of the wishbones)
A rod end threaded into the outboard apex works in bending, so use a bearing in a cup there.

| Part | Size | Load | Price (2021) |
|---|---|---|---|
| **3071-6** Aurora narrow, PTFE | bore 3/8", OD 13/16", ball 0.406", race 0.312" | 10,540 lb (46.9 kN) | $27.99 |
| **1825-150-0812** 4130 weld cup | cup ID 13/16", OD 1.188", height 0.685", circlip included | - | $19.99 |

Source: https://www.pegasusautoracing.com/2021/141.pdf . Smaller 5/16" cups: NOT FOUND; that is why the outboard joints are 3/8".
Aurora COM-5 (5/16" bore, 0.750" OD, 6,475 lb) is CAD 30.50 at https://www.aircraftspruce.ca/catalog/appages/auroraCOM-KH.php , with same-day shipping from Canada, if we machine our own cups.

### 4.3 Tube and tube ends
| Part | Fits | Price (2021) |
|---|---|---|
| **3054-625x058-R / -L** 4130 weld-in end, 5/16-24 | 5/8" OD x 0.058" wall 4130 | $4.99 |
| 3053-500x058-R / -L, 1/4-28 | 1/2" x 0.058" | $3.99 |

Source: https://www.pegasusautoracing.com/2021/144.pdf . Second source: JEGS 555-64246 (left hand), $5.34.
Jam nuts: AN315-5R / -5L (5/16-24). Aircraft Spruce Canada stocks AN hardware.

### 4.4 Rules that shape these joints
V.3.1.5: every rod end and spherical bearing in double shear, or captured by a washer larger than the housing bore. T.8.2: Grade 5 / 8.8 / AN minimum, hex or socket head, never countersunk, two threads showing. T.8.3: Loctite and lock washers do **not** count as locking; use cotter pins, safety wire, or prevailing-torque nuts.

---

## 5. Dampers, springs, anti-roll bars

### 5.1 Dampers
| Damper | Eye to eye | Stroke | Eye | Weight | Price | Status |
|---|---|---|---|---|---|---|
| **Ohlins TTX25 MkII FSAE** | **200 mm** | **57 mm** | 8 mm bore, 12.7 mm wide, bearing OD 16 mm | 394 g without spring | **$2,860 for 4** (Essex 23.TTX25KIT) | "2 In Stock: Ready to Ship" |
| same, single | | | | | GBP 877.23 incl. VAT (ML Performance), EUR 987.70 (Atomic) | second source |
| KAZ 7800 / Penske 7800 | drawings on the KAZ site | | | | NOT FOUND | phone KAZ 248-390-8365 |
| Fox DHX2, Cane Creek (bicycle) | 210 mm class | 50-55 mm | 8 mm | | $550-720 each | not valved for a car, no saving |

Sources: https://www.essexparts.com/ohlins-ttx25-mkii-fsae-damper , https://www.ohlins.com/motorsports/track/ttx25-mkii (drawing, workshop manual, dyno sheets saved locally). Largest body: 49.5 mm across the perch, reservoir reaches 59.5 mm off axis and 107.5 mm along the body. Nitrogen 5 bar.

### 5.2 Springs
Hyperco FSAE for this damper, Essex, **$55 each**: 09.03.FS150, 175, 200, 225, 250, 300, 350, 400 (number = lb/in). https://www.essexparts.com/formula-sae/hyperco-fsae
Geometry from Hyperco 18FS200: ID 1.45", free length 4.4", solid 1.49" (Summit / springrates.com listings).

First choice (EST), sprung corner 65-75 kg, ride frequency 2.5-2.8 Hz, tyre 129 N/mm:

| Damper travel / wheel travel | Spring for 2.5 Hz | Spring for 2.8 Hz |
|---|---|---|
| 1.00 | 105-125 lb/in | 135-160 lb/in |
| 0.85 | 145-170 lb/in | 190-225 lb/in |

Buy pairs of 175, 200 and 225. V.3.1.1 needs 50 mm of usable wheel travel; 57 mm of stroke covers it for any ratio up to 1.1.

### 5.3 Anti-roll bars
No FSAE-size bar is sold as a kit. The splined kits found are drag-race size (1-1/8" and up). **Build the car without bars first**, leave tabs on the rockers. If needed: 5/8" x 0.058" 4130 tube, welded flat arms, AB-AMT-4 links, bronze or nylon bushes.

### 5.4 Rocker pivots
Nadella combined needle + thrust bearing, 15 mm bore, 21 mm housing, 2 per rocker: Pegasus 3080-15mm $49.99 plus washer 3082-15mm $16.99 (2021 prices, same page 141). Radial 3,147 lb. Shaft must be hardened (HRC 58).

---

## 6. Brakes

### 6.1 Calipers
| | Wilwood PS-1 1.12" | Wilwood PS-1 1.00" | Wilwood GP200 |
|---|---|---|---|
| Part | 120-8373 RH, 120-8374 LH | 120-5453 RH, 120-5456 LH | 120-12178, 120-16888 |
| Pistons | 2 x 28.4 mm | 2 x 25.4 mm | 1.25" |
| Area, one side | 0.985 in2 (636 mm2) | 0.785 in2 (507 mm2) | 1.23 in2 |
| Disc | 6-9" OD, 0.15-0.20" thick | same | 0.25" thick: **does not suit RCV discs** |
| Bolt spacing | 63.5 mm | 63.5 mm | 2.38" lug |
| Mount hole | M8x1.25 tapped | 8.1 mm plain | |
| Inlet | M10x1.25 | 1/8-27 NPT | |
| Weight | 0.93 lb | 0.93 lb | 0.90 lb |
| Price | $107.92 (Summit) | NOT FOUND, same family | $158.72 |

Drawing: https://www.wilwood.com/PDF/Flyers/fl40.pdf . Mount line = disc radius - 30.9 mm. Outer radius on a 9" disc: 138.2 mm (scaled from the drawing's 8" case). Ear outer face to disc centre: 21.1 mm.
ISR 22-048 / 22-049: sold through https://www.bikehps.com ; price and dimensions NOT FOUND. AP Racing FSAE: Essex takes FSAE orders by request, no price list shown.

### 6.2 Discs and pads
- Disc: RCV D5107, 228.6 mm OD, 4.57 mm thick, 177.8 mm inner edge of the swept band, 6 floating bobbins, 1.13 lb. Disc steel grade NOT FOUND.
- Pad: Wilwood **150-4091K**, $61.08 per set of 4 (Summit). Pad 67.6 x 25.4 x 7.6 mm. Its 25.4 mm height exactly covers the disc's 25.4 mm band.
- Pad friction number: NOT FOUND (Wilwood's site only says "high friction", and that it is made for stainless discs, and names BP30 as the successor). **0.35 to 0.45 assumed** below.

### 6.3 Sizing (EST; 340 kg, wheelbase 1575 mm, centre of gravity 300 mm, 47 % front)
| | grip 1.2 | grip 1.5 | grip 1.7 |
|---|---|---|---|
| Front torque per wheel | 361 Nm | 488 Nm | 581 Nm |
| Rear torque per wheel | 156 Nm | 158 Nm | 151 Nm |
| Front line pressure, pad 0.45 / 0.35 | 62 / 80 bar | 84 / 108 bar | 100 / 128 bar |
| Rear line pressure, pad 0.45 / 0.35 | 34 / 43 bar | 34 / 44 bar | 33 / 42 bar |

With 5/8" front and 3/4" rear cylinders and a 5.8:1 pedal, locking all four at grip 1.5 takes **about 455 N at the foot (pad 0.45), 585 N (pad 0.35)**, with 63 % of the bar force on the front cylinder. That is inside what the balance bar can be set to (EST, confirm on the Tilton).

**T.3.2.2:** the pedal must survive 2000 N. That is about 290 bar in the 5/8" circuit at an even split. Wilwood's and Tilton's maximum pressures: NOT FOUND. All FSAE cars with 5/8" cylinders live with this, but do a deliberate hard press test before driving.

### 6.4 Cylinders, reservoir, lines
| Part | Data | Price |
|---|---|---|
| Tilton **76-625** | 5/8" bore, 1.1" stroke, 2.25" flange, 5/16-24 pushrod, inlet -4 AN, two -3 AN outlets, 3.21" long | $123.25, 5 in stock (Kartek) |
| Tilton **76-750** | 3/4", same body | $93.50-125 |
| Tilton **72-577** 3-chamber reservoir, -4 AN | meets T.3.1.4 (separate fluid per circuit); third chamber unused | $153 (Pegasus, in stock) |
| Pegasus **3265-52** | M10x1.25 to -3 AN male, steel, front calipers | $9.14, in stock |
| AN816-3 steel | 1/8 NPT to -3 AN, rear calipers | NOT PRICED |
| -3 AN steel-braided PTFE hoses, 3/16" steel hard line | T.3.1.7 bans unarmoured plastic line | EST $200 |

Drawing: https://tiltonracing.com/wp-content/uploads/2013/07/Master-Cylinder-76-Series_4924A.pdf . The spare second outlet on each cylinder takes a pressure sensor (Tilton's own instructions suggest this).

### 6.5 Pressure sensors, light, over-travel switch
| Function | Part | Price |
|---|---|---|
| Brake sensor (T.4.3 BSE), BSPD (EV.8.7) and brake light, **one per circuit** | Honeywell **MLH03KPSB06A**, 0-3000 psi, 0.5-4.5 V, 1/8-27 NPT, 6000 psi max | $97.85 Digikey, 25 in stock (from an aggregator, https://www.edinventory.com/parts/mlh03kpsb06a_honeywell-sc) |
| Second source | AEM 30-2130-2000, 0-2000 psi, 0.5-4.5 V, 1/8 NPT, 304L/316L wetted | $180-208 |
| Over-travel switch (BOTS, T.3.3) | push-pull, 2-position, holds: BEP 17951120 (replaces Cole Hersee M-482), 10 A 12 V, stem 3/8" x 1-1/4" | $30.99, was out of stock; Littelfuse 50070 as alternative, 1/2-20 stem (latching not confirmed) |

- Take the 3000 psi sensor: hard braking reaches 108-128 bar (1,570-1,860 psi), too close to the top of the 2000 psi one.
- 0.5-4.5 V output is what T.4.3.4 expects: anything outside is a fault. Brake fluid compatibility of the Honeywell seal material: check its datasheet, NOT CONFIRMED.
- BOTS: mount it so the pedal **pushes the knob in = OFF**, out of the driver's reach (T.3.3.4). It must be a plain switch in the shutdown line, not read by software (T.3.3.5).

---

## 7. Pedals and accelerator sensors

### 7.1 Pedal box
| Option | Fit for an EV | Price | Status |
|---|---|---|---|
| **Tilton 72-618**, underfoot, brake + throttle | **yes**: two pedals, balance bar, floor bolts | $565.25 (JEGS, "Ships Tomorrow") | recommended |
| Tilton 72-604, floor mount | **no**: its two pedals are clutch and brake | $327.25 | trap: sellers list it as "2 pedal" |
| Tilton 72-603, three pedals | clutch pedal is dead weight | $483-521 | |
| RacingPedalBoxes RPBT003FS, throttle only | built to the Formula Student rules: two return springs, adjustable stop, brackets for two sensors, four M6 bolts, 22 deg max, 1.05 kg | EUR 185 | **out of stock** at https://fmic.eu ; best match to the rules if it returns, paired with a brake-only pedal |

**No complete, in-stock EV pedal box (brake + throttle + two sensors + two springs) was found.** The 72-618 needs the additions below.

72-618 dimensions (Tilton drawing 6057, https://tiltonracing.com/wp-content/uploads/72-618-install-dwg_19.pdf):
- Overall 241.7 mm wide x 304.4 mm high; 235.2 mm long including cylinders. Weight 4.6 lb (2.2 kg by Tilton's own conversion).
- **Floor bolts: 6 x 5/16" or M8 socket heads**; rows at 0 / 88.9 / 152.4 mm across, 50.8 mm apart front to rear. First row 19.2 mm from the cylinder-side edge.
- Six more 1/4-20 holes for a false floor (91.4 x 69.8 mm pattern).
- Brake to throttle 105.7 mm centre to centre. Ratio 5.0:1 to 6.2:1. Balance bar 7/16-20.
- 76-series cylinders only. They lie on the floor under the driver's heels (a false floor covers them), so they add no length in front of the pedals.

Add **72-794** drive-by-wire linkage, $131.75 (JJ Motorsports, "Ships Same Business Day"). It bolts to existing holes and turns an 8 mm "D" shaft in a carrier made for Penny+Giles TPS280DP (32 mm bolt spacing). Two hole positions change the shaft angle. Instructions: https://www.rosssport.com/files//967ea115-037c-4d3a-8045-ae690116401b/98-1216-Throttle-Drive-By-Wire-System-Underfoot-Mount-Pedals.pdf

### 7.2 Return springs (we must add these)
T.4.2.1 needs **two springs, each able to return the pedal alone**; springs inside a sensor do not count. The Tilton literature shows none on this pedal. Fit two extension springs from the throttle pedal to two separate frame tabs. T.1.4.1 also needs a positive stop so the sensor is never overstressed: check the stop on the 72-618 acts before the linkage ends.

### 7.3 Accelerator sensors (APPS)
T.4.2.2: two electrically separate sensors; one housing with two completely separate sensors is allowed. T.4.2.3: they must have **different** transfer functions and read at least 10 % apart at every position above 10 % travel.

| Sensor | Outputs | Mount | Price |
|---|---|---|---|
| **Variohm EURO-XPD-2832-809-214-911-00** (90 deg) | two circuits, separate supply, ground and signal wires each; 5-95 % of 5 V; **one rises, one falls** | 8 mm D shaft, 32 mm, 28 mm body | Digikey lists it; the 360 deg version is EUR 123.68, 22 in stock |
| Penny+Giles TPS280DP | two outputs, each programmable for angle, range and direction | 32 mm, 2 x M4 | price NOT FOUND (made to order) |
| Variohm VLP25 linear, 25 mm | one, 2.5 kOhm | spherical ends | about GBP 210 (RS) |

- **Trap with the Variohm:** the two signals cross at mid-angle. T.4.2.3 forbids that. Set the linkage so the shaft uses only one side of the crossing, e.g. 2 to 38 deg of the 90 deg range: signal 1 goes 0.35 to 2.15 V, signal 2 goes 4.65 to 2.85 V, never closer than 0.7 V. The falling signal then needs a **pull-up** so a broken wire reads as 0 % travel.
- The TPS280DP, ordered with two different rising ranges, is cleaner. Ask for price and lead time.
- The XPD is said to fit this linkage by one reseller ("Variohm Euro XPS"); D-shaft flat sizes were not compared with Tilton's part. **Measure before buying.**
- Datasheets: https://media.distrelec.com/Web/Downloads/_t/ds/Variohm_Euro_XP-Dshaft_eng_tds.pdf , https://cw-industrial.com/sites/default/files/off-highway/motor/TPS280DP.pdf

---

## 8. Steering

### 8.1 Racks
| | **KAZ** (ETG-0215) | NARRco Mk II 11.4 / 14.4 | Formula Seven | Pegasus 1802 |
|---|---|---|---|---|
| Travel per turn | **119.6 mm** (4.71") | 101.65 mm / 87.9 mm | 80 mm | 64.5 mm |
| Total travel | 82.5 mm in 248 deg | 73.3 mm / see manual | 72 mm | 76 mm |
| Length | body 292.1 mm; rack ends 386.7 mm | pivot to pivot 289.6 / 365.8 mm | 400 / 450 / 500 mm | 457 mm bar |
| Pinion | 5/8"-36 spline | 5/8" OD plain, pinned | 28 tooth, module 0.5 | 9/16-36 |
| Max axial load | NOT FOUND | 6,670 N (1,780 N working) | 1,880 N | NOT FOUND |
| Weight | 3.05 lb | 1.1 lb | 0.87-0.94 kg | |
| Price | **$850**, 1-2 weeks | NOT FOUND (seller's site blocks automated reading) | EUR 1,490 + VAT | $1,059 (2021) |

Sources: https://www.kaztechnologies.com/steering-rack , KAZ drawing https://www.kaztechnologies.com/wp-content/uploads/KAZ_Steering_Rack_Dimensions.pdf , NARRco manuals https://cdn.shopify.com/s/files/1/0368/1989/files/NARRco_Rack_Mk_II_11.4_T15_191221.pdf and ..._14.4_T13_181108.pdf , https://www.formula-seven.com/shop-products/formula-sae-pro-steering-rack/ , https://www.pegasusautoracing.com/2021/140.pdf
"Zedaro" and "Stiletto" racks: no current seller found.

**KAZ mounting:** two clamps, each with two 1/4" bolts 47.6 mm apart (1.875"); clamp spacing 133 to 267 mm in 19 mm steps; rack axis 25.4 mm from the mounting face.
**Tie-rod pivots:** clevis pin is 20.3 mm beyond the rack end, so **pivot to pivot is about 427 mm** (EST: 386.7 + 2 x 20.3). Clevis: 0.50" slot, 1/4" bolt through supplied top hats. The lower or upper wishbone inner pivots should line up with about +/-214 mm to avoid bump steer. **This fixes the width of the front of the frame.** If that is too wide, the NARRco 14.4 (366 mm) or 11.4 (290 mm) is the fallback.
Steering stops are required (V.3.2.4). KAZ has 1/8" stops; thicker ones may be machined.

### 8.2 Column parts
| Part | Data | Price |
|---|---|---|
| KAZ U-joint, 5/8-36 to 3/4-20 | max 32 deg, recommended under 20 deg, 310 g, 406 Nm break | $115 |
| KAZ U-joint, 3/4-20 to 3/4-20 (only if two joints are needed) | same | $115 |
| KAZ weld-in splined insert, 3/4-20, for 3/4" x 0.065" tube (0.620" OD) | 15 g | $17.50 |
| Column | 3/4" x 0.065" 4130 | EST $30 |
| Upper column support | Pegasus 1499-001, 3/4" flange bearing | $29.99 (2021) |
| Quick release, 3/4" shaft, splined, weld-on | Pegasus 3400-104-Black | $66.99 (2021) |
| Adapter to 6 x 70 mm wheel | Pegasus 3419-040 | $39.99 (2021) |
| Steering wheel | OMP Formula Quadro OD0-1972, 250 x 230 mm, flat bottom | $229-275 |
| Steering angle sensor for the rack (optional) | KAZ | $150 |

- V.3.3.4 needs a continuous near-round or near-oval rim with **no concave part**. The OMP appears to meet that; check the picture before paying. Do **not** buy the MOMO Mod. 12/C: it is described with a top cut-away. OMP hole pattern: sellers disagree (6-bolt or undrilled); drill 6 x 70 mm if undrilled.
- V.3.2.7: no glued joint without a mechanical backup. All joints here are welded, splined + bolted, or pinned.

---

## 9. Recommended complete set and cost

| # | Part | Qty | Unit | Total |
|---|---|---|---|---|
| 1 | Hoosier 43164 R20 | 4 | 353.00 | 1,412 |
| 2 | Keizer 13x7 Slepen 4x100 (1" + 6"BC) | 4 | 375.00 | 1,500 |
| 3 | RCV FW9HA | 2 | 1,299.99 | 2,600 |
| 4 | RCV RT9WHA | 2 | 1,599.99 | 3,200 |
| 5 | RCV D4672-TA tripods (outer pair only; the inner pair belongs to the drivetrain) | 2 | 149.99 | 300 |
| 6 | RCV lug nuts | 16 | 5.99 | 96 |
| 7 | Wilwood PS-1 (2 x 120-8373/8374, 2 x 120-5453/5456) | 4 | 107.92 (rear price assumed equal) | 432 |
| 8 | Pads 150-4091K (set of 4) | 2 | 61.08 | 122 |
| 9 | Tilton 72-618 + 72-794 | 1 | 565.25 + 131.75 | 697 |
| 10 | Tilton 76-625 + 76-750 + 72-577 | 1 | about 123 + 123 + 153 | 399 |
| 11 | Pressure sensors MLH03KPSB06A | 2 | 97.85 | 196 |
| 12 | Accelerator sensor EURO-XPD-2832-809 | 1 | EUR 124 (price of the 360 deg type) | 145 EST |
| 13 | BOTS switch | 1 | 30.99 | 31 |
| 14 | KAZ rack + 1 U-joint + 1 insert | 1 | 850 + 115 + 17.50 | 983 |
| 15 | Quick release, adapter, wheel, column bearing | 1 | | 376 |
| 16 | Ohlins TTX25 set of 4 | 1 | 2,860 | 2,860 |
| 17 | Springs, 3 pairs + 1 pair of the final rate | 8 | 55 | 440 |
| 18 | 3071-6 + cup 1825-150-0812 | 8 | 47.98 | 384 |
| 19 | AB-AMT-5 rod ends (16 wishbone, 8 pushrod, 8 tie rod and toe link) | 32 | 18.99 | 608 |
| 20 | Tube ends 3054-625x058 | 32 | 4.99 | 160 |
| 21 | Rocker bearings and washers | 8 | 66.98 | 536 |
| 22 | Hoses, fittings, hard line, AN bolts, 4130 tube | 1 | EST | 600 |
| | **Bought parts, before shipping, duty and tax** | | | **about 18,100 USD** |
| 23 | Uprights (4) and spacers (4), CNC | | EST | 1,500-3,000 |

The KAZ rack comes with clevises and hats, which take a 1/4" bolt: the two inner tie-rod ends must therefore be **3063-4** (1/4" bore, 5/16-24 shank, $33.99), not AB-AMT-5.

### 9.1 What bolts to what

| Joint | Side A | Side B | Match |
|---|---|---|---|
| Tyre - wheel | 43164: rim 5.5-8" | Keizer 13x7 | yes |
| Wheel - spacer | bore 56.0 mm, 4x100 | spigot 56.0 mm, 10 mm thick | made to fit |
| Spacer - hub | bore 50.80 front / 49.96 rear | pilot 50.80 / 49.96 x 11.4 mm | made to fit |
| Wheel nut | 60 deg seat, 12.7 mm hole | RCV 3/8-24 nut, 60 deg | yes, check seat width on the real nut |
| Hub - disc | bobbin circle 87.0 mm, 6 x D5141 | D5107 | yes, same maker |
| Disc - caliper | 228.6 x 4.57 mm | PS-1: up to 228.6 mm, 3.8-5.1 mm | yes, at the PS-1's top limit |
| Disc - pad | 25.4 mm band | 25.4 mm pad | yes |
| Caliper - wheel | radius 138.2 mm, 7.9-8.6 mm past hub face | barrel radius 159 mm, spokes 13 mm or more past hub face | yes **with** the spacer |
| Caliper - upright | M8 or 8.1 mm ears, 63.5 mm, 21.1 mm off disc centre | our upright | made to fit |
| Bearings - hub | 31.75 / 63.50 mm | D5116 / D5580 | yes, same kit |
| Bearings - upright | cups 58.738 / 94.458 mm | our upright | made to fit |
| Rear hub - half shaft | D5580 is a tripod housing | tripod D4672-TA on shaft 2020-xxxx | yes, same maker, 12 deg max joint angle |
| Half shaft - differential | tripod D4672-TA | inner housing D4630 / D4824 / D4825 (Drexler short / medium / long) | same RCV system. **RCV's site no longer lists these three**; a resale page shows $275, 4-10 weeks. Drivetrain topic must confirm |
| Wishbone, outboard | 3071-6, 3/8" bolt, ball 10.3 mm wide | upright clevis | made to fit |
| Wishbone, inboard | AB-AMT-5, 5/16" bolt, ball 11.1 mm wide | frame tabs, double shear | made to fit |
| Damper | 8 mm eye, 12.7 mm wide, 200 mm | rocker and frame tab, M8 | made to fit |
| Spring | ID 1.45" (36.8 mm) | TTX25 perch 36.2 mm | yes, sold for it |
| Pedal box | 6 x M8, 88.9 + 63.5 by 50.8 mm | frame floor plate | made to fit |
| Cylinder - pedal box | 2.25" flange, 5/16" studs, 5/16-24 rod | 72-618 | yes, Tilton says 76-series only |
| Cylinder - lines | 3/8-24 (-3 AN), inlet -4 AN | -3 AN hose, 72-577 -4 AN | yes |
| Lines - front calipers | -3 AN | 3265-52 to M10x1.25 | yes |
| Lines - rear calipers | -3 AN | AN816-3 to 1/8 NPT | yes |
| Sensor - linkage | 8 mm D shaft, 32 mm bolts | 72-794 | bolt spacing yes; D flat to be measured |
| Rack - U-joint - column | 5/8-36 | KAZ joint, 3/4-20, insert in 3/4" x 0.065" tube | yes, same seller |
| Column - quick release - wheel | 3/4" tube | 3400-104, 3419-040, 6 x 70 mm | yes if the wheel is drilled 6 x 70 |

### 9.2 Positions along the wheel axis (mm inboard of the hub wheel face)
| | Front | Rear |
|---|---|---|
| Wheel pad (with spacer) | -10 | -10 |
| Caliper outermost point | -7.9 | -8.6 |
| Disc centre | 22.2 | 21.5 |
| Bearing shoulder | 35.4 | 32.4 |
| Tyre centre (EST +/-6) | 36 | 36 |
| Caliper mount face on upright | 43.3 | 42.6 |
| Bearing pair centre | 51.6 | about 53 |
| Caliper innermost point | 58.9 | 58.2 |
| Hub inner end | 80.5 | 90.5 |

For a 1200 mm front track the hub wheel face is 636 mm from the centre line; for 1180 mm rear, 626 mm (EST, follows the tyre centre).

---

## 10. Open points, worst first

1. **Uprights are not sold.** Four machined parts carry every wheel load. They need a proper stress check before anyone drives the car.
2. **Keizer load rating not published.** Ask before ordering. OZ publishes one and it is too low for this car.
3. **Front bearing margin is thin** (factor about 1.4 at grip 1.7). RCV designed the set for lighter student cars.
4. **RCV inner tripod housings are missing from RCV's own shop.** If they cannot be bought, the rear hubs, shafts and differential do not connect. Settle this before paying for the rear hubs.
5. No maximum pressure found for the Wilwood calipers or Tilton cylinders, and no friction number for the pads.
6. No public grip data for the 43164 tyre. The TTC data needs a licence.
7. The rear bearing number and the 3 mm rib are our reading of the CAD, not RCV's word.
8. Accelerator: two return springs must be added, and the sensor shaft fit and angle must be checked on the real linkage.
9. Pegasus catalogue prices are from 2021. RCV hub kits may be made to order.
10. The rack's 427 mm pivot width drives the front frame width. Decide it before the suspension points are drawn.
11. Buying in the US adds exchange, duty and GST/QST; not included.
