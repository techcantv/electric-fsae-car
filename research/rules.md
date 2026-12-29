# Rules checklist: Formula SAE Electric (EV class), steel tube frame

Read on **28 Dec 2026**. Governing document: **Formula SAE Rules 2027, Version 1.0, 1 September 2026** (147 pages, current issue on fsaeonline.com). Written for the design, not for a team entry: paperwork, team and event-admin rules are left out.

**"Must" is binding, "should" is a recommendation.** Every number below is from [R27] unless another tag is shown. Lines marked **CALC** are our arithmetic on a rule number. IN.2.2: dimensions are absolute, with no allowance for measuring error, so design at least a few mm inside each limit.

## 0. Sources and local copies

All in `the rules PDFs from fsaeonline.com (not in this repo): ` (plain text in `text/`, page pictures in `figs/`). Base URL `https://www.fsaeonline.com/cdsweb/gen/DownloadDocument.aspx?DocumentID=` plus the ID. Index: https://www.fsaeonline.com/cdsweb/gen/DocumentResources.aspx

| Tag | Document | ID or URL | File |
|---|---|---|---|
| R27 | Formula SAE Rules 2027 V1.0 | da79bcb4-0935-4f7b-83d7-0dbb8ce68d38 | FSAE_Rules_2027_V1.pdf |
| R26 | Rules 2026 V1 (used only to spot changes) | 7de1794b-82d2-4ccd-ad4d-92fd2745bb89 | FSAE_Rules_2026_V1.pdf |
| SES | 2027 Structural Equivalency Spreadsheet, steel tube, v1.2 | e0ffcddb-3cc9-4dd8-a96f-f58283f974e5 | FSAE_2027_SES_SteelTube_v1.2.xlsx |
| ESF | 2027 Electrical System Form template (rev 2.7) | 7524a146-85b4-44f7-8221-2927740be112 | FSAE_2027_ESF_Template.xlsx |
| TF-E | 2026 battery + active inspection form | fefa77a4-6cd1-4510-aca4-b5f0de162a57 | FSAE_2026_Electric_Tech_Form.pdf |
| TF-V | 2026 EV vehicle inspection form | 9a005915-b3c8-40e0-87c2-a77b3b7d2307 | FSAE_2026_EV_Vehicle_Tech_Form.pdf |
| EM | Energy Meter User Manual, 27 Oct 2026 | e3b17621-267b-4cd4-b5d9-378699977269 | Energy_Meter_Manual.pdf |
| FL | Fusible link test guideline | 8025707e-51d0-4f0f-918b-1ae2bdebaa70 | Fusible_Link.pdf |
| RTM | Team-built Ready to Move light guideline | ad129457-943f-4f37-9f14-008530fc92ad | Team_Built_RTM_Guidelines.docx |
| CHG | EV charging requirements at events | 11c077ae-a9bb-4393-9cd6-095a36108f03 | EV_Charging_Requirements.doc |
| IA | Standard foam impact attenuator drawing (2D) | 4e47647b-043f-4e5c-982f-d1cbf5401a57 | Standard_Foam_IA_2D.pdf |
| IA3D | Same, Parasolid 3D | 74db51ba-5da9-4ed9-a17c-a68e90a6c243 | Standard_Foam_IA_3D.x_t |
| ANT | Body size data, 5th female / 95th male | ffa07407-4c6e-478a-8e05-e5fdcb0b6fc8 | Anthropometric_Reference.pdf |
| VID22 | Battery video guide 2022, with "Common Mistakes from 2021" | 2b3087d7-6b07-42e9-a3bc-9dcc77ffadae | PreComp_Accumulator_Video_2022.pdf |
| FAQ n | Official rules FAQ number n (279, 284, 329, 368, 369, 370, 387 saved in `text/`) | https://www.fsaeonline.com/cdsweb/rqa/ViewFAQ.aspx?faqnum=n | - |
| DJ27, DJ26 | Judges' guides (unofficial) | https://www.designjudges.com/articles/guide-to-2027-frame-rule-changes and `/guide-to-2026-frame-rule-changes` | - |

The 2027 inspection forms are not published yet (only 2026). The 2026 forms still use the old EV rule numbers: **most of the EV section moved up by one in 2027** (old EV.5.10/5.11 are now EV.6, old EV.6 is now EV.7, old EV.7 is now EV.8, and so on). Always quote the 2027 number.

## 1. Numbers to lock first

| Item | Value to design to | Rule |
|---|---|---|
| Wheelbase | >= 1525 mm (1550-1600 is fine) | V.1.2 |
| Main hoop, front hoop, shoulder bar | Size A: 25.4 x 2.41 mm (1.0 x 0.095 in) | F.3.2.1, F.3.4.1 |
| Front bulkhead, all hoop braces, side impact, belt tubes, battery mounts and side protection | Size B: 25.4 x 1.65 mm (1.0 x 0.065 in) | same |
| Front bulkhead support, main hoop brace support, component protection | Size C: 25.4 x 1.24 mm (1.0 x 0.049 in) | same |
| Upper side impact tube, top edge | 290-345 mm above the bottom of the lower side tube | F.6.4.4 |
| Ground to lower side tube | <= 90 mm must, <= 75 mm should | V.1.4.2 |
| Pack voltage | <= 600 V. Keep the **fully charged** pack at **<= 150 V** and the board spacing stays in the 50-150 V row | EV.3.3.2, EV.7.5.7 |
| Module | <= 120 V, <= 6 MJ (1.667 kWh), <= 12 kg, each in its own closed box | EV.5.1.1, F.10.2.3 |
| Power | <= 80 kW at the energy meter | EV.3.3.1 |
| IMD | Only Bender IR155-3203/-3204, iso165C-1 or iso175 are approved; trip >= 500 ohm/V | EV.8.6, FAQ 329 |
| TSMP resistors | 5 kohm each (pack <= 200 V) | EV.5.8.4 |
| Discharge | Below 60 V within 5 s | EV.8.2.2 |

## 2. General vehicle

| Rule | Requirement | For our design |
|---|---|---|
| V.1 | Open wheel, open cockpit, four wheels not in line | - |
| V.1.1 | Top 180 deg of each tyre clear from above; tyre clear from the side; nothing in the zone from 75 mm ahead to 75 mm behind the tyre OD, over the full tyre width, wheels straight | Draw four keep-out boxes in CAD. Sidepods, floor, wings and wiring stay out |
| V.1.2 | Wheelbase >= 1525 mm | OK |
| V.1.3.2 | Smaller track >= 75 % of the larger | 1200/1180 = 98 %, OK |
| V.1.3.1, IN.11.2.2 | Must not roll at 60 deg tilt (1.7 g) with the tallest driver and all fluids | **CALC:** centre of gravity height <= half track / 1.732. For 1180 mm: **<= 340 mm** with driver, before tyre and suspension give. Aim for <= 310 mm (EST margin) |
| IN.11.2.1 | No fluid leak at 45 deg tilt | Brake reservoirs, coolant, differential vent |
| V.1.4 | Only tyres touch the ground. Under the lower side tube: <= 90 mm must, <= 75 mm should, with an opening to measure it | Set 60-75 mm static |
| V.2.1 | Fits 5th percentile female to 95th percentile male | [ANT]: 1515-1865 mm tall, 49-102 kg, shoulder width 375-505 mm, hip 310-405 mm. Needs adjustable pedals or seat inserts |
| V.2.1.2 | Head and hands never touch the ground in a rollover | Arm restraints plus hoop heights |
| V.2.2 | >= 100 deg view to each side (turning the head or mirrors allowed) | Check the head restraint and bodywork |
| V.3.1.1 | Working suspension with dampers, front and rear; >= 50 mm usable wheel travel with driver | Plan 25-30 mm bump and 25-30 mm droop at the wheel |
| V.3.1.3 | All pick-up points visible (covers may come off) | Removable panels |
| V.3.1.5 | Rod ends and sphericals in double shear, or captured by a head/washer bigger than the housing bore | Big safety washers on every single-shear joint |
| V.4.1 | Wheel diameter >= 203.2 mm (8 in) | 10 or 13 in both fine |
| V.4.2 | Single centre nut needs a retainer that holds nut **and** wheel (a jam nut is not enough). Aluminium nuts hard anodised, pristine | Steel 4-bolt wheels are simplest |
| V.4.3 | Dry tyres any size or type. Wet tyres: factory-cut tread >= 2.4 mm. No hand cutting, warmers or additives; pressure within the maker's range | Buy one dry set first |

## 3. Cockpit, templates and driver room

### 3.1 The three templates

| Template | Exact shape | How it is used |
|---|---|---|
| **Cockpit opening** (T.1.1) | Flat plate, 600 mm long. Front edge 400 mm wide. Widens to 550 mm at 500 mm back (75 mm more each side), then tapers over the last 100 mm to a 350 mm rear edge (100 mm less each side) | Held level, lowered from above everything until it is 25 mm below the lowest point of the top of the side impact structure **and** <= 320 mm above the lowest cockpit point. May slide fore-aft. Wheel, column, seat and padding may be out. Firewall, cables and hoses must stay out of the way |
| **Internal section** (T.1.2) | 350 x 350 mm square, 50 x 50 mm corner chamfers, 50 mm radius half circles cut in the middle of the top and bottom edges, 7 mm thick max | Held upright, goes in behind the steering column and forward to 100 mm behind the face of the rearmost pedal (pedals fully forward). May move up and down. **The seat stays in.** Things may cross only in the 50 mm wide centre band |
| **95th percentile male "Percy"** (F.5.6.5, side view) | Hip circle 200 mm dia; shoulder circle 200 mm dia; head and helmet circle 300 mm dia; hip to shoulder centres 490 mm; shoulder to head centres 280 mm; neck drawn as tangent lines | Seat fully back, pedals fully forward, hip circle on the seat bottom with its centre **>= 915 mm** from the rearmost pedal face, shoulder circle on the seat back, head circle **<= 25 mm** from the head restraint |

### 3.2 Head and driver clearance

| Rule | Requirement | For our design |
|---|---|---|
| F.5.6.4.a | Helmet (Percy **and** the real driver) >= 50 mm below the line from top of main hoop to top of front hoop | Sets main hoop height |
| F.5.6.4.b | With rearward braces: >= 50 mm from the line from top of main hoop to the lower end of the braces | Usually the limiting one with a leaned-back driver |
| F.5.6.4.c | With forward braces: helmet not behind the rear face of the main hoop | Use rearward braces |
| T.1.3.1 | Hips fully inside the major structure (below the top of the upper side tube) | - |
| T.1.3.2 | Feet and legs ahead of the front hoop not above or outside structural tubing in side and front view | Upper front bulkhead support tubes must be above shoes and shins at full pedal travel |
| T.1.3.3-4 | Moving suspension or steering parts and sharp edges between the front hoop and 100 mm behind the pedals covered by a solid shield, removable for inspection | Cover rack, column joint and any inboard dampers |
| T.1.4.3-4 | All controls worked with hands, arms and elbows inside the side impact structure; controls below the top of the front hoop | - |
| T.1.5.1 | Lowest seat point not below the top of the lowest frame tube, or a Size B lengthwise tube under the seat | Seat sits above the floor tubes |
| T.1.6 | Nothing the driver can touch above 60 C. All three needed: no contact (or >= 8 mm insulation), >= 25 mm air gap, and a >= 0.4 mm metal shield (or foil over the insulation). **The tractive system counts as a heat source** | >= 25 mm between the seat or seat firewall and anything on the battery. [SES] checks this gap |
| T.1.7 | Closed floor from feet to firewall, solid and not brittle, panel gaps <= 3 mm | 1.5 mm aluminium or similar (thickness not specified) |
| F.5.15 | Tube or sheet beside the neck if a brace runs there, so shoulders cannot go under it | Not needed with rearward braces, check |
| IN.9.2 | Out of the car to the side, both feet down, in <= 5 s, full gear, starting with hands on the attached wheel | Practice item; the test may include pressing the cockpit button |

### 3.3 Firewall (T.1.8)

- Separates the driver **and every part of the belts** from liquid cooling, any lithium battery, oil, and **all tractive system parts** (cables, energy meter, motor, controller).
- Tall or wide enough that no point of the driver lower than 100 mm above the bottom of the tallest driver's helmet can see any of those parts.
- Rigid, sealed against liquids, nonflammable. On the tractive side it must be **aluminium** (not tape) and **grounded** (EV.7.7). No minimum thickness is given for this firewall (1.0 mm is our EST).
- Joints overlap and are sealed; seals carry no load; grommets at every pass-through. The battery container must not be part of the firewall (T.1.8.5).
- If high voltage cable runs beside the driver, the firewall must run with it. Keep all high voltage behind the seat ([TF-V] item 41).

## 4. Restraints, head restraint, padding

| Rule | Requirement | For our design |
|---|---|---|
| T.2.2 | 5, 6 or 7 point harness to SFI 16.1, SFI 16.5 or FIA 8853/2016, label in date, unmodified | - |
| T.2.1, T.2.3.1 | "Reclined" = Percy's hip-shoulder line more than 30 deg from vertical. Then: 6 or 7 point, and sub belts with quick adjusters (or two sets) | We will be reclined: buy a 6 point formula harness with adjusters on the sub belts |
| T.2.3.2-3 | Lap belts with quick adjusters (pull-up preferred). Separate shoulder straps, no Y type | - |
| T.2.4.1, DJ27 | Belts mounted inside the primary structure. Lap and sub only on **floor tubes** (lower side tube or cross tube), **never on the side impact diagonal** | Straight Size B cross tube between the lower side tubes |
| T.2.4.3 | Each tab, bracket or eye: 15 kN for one belt, 30 kN for two; >= 1.6 mm thick; in plane with the belt; no chafing | See 1.6 mm only as the floor: size by tearout in the SES, expect about 4-5 mm steel (EST) |
| T.2.4.4 | Bolted bracket: >= two 6 mm critical bolts. Welded tab base >= tab outer diameter; single-shear tabs welded both sides; double shear preferred | - |
| T.2.4.5-6 | Eyebolts one piece, from the harness maker, 7/16-20 or bigger (should), shank through a **welded insert**; if the belt itself is the lock, >= 10 threads engaged and shimmed tight | - |
| T.2.5.4-5 | Lap belt side angle: upright 45-65 deg, **reclined 60-80 deg** to horizontal | - |
| T.2.5.2, .7 | Lap belt runs straight from mount to body, not bent by the seat, free to pivot (shoulder bolt or eye) | Slots in the seat, edges rolled or grommeted |
| T.2.5.8, T.2.6.4, T.2.7.5 | Bolts: lap and shoulder 10 mm (3/8 in), sub 8 mm (5/16 in), or the maker's size if smaller; critical fasteners | - |
| T.2.6.1 | Shoulder belts from shoulder to bar: 10 deg up to 20 deg down | Bar at or just below 95th male shoulder height; recheck for a small driver |
| T.2.6.2 | Shoulder mounts 175-235 mm apart, centre to centre | 200 mm |
| T.2.6.3 | Wrap round the shoulder bar (preferred), or bolt/eye options | Wrap with 3-bar slides and welded side guides |
| T.2.7.1-2 | 6 point sub belts: straight down to 20 deg rearward about 100 mm apart, **or** mounted near the lap mounts with the driver sitting on them | Second layout suits a reclined seat |
| T.2.7.4 | Sub belt may wrap a Size B cross tube, but must never be able to touch the ground: continuous floor below | - |
| SES notes | Lap mounts about 400 mm apart, below the seat bottom. Lap and sub must not share an eye or tab. Sub mount at or behind the buckle; belt dip under the leg 25 mm max | Checked by reviewers in 2027 |
| T.2.8.1-5 | Head restraint near vertical; fixed to the chassis near its top **and** bottom; takes 900 N rearward and 300 N sideways/vertical at any point; inside the rollover envelope; nothing attached to it or within 25 mm | No fore-aft beam on its back ([DJ27]) |
| T.2.8.6 | <= 25 mm from the back of the helmet; contact point >= 50 mm from any edge | Swap pads for different drivers |
| T.2.8.7 | Pad: SFI 45.2 or CONFOR CF45/CF45M blue; >= 38 mm thick; >= 150 mm wide; **>= 280 mm high**, or >= 235 cm2 with 175 mm height adjustment; thin cover with a 20 mm inspection hole not on the front | Choose the 280 mm high pad, no adjuster needed |
| T.2.9 | >= 12 mm padding to SFI 45.1 or FIA 8857-2001 on any tube the helmet could hit | Pipe foam not accepted |

## 5. Frame tubing

### 5.1 Minimum tube sizes (F.3.4.1: all four must be met)

| Size | I min mm4 | Area min mm2 | OD or width min | Wall min | Tube to buy | Check CALC (A / I / kg per m) |
|---|---|---|---|---|---|---|
| A | 11320 | 173 | 25.0 | 2.0 | 1.0 x 0.095 in, or 25 x 2.5 mm | 174.3 / 11637 / 1.37 |
| B | 8509 | 114 | 25.0 | 1.2 | 1.0 x 0.065 in, or 25.4 x 1.6 mm | 123.2 / 8726 / 0.97 |
| C | 6695 | 91 | 25.0 | 1.2 | 1.0 x 0.049 in, or 25.4 x 1.2 mm | 94.4 / 6907 / 0.74 |
| D | 18015 | 126 | 35.0 | 1.2 | 1.375 x 0.049 in, or 35 x 1.2 mm | 131.7 / 18699 / 1.03 |

Traps (CALC): 1.0 x 0.083 in fails Size A (154 mm2). 25 x 2.0 mm fails A. 25 x 1.5 mm fails B (111 mm2, 7676 mm4). Size A at 1.0 x 0.095 passes the area by only 0.8 %, so an undersize tube fails: measure the wall on delivery.

### 5.2 Which size where (F.3.2.1)

| Member | Size | | Member | Size |
|---|---|---|---|---|
| Main hoop (steel only) | A | | Front bulkhead | B |
| Front hoop | A | | Front bulkhead support | C |
| Shoulder harness bar (steel only) | A | | Front bulkhead diagonal (IA) | C |
| Shoulder bar bracing | C | | Front hoop braces | B |
| Main hoop braces (steel only) | B | | Side impact, straight | B |
| Main hoop brace supports | C | | Bent upper side tube | D |
| Lap and sub belt tubes | B | | Battery mounting and protection | B |
| Rear bulkhead, <= 100 mm from battery | B | | Rear bulkhead, > 100 mm; other HV protection | C |

### 5.3 Material, bends, joints

| Rule | Requirement | For our design |
|---|---|---|
| F.3.4.2 | Any steel is calculated the same: E 200 GPa, Sy 305 / Su 365 MPa; welded Sy 180 / Su 300 MPa | 4130 buys no rule credit over 1020 DOM. 1020/1026 DOM is cheaper and easier to weld |
| F.3.4.3 | Inserts for holes: wall thicker than the tube, OD smaller than the tube, **welded at both ends** | Every bolt through a regulated tube gets a sleeve |
| F.3.4.4 | Structural weld shape must not be changed mechanically: **no grinding welds flush** | New in 2027 |
| F.5.2.1-2 | Bend radius (centreline) >= 3 x OD: >= 76.2 mm for 25.4 mm tube; no crimps | Specify 3 in CLR minimum, 3.5 in better |
| F.5.2.3 | Any bent tube outside the hoops needs a support tube at the furthest point of the bend, to a node, same size, within 30 deg of the bend plane | Use straight tubes only, except the hoops |
| F.5.2.4 | Multi-piece members mitred together, no open ends | - |
| F.5.3 | Holes >= 4 mm declared; inspectors may ask for a 4 mm inspection hole or use ultrasound. Open ends capped or plugged except hoop bottoms | - |
| F.5.4 | Structural bolts: through bolt and nut, no blind or bonded; edge distance >= 1.5 x hole diameter | - |
| F.1.17, SES | Upper, lower and diagonal members form triangles everywhere; quadrilaterals fail. Tubes under 25 mm OD or 1.2 mm wall are ignored. No opening below upper side tube height may pass a 254 mm ball | Applies to front support, side, main brace support, rear |

### 5.4 Main hoop

| Rule | Requirement |
|---|---|
| F.5.8.1-2 | One uncut steel tube, from lowest frame member up, over and down to lowest frame member |
| F.5.8.3 | Side view: above the upper side tube < 10 deg from vertical. Below: may lean forward any amount, <= 10 deg rearward |
| F.5.8.4 | Legs >= 380 mm apart inside, at the bottom tubes |
| F.5.6.3 | Any bend below the braces must be triangulated at a side-view node |
| F.5.9.2-3 | Two braces. Vertical hoop: braces either way; hoop leaning back: braces behind; leaning forward: braces ahead |
| F.5.9.4-6 | Braces join <= 160 mm below the top (as high as possible), >= 30 deg included angle, straight, no crossed X |
| F.6.6 | Lower end of each brace supported to the main hoop by an upper member (to the upper side tube node), a lower member (to the lower side tube node) and full triangulation. **Brace must be mitred to the lower support tube** |
| F.5.11 | No motor, battery or suspension mounts on the braces or on the hoop above other nodes. Outside items: one free-rotating bolt at the brace node. Allowed inside: head restraint, switches, buttons, MSD |
| F.5.12-13 | If braces are removable: double lug (>= 4.5 mm steel lugs and cap, 10 mm grade 9.8 or 3/8 grade 8 bolt) or sleeved butt (sleeve >= 75 mm long, >= 2.0 mm wall, 6 mm grade 9.8 or 1/4 grade 8). Rod ends not allowed. **Weld them on and skip this** |

### 5.5 Front hoop and front end

| Rule | Requirement |
|---|---|
| F.5.7.3 | Front hoop goes to the lowest frame member both sides; may be more than one piece if triangulated |
| F.5.7.4 | Its top is not lower than the top of the steering wheel **at any wheel angle** |
| F.5.7.5 | Its rear face is <= 250 mm ahead of the front of the wheel rim, on the centreline |
| F.5.7.6, F.6.3.5 | Above the upper side tube < 20 deg from vertical. If it leans **back** more than 10 deg, add rearward braces |
| F.5.7.8 | No concave section across the top (should) |
| F.6.3 | Two straight braces, <= 50 mm below the top, going forward to the front bulkhead or a triangulated node, not pointing at the driver |
| F.6.2.3 | Front bulkhead support each side: upper, lower and diagonal. Upper member <= 50 mm below the top of the bulkhead; meets the front hoop no more than 50 mm below the top of the upper side tube. If more than 100 mm above it, extra triangulated load path back to the main hoop |
| F.8.2 | Anti intrusion plate: steel >= 1.5 mm or aluminium >= 4.0 mm. Welded: reaches tube centrelines, welds >= 25 mm, weld to gap >= 1:1. Bolted: covers the full outside outline, **>= eight 8 mm (5/16) critical bolts**, >= 50 mm apart, 15 kN each |
| F.8.4.3 | Bulkhead outside bigger than **400 x 350 mm** needs a diagonal (Size C) or a physical test. The 25 mm margin note on the 2012 attenuator drawing is older; the 2027 rule governs. CALC: the foam base (356 x 305 mm) fits a 400 x 350 bulkhead, so no diagonal is needed if we stay at or under that |
| F.8.5.6-7 | Attenuator centred; its bottom **leading** edge <= 175 mm above the bottom of the lower side tube; standard foam may be mounted either way round |
| F.8.6.1 | Ahead of the plate only the attenuator, bolt heads (nuts at the back) and light nose. Front wing must slide aft past it |
| F.8.6.3, FAQ 368 | Pedals **and their mounts**, at full travel and adjustment, >= 25 mm behind the plate, bulkhead and diagonal. **Pedal box must not bolt to the front bulkhead tubes** |
| F.5.14 | Steering rack above or below the frame needs a protecting structure (Size C). Keep the rack inside the frame |

**Standard foam attenuator** [IA], drawing FSAE-IA-12, "Impax 700" foam: base 14.0 x 12.0 in (355.6 x 304.8 mm), 10.0 in (254 mm) long, sides taper 16.7 and 21.8 deg. CALC: front face about 203 x 102 mm.
- Bonded to the plate over its **whole** base (F.8.5.3), bond > 95 kN. CALC: 95 kN over 0.108 m2 = 0.88 MPa; the SES halves glue strength (F.5.5.3), so use a glue good for >= 1.8 MPa on foam and metal.
- CALC: mounted flat, the front face starts 102 mm above the base bottom, so the base bottom may be at most **73 mm** above the bottom of the lower side tube.
- Counted peak load 95 kN; attenuator plus anything else ahead of the plate <= 120 kN (40 g on 300 kg) (F.8.7, F.8.8).
- Keep the purchase receipt (F.8.8.3).

### 5.6 Side impact and shoulder bar

| Rule | Requirement |
|---|---|
| F.6.4.3-6 | Each side: upper, lower and diagonal, fully triangulated between front and main hoop. Lower joins the bottoms of the hoops. Upper tube's top edge wholly between 290 and 345 mm above the bottom of the lower tube |
| F.6.5 | Shoulder bar: one uncut steel Size A tube, both ends to the main hoop, loaded only by belts (firewall, seat, head restraint and light bodywork may attach). If bent: brace each bend with Size C to the hoop, >= 30 deg. **Make it straight** |
| SES "future" | 2028 proposals: belt cross tubes Size A, a lengthwise tube behind the shoulder bar, lap mounts 400 mm apart. Cheap to do now |

## 6. Steering, pedals, brakes

| Rule | Requirement | For our design |
|---|---|---|
| V.3.2.1-3 | Mechanical, rigid linkage; no cables, belts or electric steering | - |
| V.3.2.4 | Positive steering stops before lock-up or tyre contact | On the rack |
| V.3.2.5 | Free play < 7 deg total at the wheel | Good universal joints, tight splines |
| V.3.2.7 | Column joints mechanical and visible; no glue-only joint | Weld or cross-bolt the column |
| V.3.3 | Quick release usable in gloves while belted; rim closed, near round or oval, **no concave parts** | No flat-bottom with inward curves, no butterfly |
| T.1.4.1 | Accelerator returns to 0 %, positive stop so sensors are not overloaded | - |
| T.3.1 | One pedal, all four wheels, able to lock all four; two separate circuits, each with its own reservoir; two wheels still brake after any leak; no brake by wire; no bare plastic lines; nothing below the frame in side view; shielded from the chain | Two master cylinders with balance bar. One rear brake on the limited slip differential is allowed |
| T.3.2 | Pedal steel or aluminium; pedal, box and mounts take **2000 N** | Check the bought box's rating and our mounts at 2 kN x pedal ratio |
| T.3.2.4 | First 90 % of brake travel may be regen only; the rest works the hydraulics | Leave regen on the brake pedal out |
| T.3.3 | Brake over-travel switch: mechanical push-pull, push-rotate or flip switch, **latches off**, opens the shutdown circuit, carries its current directly, driver cannot reset it, no software | Push-off button behind the pedal, with a hard stop so it is not crushed |
| T.3.4 | Brake light: red on black, rectangular/triangular/near round, >= 15 cm2, on the centreline, between wheel centre and shoulder height, visible in bright sun. LED spacing <= 20 mm, single row >= 150 mm long | - |

Our four-wheel lock test: IN.14.3, see section 14.

## 7. Drivetrain guards, motor, cooling, fasteners

| Rule | Requirement | For our design |
|---|---|---|
| T.5.2.1-5 | Chain or belt covered by a solid (not perforated) scatter shield, from drive to driven sprocket, starting and ending no higher than level with the **lowest point of each sprocket**; bottom covered too if brake, control or electrical parts are below; gaps < 3 mm | Wraps the front of the motor sprocket too |
| T.5.2.7 | Chain: **steel >= 2.66 mm (0.105 in), no alternative**, width >= **3 x chain width**, centred, stays aligned | Use 3.0 mm (or 12 gauge, 2.66 mm nominal: measure it). EST: a 520 chain is about 17-20 mm over the pins, so 51-60 mm (use the bought chain's drawing) |
| T.5.2.8 | Non-metallic belt: aluminium >= 3.0 mm, width >= 1.7 x belt | Lighter option if belt drive |
| T.5.2.9 | Shield bolts >= 6 mm critical fasteners | - |
| T.5.2.10 | Finger guards on parts that spin while the car is still; no 12 mm hole | - |
| T.5.3 | Motor: case aluminium >= 3.0 mm or steel >= 2.0 mm. If the case rotates or has openings: extra shield, aluminium or steel >= 1.0 mm | **Outrunner motors need the extra shield.** Ask the maker for case thickness |
| T.5.5 | No leaks at 45 deg. Two holes >= 25 mm dia at the lowest floor point (and behind the driver ahead of any liquid source); no absorbent or open trays | - |
| T.5.6 | Catch cans: coolant (and lubrication) 10 % or 0.9 L; differential or gearbox vent 10 % or 0.5 L; take boiling water; behind the firewall, below shoulder height; not held by ties or tape; coolant can vent hose >= 3 mm bore to the chassis bottom | None needed for air cooling and a sealed differential |
| T.8.2 | **Critical fasteners** (suspension, steering, brakes, belts, structure, battery mounts, shields): >= grade 5, metric 8.8 or AN/MS; hex or socket cap head only, **no button, countersunk or low heads**; >= 2 threads past the nut | Standardise on 10.9 or AN bolts |
| T.8.3 | Positive locking: safety wire, cotter pin, nylon nut (<= 80 C), all-metal lock nut. Thread glue, lock washers and nylon patches do **not** count | All-metal nuts near brakes. New nuts each time |
| T.8.4 | Jam nut on every adjustable rod end | - |

## 8. Battery (tractive battery)

### 8.1 Electrical limits and parts

| Rule | Requirement | For our design |
|---|---|---|
| EV.5.1.1 | Module: <= 120 V DC, <= 6 MJ (max voltage x nominal Ah), <= 12 kg | CALC: 6 MJ = 1.667 kWh. A 6 kWh pack needs >= 4 modules, even if its total voltage is under 120 V |
| EV.5.2.1, .5 | Every part and **every wire in the container, low voltage too**, rated for the maximum pack voltage | - |
| EV.5.2.2-3 | Poles insulated from a metal box; insulation protected from bolts; nonflammable insulation (not air) between modules and **on top of** each module | Nonflammable = metal or UL94-V0 / FAR25 (F.1.18) |
| EV.5.2.4 | **No solder** in the high current path (sense wires may be soldered) | Welded or bolted |
| EV.5.3 | Maintenance plugs split the pack into legal modules, breaking **both poles** of each module; removed by hand without tools or taking anything else out; cannot be fitted wrongly; positive lock; insulated outside | One plug per module link; contactors do not count |
| EV.5.4.1-2 | >= 1 main fuse and >= 2 isolation relays in the container, normally open, one in **each pole** | - |
| EV.5.4.3 | Relays open = no high voltage outside, and full galvanic isolation across each relay, connected circuits included | Voltage sensing across a relay must itself be isolated |
| EV.5.4.4 | Relays and fuses separated from the cells by nonflammable insulation | Separate relay compartment |
| EV.5.4.5 | Relays may be held closed <= 250 ms after shutdown | Do not need it |
| EV.7.6.3, .5 | Each parallel cell has its own fuse. Unrated fusible links allowed only if: series main fuse <= 1/3 of the sum of the links, BMS detects an open link and shuts down, link rating documented | **Reason to prefer a single string of big cells, or bought modules with documented links.** Tests in [FL]: 16 samples, 4 current levels |
| EV.8.4.1, .3 | BMS measures every series cell group; fuse in each sense wire **at the cell tab**, rated >= module voltage | - |
| EV.8.5 | BMS measures >= **20 %** of cells, evenly spread, on the **negative terminal** or its busbar < 10 mm from the weld; limit = lower of datasheet and **60 C** | Bought modules must have sensors in the right place. Check before buying |
| EV.8.3 | BMS works when driving and charging; isolated at each module boundary; no balancing with the shutdown circuit open; trips on voltage, blown sense fuse, temperature, lost reading, own fault | - |
| EV.5.7 | Voltage indicator on the pack: driven and powered **directly** by the voltage on the car side of the relays, no software; ON at >= 60 V, OFF below 50 V; labelled "High Voltage Present"; works with the pack out of the car | Small hardware circuit |
| EV.4.3.6 | Labels: ISO 7010-W012 triangle >= 100 mm side, seen from all angles and with the lid off; "Always Energized"; "High Voltage" | - |

### 8.2 Container structure

| Rule | Requirement | For our design |
|---|---|---|
| F.10.2.1 | Floor: steel >= 1.25 mm or aluminium >= 3.2 mm | - |
| F.10.2.2 | Outer walls, **inner walls**, covers and lids: steel >= 0.9 mm or aluminium >= 2.3 mm | **CALC:** steel 0.9 mm = 7.1 kg/m2, aluminium 2.3 mm = 6.2 kg/m2. Steel folds and welds easily |
| F.10.2.3 | Walls surround and separate **each module** and reach a lid: a six sided box per module | - |
| F.10.2.5 | All walls joined to floor and to each other: welds >= 25 mm long, weld to gap >= 1:1, or bolts/bond of equal strength | Fold and stitch weld |
| F.10.1.6 | No pop rivets (should not); open-end ones prohibited ([SES]) | - |
| F.10.2.6 | Lids bolted with positive locking | - |
| F.10.3.1 | Module structure protects cells at **40 g** lengthwise, **40 g** sideways, **20 g** vertical, without counting the box or cells | Module frame checked as columns in the SES at 60 C properties |
| F.10.3.2-3 | Each module mechanically fixed to the box (the lid is not a fixing), same loads, positive locking | CALC: 12 kg at 40 g = 4.7 kN, at 20 g = 2.35 kN per module |
| F.10.4 | Openings <= 25 % of each module face; air holes round, <= 10 mm (should), no line of sight to the driver even with the firewall off | - |
| EV.4.3.1-5 | Removable, closed at all times on and off the car; sealed modules need a path to a relief valve, not aimed at the driver | Vent facing rear and down |

### 8.3 Mounting and position

| Rule | Requirement | For our design |
|---|---|---|
| F.11.1.1, .3 | Pack inside the primary structure; pack, motor and controller below shoulder belt height | Behind the seat, low, between main hoop and motor |
| F.10.5.2 | Mounts on the major structure, **between two triangulated nodes**, max two per tube span, not on the shoulder bar, main hoop braces or upper main hoop. Size B tubes | - |
| F.10.5.6 | **Corner method:** >= 8 mounts, one per corner of the module block, each <= 50 mm from the corner, each taking 1/4 of pack mass at 40 g | CALC: 45 kg pack = 4.4 kN per mount |
| F.10.5.7 | **Load method:** 4 / 6 / 8 / 10 mounts for < 20 / 20-30 / 30-40 / > 40 kg, each **15 kN** in any direction | Corner method needs far less strength; the SES says to use it |
| F.10.5.8 | Bolts count in shear on the minor diameter if threaded there; >= 50 mm apart; no gap between bracket and module structure beyond the wall. Critical fasteners | - |
| F.11.2.1-3 | Side protection equal to side impact structure (Size B, triangulated), up to the upper side tube height or the top of the pack, whichever is lower. The box itself does not count | Continue the side structure behind the main hoop |
| F.11.4.2 | >= 25 mm clear to side and rear structure and other hard parts (should; the SES checks it) | Leave 25-30 mm round the cells |
| F.11.3 | **Rear bulkhead**, vertical, behind all inboard high voltage parts, top edge 290-345 mm above the lower side tube bottom, triangulated to the main hoop, with a diagonal or X in rear view (differential mounts may do this). Size B if <= 100 mm from the pack, else C | The motor must sit ahead of this plane. Big effect on the rear frame: draw it first |
| F.11.1.4, F.11.2.4 | All other high voltage parts inside the rollover envelope or behind Size C protection; below 350 mm from the ground they also need side protection | - |

## 9. Motor, controller, throttle, power

| Rule | Requirement | For our design |
|---|---|---|
| EV.3.3.1, EV.3.4.1 | <= 80 kW; a breach is >= 100 ms continuous, or on a 500 ms average | 30-60 kW target is well inside |
| EV.3.1.1 | Motor must not drive the car backwards | Disable reverse in the controller and state it |
| EV.3.1.3 | Any electronics may only **reduce** the driver's torque request | - |
| EV.3.3.3 | No regeneration between 0 and 5 km/h | Controller setting |
| EV.4.2 | Motor only through a controller | - |
| T.4.2.1 | Accelerator pedal: **two return springs, each able to return it alone**; sensor springs do not count | Check the bought pedal box |
| T.4.2.2-3 | Two electrically separate pedal sensors, different slope and/or offset, outputs >= 10 % apart in pedal travel at any pedal position over 10 %, pull resistor so an open wire reads 0 % | Example: 0.5-4.5 V and 0.25-2.25 V pair, check in the [ESF] torque tab |
| T.4.2.4-5 | Sensors differ by > **10 %** for > **100 ms**: motor power stops completely | - |
| T.4.2.7, .9-10 | Each sensor can be unplugged for test; open or short (for example < 0.5 V or > 4.5 V) counts as a fault | One connector per sensor |
| T.4.3 | Brake sensor (pressure or position) sent directly to the controller; fault > 100 ms stops the motor | Pressure sensors in both circuits |
| EV.4.7 | Brake on **and** accelerator > **25 %**: motor off at once, stays off until accelerator < **5 %**, whatever the brake does | Software in the vehicle controller is allowed here |
| EV.10.6 | Ready to drive only when: high voltage on, brake pressed and held, **and** a separate driver action (start button). After any shutdown, repeat it | - |
| EV.10.7 | Sound once for 1-3 s, >= 80 dBA fast, measured within 2 m; no music, voices or animals | - |

## 10. Shutdown system

### 10.1 Series order (figure after EV.8.1.7; picture `figs/sdc-106.png`)

Low voltage battery (minus to chassis) -> fuse -> **GLVMS** -> BSPD -> IMD -> inertia switch -> cockpit, left and right buttons -> BMS -> brake over-travel switch -> **TSMS** -> MSD interlock -> other interlocks (energy meter loop, every outside high voltage connector) -> both isolation relay coils and the precharge relay (through precharge control).

| Rule | Requirement |
|---|---|
| EV.8.1.2, .3, .6 | The circuit itself carries the relay coil current, on the **high side**. Buttons, over-travel switch, both master switches and interlocks carry it directly, no logic in between |
| EV.8.1.4-5 | BMS, IMD and BSPD each have their own **normally open** output stage, fully independent; a fault must not feed power back into the circuit |
| EV.8.2.2 | On opening: battery current stops at once, high voltage falls to <= 60 V in <= **5 s**, motor spins free with no torque |
| EV.8.2.3 | After BMS, IMD or BSPD trips: latched off, reset only by a person **at the car**, never by the driver; buttons or TSMS must not clear it |
| EV.8.9.2 GLVMS | Rotary, direct acting, cuts all low voltage; red circle > 50 mm; label "LV". Must be the first switch |
| EV.8.9.3 TSMS | Rotary, direct acting, last switch before the relays (interlocks and precharge may follow); orange circle > 50 mm; label "TS" and W012 triangle; can be **locked in OFF** |
| T.9.3 | Both on the driver's **right**, near the main hoop, shoulder height, reachable from outside, rigidly mounted; axis level and across the car; ON = horizontal, ON and OFF marked; red key removable only in OFF |
| EV.8.10 | Three push-pull or push-turn emergency buttons that hold. **Side: >= 40 mm**, one each side behind the main hoop near the brace joint, not on bodywork. **Cockpit: >= 24 mm**, next to the wheel, reachable belted in. Each with the electrical symbol (red spark on white-edged blue triangle) |
| T.9.4 | Inertia switch mandatory: resettable automotive crash sensor, rigid mount, trips at 8-11 g lengthwise, latches, removable for a shake test; driver may reset it |
| EV.8.8 | Interlock loop opens the circuit when any outside high voltage connector or the MSD is unplugged; interlock wiring may share the high voltage connector |
| EV.5.5 MSD | Hand-pulled disconnect of one or both poles: visibly open, > **350 mm** above ground, seen from behind the car, <= 10 s by an untrained person, no tools or bodywork off, no pull cord, marked "MSD". The energy meter does not count as one. Must stay finger-safe when out |

### 10.2 BSPD (brake system plausibility device), EV.8.7

- Standalone, **non-programmable** circuit, in addition to the EV.4.7 software check.
- Opens the shutdown circuit when hard braking **and** battery current worth >= **5 kW** at nominal voltage last more than **0.5 s**. CALC trip current: 50.0 A at 100 V, 45.5 A at 110 V, 41.7 A at 120 V, 38.5 A at 130 V nominal. Set the trip lower by the sensor's error.
- The [TF-E] test expects shutdown within 0.5 s of the condition while the rule says "more than 0.5 s": **set the delay just under 0.5 s, for example 0.40-0.48 s (EST)**, long enough to ignore noise.
- Also opens on an open or shorted wire on any sensor input. Then latches (EV.8.2.3).
- "Hard braking" has no number in the rules: choose a pressure below wheel lock and write it down.
- Built-in test: a wire or coil round the **real** current sensor, to two 4 mm shrouded jacks, not red or black, marked CS+ and CS-. [VID22] advises 5-8 turns. CALC: 8 turns, 45.5 A trip = 5.7 A from a bench supply.

### 10.3 IMD (insulation monitor), EV.8.6

- Must be on the approved list, FAQ 329 (updated 24 Oct 2026): **Bender IR155-3203, IR155-3204, iso165C-1, iso175**. Not approved: Bender iso165C, Sensata/Sendyne SIM100MOD and SIM100MLP, Orion BMS's own detector.
- Trip >= 500 ohm/V of maximum voltage. CALC: 126 V = 63 kohm, 147 V = 73.5 kohm, 151 V = 75.5 kohm. A 100 kohm setting covers any pack up to 200 V.
- No programmable logic in the path from IMD to relay. Trips on low insulation and on its own failure.
- FAQ 387: it may show a fault for a few seconds at start-up. Its cockpit light may be on then, but the red roll-hoop light must **not** flash: add a start-up blanking for that light.

### 10.4 Precharge and discharge, EV.5.6

- Precharge in the pack: >= 90 % of pack voltage before the second relay closes, confirmed by **measured voltage**, not a timer; supplied from the shutdown circuit; **mechanical** relay; no PTC resistor. CALC: 90 % takes 2.3 x R x C.
- Discharge: active whenever the shutdown circuit is open (normally closed relay, coil fed from the shutdown circuit); must still work with the MSD pulled; **no fuse**; no PTC; survives full voltage for 15 s. CALC: from 126 V to 60 V in 5 s needs R x C <= 6.7 s; aim for <= 2 s.

### 10.5 Measuring points, EV.5.8 and EV.4.4.3

- Two red 4 mm shrouded jacks on the controller supply lines, "HV+" and "HV-", next to the master switches, under an insulated cover that opens without tools. One black jack "GND" beside them.
- 5 kohm in series with each (<= 200 V), **no fuse**. CALC: both shorted together at 151 V: 2.3 W total, 1.15 W in each resistor. Use >= 3 W parts rated for the voltage.
- [TF-E] expects 10 kohm plus the discharge resistor between HV+ and HV-.

## 11. Lights

| Light | Requirement (2027) |
|---|---|
| **Tractive System Status Indicator** (EV.6.1) | Two separate lamps near the top of the main hoop, above the Ready to Move light, inside the rollover envelope, seen from the front: **green on the driver's right, red on the left**. Bought: >= 130 mm2 lit each. No fault: green on, red off. BMS or IMD fault: green off, red flashing **2.5-5 Hz**, 50 % duty. Software allowed (FAQ 369), but a false red counts as a real fault |
| **Ready to Move Light** (EV.6.2) | **Two** amber lamps, one facing front, one rear, <= 150 mm below the top of the hoop, inside the envelope, seen from 1300 mm height anywhere within 2000 mm. DOT FMVSS 108 marker lamp >= **800 mm2** (was 1800). Flashes **0.66-1.33 Hz**, 50 % duty, at >= 60 V outside the pack; clearly off below 50 V. Low voltage supply, **hardware only, no software**, no other job |
| BMS and IMD lamps (EV.8.3.6, EV.8.6.6) | Red, in the cockpit, readable in sun, marked "BMS" and "IMD", stay on until reset |
| Lamp check (EV.6.3) | Status, Ready to Move, BMS and IMD lamps all come on together within 1 s of GLVMS on, for 2-6 s |

**Conflict:** the 2027 [ESF] template still asks for 2-5 Hz on the Ready to Move light. The rule text (0.66-1.33 Hz) governs. Set **1 Hz**. The three-colour "TSAL" beacon known from older or European rules is not what the SAE rules ask for now.

## 12. Wiring, insulation, grounding, boards

| Rule | Requirement | For our design |
|---|---|---|
| EV.7.1 | A 100 mm long, 6 mm probe cannot touch live parts; covers are rigid insulation, not bodywork; protect from water (IP65 recommended) | - |
| EV.7.2 | Insulation >= 90 C; tape or paint never the only insulation | - |
| EV.7.3.1-2 | Wires sized for **continuous** current, marked with gauge, temperature and voltage; >= 90 C | - |
| EV.7.3.4-5 | Outside boxes: **orange shielded cable** (shield grounded) or separate **orange insulating conduit**, anchored to take **200 N**. Nothing else on the car may be orange wire or conduit | The jacking bar is orange too, that is fine |
| EV.7.4.1, .3 | Current through real conductors, not steel bolts; no plastic in the clamped stack; positive locking on every high current bolt (thread glue and lock washers do not count; nylon patch allowed only into blind maker's threads) | Copper lugs face to face, all-metal lock nuts |
| EV.7.5.1-3 | High and low voltage fully isolated; none to the chassis; never in the same conduit or connector | - |
| EV.7.5.4 | The only low voltage parts allowed inside the pack box: relays, precharge/discharge, high voltage DC/DC, BMS, IMD, Ready to Move light circuit, energy meter, fans | - |
| EV.7.5.5 | In shared boxes: 90 C insulating barrier, or spacing: **< 100 V 10 mm; 100-200 V 20 mm**; > 200 V 30 mm. Wires tied so they cannot move closer | 20 mm for us |
| EV.7.5.7 | Shared circuit boards, table below. High and low voltage areas marked on the board | - |
| EV.7.6.1-2, .6 | Every circuit fused; DC rated >= system voltage; fuse <= rating of the wire; interrupt rating above the pack's short circuit current; a thinner branch > 150 mm long has its own fuse <= 150 mm from the source, **on both poles** in high voltage | Sense taps, IMD, DC/DC and indicator branches need two fuses each |
| EV.7.7 | Any conductive part <= 100 mm from high voltage (unless a firewall is between) and every firewall: < **300 mohm** at 1 A to low voltage ground; carbon < 5 ohm | Bond straps, bare metal contact, not through paint or anodising |
| T.9.2 | Low voltage battery: in the chassis, below shoulder belt height, fused at or below the cell limit, plus terminal covered; lithium in a rigid nonflammable case or a commercial replacement battery | 12 V LiFePO4 motorcycle battery behind the aluminium firewall |
| EV.4.4.1 | Low voltage system grounded to chassis, works with the pack out | - |

**Board spacing between high and low voltage** (EV.7.5.7, new in 2027, all layers):

| Voltage | Clearance | Creepage, bare | Creepage, conformal coated |
|---|---|---|---|
| 0-50 V | 1.0 mm | 4.0 mm | 1.0 mm |
| **50-150 V** | **1.0 mm** | **5.0 mm** | **1.0 mm** |
| 150-300 V | 1.5 mm | 10.0 mm | 2.0 mm |
| 300-600 V | 3.0 mm | 20.0 mm | 4.0 mm |

Design boards to 5 mm bare and also coat them. A 36-cell string of 4.2 V cells is 151.2 V full: that jumps to 10 mm. 35 cells (147 V) or fewer stays in the row.

## 13. Energy meter, charger, cart

| Rule | Requirement | For our design |
|---|---|---|
| EV.3.2, EM | SAE lends the meter at the event; the car carries its **receptacle** (modified Amphenol MSDXLF000F, sold by Playing With Fusion). All current passes through it, in the plus or the minus line (not mid pack), on the car side of the relays, with a sense wire to the other pole | Off event, an unmodified **Amphenol MSDXLM000** plug may bridge it (EM.2.2.1). Optional for a private car: fit the space, or wire the receptacle and use the plug |
| EM | Receptacle on the outside of a box panel; M6 screws max 8 Nm, M8 bolts max 13.4 Nm; low voltage 6-38 V, about 125 mA; CAN 500 kbit/s; must be sent max/min/average cell temperature on ID 0x60d (manual says "minimum rate 250 ms") | - |
| EV.9.2 | Charger isolated from the mains; metal case earthed; orange high voltage leads; connector live only when correctly mated; two TSMP jacks (5 kohm); emergency button >= 24 mm that latches | - |
| EV.9.3-4 | Charging shutdown loop: button, BMS and IMD, independent normally open contacts. On a trip: current stops at once, <= 60 V in <= 5 s, charger off until reset by hand | BMS and IMD must be alive while charging, so they live in the pack or the charger box |
| EV.12.5 (events) | Charge with the pack out of the car on the cart, someone present | At home: the SES suggests also allowing charging in the car |
| EV.4.10 | Hand cart: >= 2 wheels, carries the pack without tipping, pack fixed to it, brake on until held off (dead man) and able to stop it | Buildable from a bought cart |

## 14. Tests the finished car must pass

| Test | Pass |
|---|---|
| Insulation (IN.10.2) | 250 V tester (pack under 250 V) between each TSMP and ground: >= 500 ohm/V. CALC: 63 kohm at 126 V. [TF-E] adds the TSMP resistors |
| IMD (IN.10.1, TF-E) | Test resistor 50 % below the trip value from HV+ then HV- to ground: high voltage off in <= 30 s, then < 60 V in <= 5 s; stays off after the fault is removed; also with the charger |
| Every shutdown device (TF-E) | TSMS, GLVMS, each button, over-travel switch, interlock, inertia switch by shaking: each brings the TSMPs below 60 V in <= 5 s |
| Ground (EV.7.7) | < 300 mohm at 1 A on frame, firewall, boxes, motor, pedals |
| Pedal checks (TF-E) | Wheels off the ground: unplug each sensor in turn, no torque. Accelerator > 25 % plus brake: stops, and stays stopped until < 5 % |
| BSPD (EV.8.7.4) | Press brake, feed simulated current through CS+/CS-: trips, latches, driver cannot reset |
| Ready to drive | No motor response before brake plus start; again after a shutdown |
| Relay isolation (TF-E) | Maintenance plugs out: > 50 Mohm across each open relay |
| Tilt (IN.11) | No leak at 45 deg, does not roll at 60 deg |
| Rain (IN.13) | High voltage on, not ready to drive, wheels up, nobody in the car: 120 s of spray from any side and 120 s wait, IMD does not trip and still works after |
| Brakes (IN.14.3) | Speed up, **switch the tractive system off**, brake: all four wheels lock |
| Pedal | 2000 N on the brake pedal without damage |
| Wings, if fitted (IN.6.2) | About 200 N push: <= 25 mm movement, < 5 mm permanent |

## 15. Aero and bodywork, only if fitted

| Rule | Requirement |
|---|---|
| T.7.5 | <= 700 mm ahead of the front tyres, <= 250 mm behind the rear tyres |
| T.7.6 | Ahead of the front axle: within the outside of the front tyres. Between axles: inside the line joining front and rear tyre outsides. Behind the rear axle: inside the **inner** faces of the rear tyres and behind the head restraint |
| T.7.7 | Rear zone <= 1200 mm high; elsewhere <= 500 mm; ahead of the front axle and outboard of the tyre inner faces <= 250 mm. Bodywork height is free between the axles within 400 mm of the centreline |
| T.7.1 | No fans or skirts. Forward edges: radius >= 5 mm horizontal, >= 3 mm vertical |
| T.7.2.3-4 | Nose and forward body edges radius >= **38 mm** over >= 45 deg. No holes into the cockpit from the front except round the suspension |

Suggest no wings on the first build.

## 16. Equipment

| Rule | Requirement |
|---|---|
| VE.2.1 | **Jacking bar** at the rear: orange round tube 25-30 mm OD, level and across the car, lower half exposed >= 280 mm, free from behind >= 300 mm, >= 75 mm above ground, seen from 1 m behind. With its underside lifted to 200 mm the wheels hang clear at full droop. Carries the car's weight |
| VE.2.2 | Removable push bar at the rear, for two people standing, can also pull and stop the car |
| VE.2.3 | Two dry chemical extinguishers, >= 0.9 kg (2 lb), with gauge, >= **10BC** (Canada). No AFFF or halon; class D units are not allowed at events ([TF-V]). **A hand-held extinguisher must not be mounted on the car.** A bought on-board system may replace the one that follows the car |
| VE.3.2 | Closed face helmet with its own visor: Snell K2015/K2020, M2015/M2020/M2025, SA2015/SA2020/SA2025, SFI 31.1/2015 or 41.1/2015, or FIA 8859-2015 / 8860-2010 or newer |
| VE.3.3 | One-piece suit SFI 3.2A/5, 3.4/5 or FIA 8856; fire-resistant balaclava, socks, gloves (not all leather); shoes SFI 3.3 or FIA 8856; bought **arm restraints** |
| VE.2.5 | Cameras (relevant to filming): safe mount, > 0.25 kg held at two points, **none on the helmet**, no tube clamps on the main hoop or braces, use a tab at the brace node |
| EV.12, IN.5.1 | Safety glasses, insulated tools, high voltage gloves tested within 12 months, two insulating blankets, TSMS locked off during any work |

Not needed for a private car: numbers 150 mm high (VE.1.1), school name, SAE logo, 250 x 200 mm sticker space, transponder.

## 17. What most often fails

No ranked failure statistics were found from SAE (**NOT FOUND**). What is documented:

**Official, SAE list "Common Mistakes from 2021 Inspections" [VID22]:**
1. BSPD test faked in software; no wire round the real current sensor (EV.8.7.4-6).
2. Measuring points wrong colour or unlabelled (EV.5.8.3, EV.4.4.3). That sheet says orange; the 2027 rule is **red** and black.
3. Energy meter hanging on its wires.
4. High and low voltage areas of boards not marked, spacing not shown (EV.7.5.7-8).
5. IMD not working while charging (EV.9.4).

**SAE's 2027 SES notes and FAQs (repeated reviewer warnings):** belts on the side diagonal, mounts too high, lap and sub sharing an eye; welds ground flush; pedal box on the front bulkhead (FAQ 368); battery mounts on unsupported wall or tube; non-triangulated quadrilaterals; false red status light at start-up (FAQ 369, 387). For the rain test: no upward-facing connectors, drip edges, drain holes, modules raised off the box floor, coated vertical boards.

**Design judges** (https://www.designjudges.com/articles/how-to-get-a-good-tech-number, unofficial): most structure rejections come from missing information; car not matching its documents.

**Team wiki** (https://fswiki.us/Scrutineering, unofficial, mostly from petrol cars): gaps in the firewall / line of sight to the driver is named the most common fault; then critical fasteners (no positive lock, nylon nuts near heat, bolts too short; one bad bolt means all get checked); belts threaded wrongly; chain shield narrower than 3 x or missing in front of the front sprocket; sharp or wobbly aero.

**Student guide** (https://quaggalab.fyi/posts/fsae-shutdown-circuit-guide, unofficial): BSPD with a microcontroller; reset within the driver's reach; discharge slower than 5 s; discharge relay not normally closed; interlocks that do not open the loop.

## 18. Conflicts and gaps to settle

1. **Ready to Move flash rate:** rule 0.66-1.33 Hz, ESF template 2-5 Hz. Use 1 Hz.
2. **BSPD delay:** rule "more than 0.5 s", 2026 test sheet "shut off in 0.5 sec". Use just under 0.5 s.
3. **Fire extinguisher in the brief:** a hand-held one may not ride on the car. Either it stays with the crew or buy a fixed system (dry chemical, no AFFF).
4. **Bought battery modules** must prove: <= 6 MJ and <= 12 kg each, temperature sensors on >= 20 % of cells at the negative terminal, sense fuses at the cell tab, a fuse per parallel cell, a frame good for 40/40/20 g, UL94-V0 insulation. Most off-the-shelf modules will miss at least one: ask before choosing.
5. **IMD is limited to four Bender models.** Cheaper monitors are out if the car is to follow the rules.
6. **Pack voltage:** <= 120 V full does not avoid modules (6 MJ and 12 kg still split it), but <= 150 V full keeps board creepage at 5 mm, and the 20 mm air spacing applies from 100 V.
7. **Rear bulkhead and side protection** around the pack and motor add a full extra frame bay compared with a petrol car.
8. **2028 changes announced** for driver belts ([DJ27]): Size A belt cross tubes, 400 mm lap spacing, a lengthwise tube to the shoulder bar.
9. No number exists in the rules for: "hard braking" threshold, firewall thickness, floor thickness, chain guard mounting strength. Our choices, to be written down.
