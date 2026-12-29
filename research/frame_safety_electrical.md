# Frame material, safety gear, body, low voltage hardware, cost and law

Electric car (EV class). Rules used: **Formula SAE Rules 2027 V1.0** [R27]. Everything read on **28 Dec 2026**.

How to read this file:

- **[P]** = I opened the page or document and read the value there.
- **[S]** = value seen only in a search result extract, because the shop's page refused automated reading. **Check these before ordering.**
- **EST** = my estimate. **CALC** = computed here. **NOT FOUND** = searched, no source.
- Money: 1 USD = 1.4339 CAD, 1 EUR = 1.5350 CAD, 1 GBP = 1.8346 CAD (Bank of Canada, 24 Dec 2026, https://www.bankofcanada.ca/valet/observations/FXUSDCAD,FXEURCAD,FXGBPCAD/csv?recent=2) [P]. Prices are before tax, duty and freight.
- Not here (another file): motor, cells, BMS, insulation monitor, isolation relays, fuses, high voltage cable, charger. The rule checklist itself is in `rules.md`.

## 1. Choices in one table

| Item | Choice | Why |
|---|---|---|
| Tube | 4130N round, inch sizes: 1.0 x 0.095 (A), 1.0 x 0.065 (B), 1.0 x 0.049 (C) | Smallest common sizes that pass; one bend die |
| Tube source | **Notched and bent kit from VR3 Engineering (Ontario)**; backup: raw tube from Aircraft Spruce Canada | VR3 publishes FSAE documents and takes one-off jobs |
| Bends | 3.25 in centreline radius on 1.0 x 0.095 and 1.0 x 0.065 | VR3's 2.64 in die breaks the 3 x OD rule |
| Welding | TIG, ER70S-2 or ER80S-D2 | Usual practice for walls under 0.120 in |
| Impact attenuator | Bought standard foam FSAE-IA-12, 660 EUR | No test needed, only a receipt |
| Front bulkhead | Outside size no more than 400 x 350 mm | Avoids the extra diagonal |
| Seat back | 30 degrees or less from vertical | Avoids the reclined harness rule |
| Harness | Sabelt CCA622FNUN6, FIA 8853-2016, 341.67 EUR, with a HANS | Lap belts have adjusters |
| Low voltage battery | 12 V, 12 Ah **AGM** motorcycle type | No lithium casing or paperwork rules |
| Shutdown buttons | 5 of the same 40 mm turn-to-reset button | 3 on the car, 1 pedal over-travel, 1 charger |
| Battery box | 5052 aluminium, **0.125 in** outer walls and floor | Passes both FSAE and SCCA |
| Chain guard | **0.125 in 4130** plate | FSAE needs 2.66 mm steel, SCCA lists 1/8 in 4130 |

## 2. Frame tube

### 2.1 Which inch sizes pass

Minimums from F.3.4.1 [R27]. Section values are CALC from nominal size; density 7.85.

| Tube (in) | Area mm2 | Inertia mm4 | kg/m | Passes |
|---|---|---|---|---|
| *Size A minimum* | *173* | *11320* | | wall 2.0 mm |
| *Size B minimum* | *114* | *8509* | | wall 1.2 mm |
| *Size C minimum* | *91* | *6695* | | wall 1.2 mm |
| *Size D minimum* | *126* | *18015* | | OD 35 mm |
| 1.0 x 0.049 | 94.4 | 6907 | 0.741 | C |
| 1.0 x 0.058 | 110.7 | 7955 | 0.869 | C only |
| **1.0 x 0.065** | 123.2 | 8726 | 0.967 | B, C |
| 1.0 x 0.083 | 154.3 | 10547 | 1.211 | B, C. **Fails A** |
| **1.0 x 0.095** | 174.3 | 11637 | 1.368 | A, B, C |
| 1.0 x 0.120 | 214.0 | 13615 | 1.680 | A, B, C |
| 1.125 x 0.058 | 125.4 | 11550 | 0.985 | B, C |
| 1.125 x 0.083 | 175.3 | 15446 | 1.376 | A, B, C |
| 1.25 x 0.049 | 119.3 | 13898 | 0.936 | B, C. Lighter and stiffer than 1.0 x 0.065 |
| 1.25 x 0.083 | 196.3 | 21671 | 1.541 | A, B, C |
| 1.25 x 0.095 | 222.4 | 24088 | 1.746 | A, B, C |
| 1.375 x 0.049 | 131.7 | 18699 | 1.034 | B, C, D (the rule names it for D) |
| 1.5 x 0.049 | 144.1 | 24496 | 1.131 | B, C, D |
| 1.0 square x 0.065 | 156.8 | 14814 | 1.231 | B, C |

- 1.0 x 0.095 clears the area minimum by only 0.8 %. Measure the wall when it arrives.
- **4130 or 1020 makes no difference to the rules.** F.3.4.2 fixes one strength for any steel (305 MPa yield, 180 MPa welded) [R27]. 4130 is chosen because the thin sizes are easy to get and VR3 says plain C1008/C1010 clogs its cutter [P: https://www.vr3.ca/documents/VR3.cnctubenotching3.website%20(2).pdf].
- The 2027 equivalency sheet says **round tubes may not be welded or bonded to the anti intrusion plate**, a square bulkhead tube is preferred, and plates bolted through welded inserts on the centreline of Size B tubes count as passing 15 kN per bolt [P: SES27, F.8 tab]. This matters for the front bulkhead design.
- Holes of 4 mm or more in required tubes must be listed (F.5.3.1). Welded inserts need a thicker wall than the tube and welds at **both** ends (F.3.4.3). Do not grind welds (F.3.4.4).

### 2.2 Quantity and weight (EST, replace with the CAD cut list)

| Size | Used for | Length EST | Mass |
|---|---|---|---|
| A 1.0 x 0.095 | Main hoop, front hoop, shoulder bar | 5 m; buy 24 ft | 6.8 kg |
| B 1.0 x 0.065 | Side impact, hoop braces, bulkhead, belt tubes, battery protection | 16 m; buy 64 ft | 15.5 kg |
| C 1.0 x 0.049 | Bulkhead support, brace supports, other protection | 14 m; buy 56 ft | 10.4 kg |
| Total | | 35 m | **about 33 kg** before tabs |

### 2.3 Tube sellers

| Seller | Part, price | State | Notes |
|---|---|---|---|
| **Aircraft Spruce Canada**, Brantford ON, https://www.aircraftspruce.ca/catalog/mepages/4130tubing_un1.php | 4130 round. 1 x .049: 03-06200, **11.85 CAD**. 1 x .065: 03-06400, **12.50**. 1 x .095: 03-06500, **13.60**. 1 x .120: 03-06600, 21.50. 1-1/8 x .058: 03-07100, 13.80. 1-1/4 x .049: 03-07600, 20.50. 1-1/4 x .095: 03-07900, 17.50 | In stock, except **1 x .095 on back order** | [P] Sold per foot. Stock length and freight for long tube NOT FOUND |

If 0.095 stays on back order: 1.0 x 0.120 or 1.25 x 0.095 are in stock and also pass Size A.

### 2.4 Notched and bent kits

| Shop | What it does | Limits | Private buyer |
|---|---|---|---|
| **VR3 Engineering**, Ontario, (519) 273-6660, https://www.vr3.ca | Mills notches (no heat), bends, TIG welds, "labeled, packaged and ready to weld". Stocks 4130N 1.0, 1.25 and 1.375 OD in walls 0.035 to 0.120 | Round 0.188-2.0 in OD, wall 0.028-0.120 | [P] Says "prototyping and one-off projects" and "from 1's to 100's". Price only by quote: **NOT FOUND** |
| OSH Cut, Utah, https://www.oshcut.com/services/laser-tube-cutting | Laser cut tube with instant price, no minimum. 4130 in 1 x .049, .065, .083, .095; 1.25 x .049, .065, .083, .095 | Edge bevel up to 45 degrees; very shallow joints may not be possible | [P] Page only speaks of US delivery. **Canada: NOT FOUND** |
| SendCutSend | Tube cutting **is not taking new orders** (waitlist); only 1.00 x .095 of our sizes | Square cuts only | [P] Not usable now. Good for flat plates, see 2.6 |
| Cartesian Tube Profiling | Known FSAE supplier | Website did not answer | A 2010 forum post talks of 1,000 USD for cutting one FSAE frame [S: https://fsae.com/forums/archive/index.php/t-7038.html] |

**VR3 bend limits** (FSAE and Baja chart, Dec 2026, https://www.vr3.ca/documents/fsae.baja.bend.dies.20261209.pdf) [P]:

| Tube | Centreline radius | Between bends | Straight end |
|---|---|---|---|
| 1.0 x 0.095 and 1.0 x 0.065 | 3.25 or 5.88 in | 4.50 in | 3.00 in |
| 1.0 x 0.049 | 5.88 in | 4.50 in | 3.00 in |
| 1.25 x 0.065 | 4.41 or 5.96 in | 4.50 in | 3.50 in |
| 1.25 x 0.049 | 5.96 in | 4.50 in | 3.50 in |

- The general VR3 list also has a 2.64 in die for 1.0 x 0.095. **Do not use it:** the rule minimum is 3 x OD = 3.00 in (F.5.2.1).
- The two VR3 documents disagree on the straight end: 3.00 in on this chart, 4.50 in on the checklist. Design for 4.50 in.
- No notch may touch a bend.
- VR3 needs three files for a quote: 3D solid model (SolidWorks preferred, STEP accepted), a PDF drawing with a numbered balloon on every tube, and an Excel cut list. Inch sizes only. No weld gaps in the model [P: https://www.vr3.ca/documents/fsae.checklist.20260820.pdf].

### 2.5 Welding and jig

- Walls under 0.120 in normally need no preheat and no stress relief. The tube should be about 70 F (21 C) or warmer. ER80S-D2 gives the stronger weld; ER70S-2 is accepted (Lincoln Electric) [S: https://prodcd.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Welding-How-Tos/TIG-Welding-Chrome-Moly-Tubing].
- Miller's table gives ER70S-2 or ER80S-D2 under 0.125 in, and about 1 amp per 0.001 in of wall [S: millerwelds.com 4130 article]. So about 50, 65 and 95 A.
- ESAB prints a 400-500 F preheat for 4130 with no thin-wall exception [S]. It reads as general advice; Lincoln's thin-wall text is the one to follow. **Prove it with test coupons:** weld 3 joints per wall, cut and bend them.
- No Canadian price in stock was found for the filler. Aircraft Spruce ESAB Spoolarc 83 rod 03-00255 is 12.80 CAD but out of stock [P]. Do not buy RG60, which is gas welding rod.
- Practice (general shop knowledge, no source): flat steel table or two rails, uprights bolted from laser cut plates that index the two hoops and the front bulkhead, floor frame first, hoops second, tack everything, then weld in small steps on opposite sides.
- **This frame protects a life.** If the owner is not an experienced TIG welder, pay a certified welder. VR3 also welds in-house [P].

### 2.6 Laser cut plates and tabs

- Watch the gauges. Their stock [P] against the rules:

| Part | Rule | Buy | Trap |
|---|---|---|---|
| Anti intrusion plate | 1.5 mm steel (F.8.2.1; sheet says 0.060 in) | 4130, 0.063 in | Mild steel 0.059 in is short |
| Harness tabs | 1.6 mm and 15 kN per belt, 30 kN for two (T.2.4.3) | 4130, 0.125 in | Thin tabs fail the load |
| Chain guard | 2.66 mm **steel only** (T.5.2.7) | 4130, 0.125 in | Mild steel 0.104 in is short |
| Battery box floor | 1.25 mm steel or 3.2 mm aluminium (F.10.2.1) | 5052, 0.125 in | Mild steel 0.048 in is short |
| Battery box walls and lid | 0.9 mm steel or 2.3 mm aluminium (F.10.2.2) | 5052, 0.125 in outside; 0.090 or 0.100 in inside | See the SCCA rule in section 10.2 |

- The 2027 equivalency sheet accepts 0.090 in as 2.3 mm and 0.125 in as 3.2 mm [P].

## 3. Front crash protection

| Part | Data |
|---|---|
| **Standard foam attenuator, FSAE-IA-12** | Formula Seven, Italy, SKU FSAEPF90009, **660.00 EUR** without VAT, in stock, 1-2 weeks, 700 g, Dow Impaxx 700, certificate included [P: https://www.formula-seven.com/shop-products/impact-attenuator-t-12/] |
| Size | 10.0 in deep; faces drawn as 14.0 x 12.0 and 12.0 x 9.8 in; no changes allowed except radii [P: https://fsaeonline.com/content/FSAE_Spec_IA_TYPE_12.PDF]. A copy is in `rules_pdf/` |
| Mounting | **Glued, not bolted**, over the whole face; bond above 95 kN (F.8.5.3), glue values are halved (F.5.5.3). Peak force for the calculation: 95 kN |
| Glue | Loctite EA E-120HP, 4,300 psi shear, 50 ml 37.00 CAD at Perigee Direct [S]. EST 3 cartridges. Foam bond data NOT FOUND, so glue and pull a test piece |
| Plate to frame | Weld (each weld 25 mm or more, at least half the length), or 8 bolts of 8 mm or 5/16 in, 50 mm apart, 15 kN each |
| Diagonal | Not needed if the bulkhead is 400 x 350 mm or less outside (F.8.4.3) |
| Alternative | Standard honeycomb: one pre-crushed 5052 block 7.9 x 3.95 x 8.0 in, 3/16 in cell, 0.002 in foil, 375 psi [P: SAE drawing]. Peak only 60 kN, but **always** needs the diagonal. Plascore, price by quote: NOT FOUND |

Bottom front edge must be 175 mm or less above the bottom of the lower side tube. Pedals need 25 mm to the plate at full travel.

## 4. Driver restraint and padding

### 4.1 Harness

| Harness | Part, price | Verdict |
|---|---|---|
| **Sabelt Silver Formula 6-point, FIA 8853-2016** | CCA622FNUN6 (maker CFCI2350A622FU3F6), **341.67 EUR** (looks like without VAT), in stock [P: https://en.oreca-store.com/sabelt-silver-formula-6-point-harness-fia-8853-2016-black-cca622fnun6.html] | Choice. Pull-up lap adjusters, bolt-in ends (Pegasus 2021 catalogue) |
| Sabelt Steel Formula, same type | S622F; 275 USD in 2021 [P, old]; 510 at Fastracer, sold out [S] | Second choice |
| Schroth Formula 2x2, SCH-94620 | 479 USD in 2021 [P: https://www.pegasusautoracing.com/2021/022.pdf] | **Rejected:** no quick adjusters on the lap belt, breaks T.2.3.2 |

Three traps:

1. **All these formula harnesses are for use with a HANS only** [P: same catalogue]. The FSAE rules do not ask for a HANS, but this belt does.
2. **Reclined seat.** Past 30 degrees from vertical, T.2.3.1 also wants quick adjusters on the crotch belts or two sets of them. The looped formula crotch belts do not clearly have them. Keep the seat back at 30 degrees or less, or ask Sabelt.
3. **Expiry.** The Canadian autoslalom rules want SFI belts replaced 2 years after manufacture in Prepared and Modified classes. FIA belts follow the date on the label [P: ASN]. That favours FIA.

Mounting:

- Shoulder belts wrap the Size A bar, 175-235 mm apart, 10 degrees up to 20 degrees down.
- Lap belts 45-65 degrees upright (60-80 reclined). Lap and crotch belts never share one eye.
- Eyebolts: 7/16-20, one piece, from a harness maker, through a **welded insert**, at least 10 threads. Schroth torque: 7/16-20 = 40 Nm, 3/8 = 50 Nm, 5/16 = 25 Nm, and every anchor must hold 15 kN [P: Schroth EA 8.2, 2025]. Current eyebolt price NOT FOUND (EST 100 CAD for the set).
- Design for 2028 now: belt cross tubes in Size A, lap mounts about 400 mm apart [P: https://www.designjudges.com/articles/guide-to-2027-frame-rule-changes].

### 4.2 Seat, head restraint, padding

| Item | Part | Price |
|---|---|---|
| Seat insert | Kirkey 99300 poured two-part foam kit | 325 USD [S: jegs.com, pitstopusa.com] |
| Same, formula size | Totim F2/F3/Formula Renault kit | 499 USD [S: discoveryparts.com] |
| Seat pan | Own 0.040 in aluminium pan under the foam | EST 100 CAD |
| Alternative | Tillett T11 kart seat | 159.99 (GBP, not stated) or 249 USD [S]. Needs slots cut for the lap belts |
| Head restraint foam | BSCI EIS W50, SFI 45.2, 16 x 36 x **2 in**, BSC-EIS-W50-2.000, 8 in stock | **172.43 USD** [P: sriperformance.com]. Enough for two pads |
| Same, FIA type | CONFOR CF45 blue, 50 mm, FSAEPF80008 | 290 EUR, **out of stock** [P: formula-seven.com] |
| Roll bar padding for **1 in** tube | Kartek BSR1000P, SFI 45.1, 3 ft, 39 in stock. Buy 2 | **25.99 USD** each [P: kartek.com]. Thickness not listed; rule wants 12 mm |
| Same, second source | Jaz 690-007-01, 1 to 1-1/4 in tube, 5/8 in thick | Out of stock at one shop [S] |

Head restraint: padding at least 38 mm thick, 150 mm wide, 280 mm tall (or a smaller adjustable one), 25 mm or less from the helmet, holds 900 N rearward, fixed to the frame at top and bottom. Most roll bar padding sold is for 1.5 in tube and will not fit.

### 4.3 Driver gear

| Item | Rule | Example | Price |
|---|---|---|---|
| Helmet | Closed face with its own visor | RaceQuip PRO25 **SA2025**, Park Auto Motorsports | 459.99 CAD [S] |
| Suit | One piece, SFI 3.2A/5 or FIA 8856 | OMP Sport FIA 8856-2018 | 499 USD [S] |
| Gloves | Flame resistant, not all leather | RaceQuip 355; or OMP First FIA | 74.95; 139 USD [S] |
| Shoes | SFI 3.3 or FIA 8856 | Red Camel SFI 3.3/5 | 109 USD [S] |
| Balaclava | Flame resistant | Epic Racewear SFI 3.3 | 40.00 CAD [P: https://epicracewear.ca/product/balaclava/] |
| Socks, underwear | Socks required, underwear advised | - | EST 180 CAD; NOT FOUND |
| Arm restraints | Required, bought | Crow 11574, SFI 3.3 | 67.99 USD [S, price of the same model in another colour] |
| HANS | Needed by the harness | HANS III 30 degree | 569.95 USD [S] |

- **Buy a Snell SA helmet, not M.** FSAE accepts both, but the Canadian autoslalom rules refuse Snell M, SFI 41.1 and ECE helmets in cars with a roll cage [P: ASN 4.5.3].

## 5. Body, floor, firewall, guards

| Part | Rule | Choice and price |
|---|---|---|
| Nose | Forward edges at least **38 mm** radius over 45 degrees; must crush; wing or body tabs no more than 25 mm ahead of the plate | No ready-made FSAE nose for private buyers was **FOUND**. Shape a foam plug and lay up 2-3 layers of glass and epoxy |
| Glass cloth | - | BID 38 in wide, 01-00642, 16.95 CAD/yd, back order; sister cloth 01-00641, 20.50, in stock [P: aircraftspruce.ca/catalog/cmpages/rutan.php]. EST 12 yd |
| Epoxy | - | West System 105 from 86.91 CAD, 205 hardener from 57.08 [P: defender.ca] |
| Side panels | No openings into the cockpit ahead of the main hoop | 6061 sheet 0.020 in, 2 x 4 ft, 03-09950, 62.85 CAD [P], single curves only, quarter-turn fasteners |
| Floor | Solid, not brittle, feet to firewall, gaps under 3 mm | 6061 0.063 in, 2 x 4 ft, 03-30150, 146.75 CAD, in stock [P]. One sheet is only 1.2 m long, so buy 2 |
| **Firewall** | Rigid, sealed, **aluminium, grounded** (EV, T.1.8.4). No thickness is given | 6061 0.040 in, 2 x 4 ft, 03-31150, 95.75 CAD, in stock [P]. Buy 2. Overlap and seal joints, rubber grommets for every wire. Foil tape alone does not count |
| Heat | 25 mm air gap, or 8 mm insulation, plus 0.4 mm metal shield (T.1.6.3) | Applies to the whole tractive system |
| **Chain guard** | Steel 2.66 mm, solid, **3 x chain width**, centred, sprocket to sprocket, 6 mm critical bolts | 0.125 in 4130, cut and bent |
| Finger guards | Keep out a 12 mm object | Perforated sheet |

EST 500 CAD for body materials. The nose is the part that takes the most hand work.

## 6. Low voltage hardware

### 6.1 Battery and charger

| Option | Data | Rule effect |
|---|---|---|
| **AGM 12 V 12 Ah, YTX14 size (choice)** | Yuasa YTX14AH-BS 157.49 CAD, 7.7 lb [S: blackfootonline.ca]. MotoMaster Eliminator AGM-14-BS, 12 Ah, 5.4 kg, price NOT FOUND [S: canadiantire.ca] | No datasheet needed. A fuse at the battery is still needed (T.9.2.2) |
| Lithium, motorcycle type | Shorai LFX14L2-BS12, 275.99 CAD [S: fortnine.ca]. Its "14" may be a lead-acid equivalent; true capacity NOT FOUND | Allowed as an "OEM style replacement". Needs datasheet and aluminium firewall |
| Lithium, cheap block | WattCycle 12 V 20 Ah, 99.99 CAD, ABS case [S] | **Risky:** the case must be nonflammable (UL94 V-0 or metal). Not proven |

- Size check (EST): 100-150 W for relays, pumps, fans, controller and boards. 12 V x 12 Ah = 144 Wh, so roughly 40 minutes of use. Recompute when the other file fixes the loads. A converter from the main pack would remove this limit.
- 12 V is kept unless a chosen relay or monitor needs 24 V.
- Mount it below the shoulder belt mount on structure strong enough for suspension. Cover the positive terminal. The low voltage system must work with the main pack out of the car.
- Charger: NOCO GENIUS5, 117.99 CAD [S: canadiantire.ca].

### 6.2 Switches

| Function | Rule | Part | Price |
|---|---|---|---|
| **GLVMS** (low voltage master) and **TSMS** (tractive master) | Rotary, **red key that comes out only when OFF**, on the driver's right by the main hoop at shoulder height, key axis across the car, ON = horizontal. No relay between | Hella **002843011**, Pegasus 4439-001: 50 A continuous at 12 V, 500 A peak, 3/8 in parallel studs, key removable when off. Buy 2 + spare key | **69.99 USD** each, in stock [P: https://www.pegasusautoracing.com/productdetails.asp?RecID=9471]. Canada: 74.90 CAD, out of stock [P: shop.marinewrap.ca] |
| Discs | GLVMS: red disc over 50 mm, "LV". TSMS: orange disc over 50 mm, "TS" and the lightning triangle | Own laser cut plate | EST |
| **TSMS lockout** | Must lock in OFF | No bought switch with **both** a red removable key and a padlock point was **FOUND**. Make a hinged steel plate that covers the key slot and takes a padlock | EST 20 CAD |
| Shutdown buttons, 2 sides + cockpit | Push-pull or push-turn, stays off; sides 40 mm, cockpit 24 mm | Omron **A22EM**, 40 mm, push-lock turn-reset, IP65 | 39.61 USD [S: onlinecomponents.com]. Schneider XB4BS8442: same type, 6 A, about 101 USD [S] |
| Brake over-travel (BOTS) | Mechanical, single pole, stays off, **out of the driver's reach** | Same button behind the pedal with a stop | 39.61 USD |
| Charger shutdown button | 24 mm or more | Same button | 39.61 USD |
| **Inertia switch** | Must trip between **8 and 11 g**, latch, unbolt for testing | Sensata 360 degree resettable crash sensor, 10 A; made in ranges from 8 g to 30 g [P: jsae.or.jp STJ sheet] | Exact part number for 8-11 g **NOT FOUND**. AmpRevolt lists one at 50 USD with no g value; Electric Motorsport sells a kit [S] |

- **Do not buy** Pegasus 1108 (64.99 USD). Its page says it trips at 10 to 12 g or more [P], outside the rule window.
- Buttons, BOTS, master switches and interlocks carry the relay coil current directly (EV.8.1.6). Compare the switch rating with the coil inrush of the chosen relays. The Omron contact rating was not read.
- The key colour on the Hella unit and that the key sits horizontal when ON must be checked on arrival.

### 6.3 Sound and lights

| Item | Rule | Part |
|---|---|---|
| **Ready-to-drive buzzer** | 1-3 s, at least 80 dBA measured within 2 m | A buzzer rated at 2 ft loses about 10 dB at 2 m (CALC). Mallory SC628NDP (85 dB, 41.69 USD [S]) would be near 75 dB and **fails**. Buy one rated **100 dB or more at 2 ft on 12 V**. Exact part NOT FOUND, EST 50 CAD |
| Ready-to-move lamps, 2 amber | FMVSS 108 marker lamp, 800 mm2 lit | Grote 47053 amber marker, 14.49 USD [S: finditparts.com]; measure the lens. SAE says any parts store has them under 10 USD [P: FAQ 370] |
| Status lamps, green + red | Two separate lamps, 130 mm2 each, readable in sun | DOT lamps suit. Part NOT FOUND, EST |
| **Brake light** | Red on black, 15 cm2, between wheel centre and shoulder height. LEDs 20 mm apart or less; a single row must be 150 mm long | Easy own board: a 6 x 5 LED array has been built by a student team [S: pcbway.com]. Or a DOT rectangular lamp |

### 6.4 Wire, connectors, sleeving

| Item | Part | Price |
|---|---|---|
| Signal wire | M22759/16-22, white, 500 ft, 11-14522-500 | 381 CAD, in stock [P: aircraftspruce.ca] |
| 18 AWG | M22759/16-18-2, red, 11-01597 | 2.24 CAD/ft, in stock [P] |
| Connectors | Deutsch DTM (20-22 AWG) and DT (14-18 AWG). DTM04-2P-KIT | 4.85 CAD, 254 in stock [S: digikey.ca] |
| Crimp tool | HDT-48-00 | 427.05 USD [S: buydeutsch.com]; borrow or rent if possible |
| Orange conduit | HellermannTyton 169-60126, 1 in slit, flame retardant, high voltage orange, **UL94 V-2**, 300 ft | [S]. Small lot: 10 ft orange loom 14.69 USD [S: zoro.com] |

- Orange is **only** for the tractive system. Never use orange low voltage wire.
- High voltage runs outside boxes: shielded orange cable, or orange conduit anchored for 200 N. Prefer the shielded cable: SCCA asks for it at 14 AWG and up. Conduit is then only for the thin sense wires.
- Wheel speed: ZF GS100701, about 32 USD [S]; GS100502 is 50.50 CAD, **0 in stock, 30 weeks** [S: digikey.ca].
- Brake pressure (for the brake sensor rule): AiM 0-100 bar, 0.5-4.5 V, 190 GBP [S: aimshop.com]; thread not read. Temperature sensors: not chosen, depends on the cooling parts.

## 7. Battery box and insulation

| Need | Material | Data |
|---|---|---|
| Box, floor and outer walls | 5052 aluminium 0.125 in, bent to save welds | SendCutSend stock, bending offered |
| Inner walls, no more than 12 kg each side | 5052 0.090 or 0.100 in | Must reach the lid |
| Joining | Welds longer than 25 mm at half the length or more, or bolts of equal strength | **Pop rivets are advised against** (F.10.1.6) |
| Wall liner | **Nomex 410**, 0.010 in, UL94 V-0, about 33 kV/mm | 36 x 36 in, 88.15 USD [S: zoro.com]. V-0 and strength [S: synflex.com, Arclin sheet 04-2026] |
| Folded barriers | **Formex GK-17**, 0.017 in, UL94 V-0 | 10.64 USD per 24 x 48 in sheet + 20 USD small order [P: electrical-insulation.espemfg.com] |
| Rigid plates | FR-4 / G-10, UL94 V-0, 0.063 and 0.125 in, cut to shape | SendCutSend [S for V-0, P for sizes] |

- **Do not use Formex GK-10** (0.010 in). It is only VTM-0 [P], not the V-0 the rules name (F.1.18).
- Insulation must be good for 90 C and tape or paint may not be the only layer (EV.7.2).
- Holes: round, 10 mm or less for air, no line of sight to the driver, no more than 25 % of a module face.
- Fixing: 8 or more corner points, or 6 / 8 / 10 points for packs up to 30 / 40 / over 40 kg at 15 kN each.
- Labels on every side: triangle ISO 7010-W012 with **100 mm** sides, "Always Energized", and "High Voltage" if over 60 V. Every other high voltage housing: triangle and "High Voltage". RS Pro makes a 100 x 100 mm vinyl one (813-4423, unavailable) [S]; Tenaquip lists 4 in ISO labels in packs of 5, price NOT FOUND [S]. Printing your own on outdoor vinyl is simplest. Also the red spark on a blue triangle by each shutdown button.

## 8. High voltage work kit and fire

### 8.1 Protective gear and tools

The pack is above 60 V, so it can kill. Class 0 covers any voltage this car may use.

| Item | Rating | Price |
|---|---|---|
| Rubber gloves + leather covers | **Class 0: 1,000 V AC / 1,500 V DC** (Class 00: 500 V AC) | National Safety Apparel ArcGuard kit 313-369 CAD [S: supplynow.ca]. Class 00 kit 172.79 CAD [S: vwr.com] |
| Glove retest | Every 6 months in service (OSHA, ASTM F496) [S]. FSAE tech accepts 12 months from the test date [P: 2026 EV form]. Inflate and look for holes before each use | - |
| Face shield | 12 cal/cm2, ASTM F2178 | Oberon TCG 64 USD, or Salisbury 218.99 USD [S] |
| Safety glasses with side shields | Required by EV.12.2.1 | EST 20 CAD |
| Tool set, 12 pieces, 1,000 V | Knipex 9K 00 80 168 US | 439.99 CAD [S: mississaugahardware.com] |
| Torque wrench 3/8 in, 1,000 V | Titan 78149 | 297.98 USD [S: jbtools.com] |
| Multimeter | Fluke 87V. Use leads rated CAT III 1,000 V | 540.83 CAD [S: itm.com] |
| Insulating blankets (2), padlock, tags | Tech form asks for two blankets | EST 300 CAD |

Insulated tool list: 1/4 and 3/8 in ratchet, sockets for each busbar and lug bolt, hex keys, flat and cross screwdrivers, side cutters, pliers, cable cutter, torque wrench, plastic pry tool. Anything not insulated stays away from an open pack.

Work rules: a second person present who can cut power and call for help; no rings or watches; padlock the TSMS; pull the manual disconnect; measure zero volts before touching.

### 8.2 Fire

- Rules: **two** dry chemical extinguishers, 2 lb or more, gauge, **10BC** or better, and a hand-held one may **not** be mounted on the car. AFFF and halon are banned (VE.2.3).
- Buy: Garrison 1A10BC 2.5 lb, 35.99 CAD [S: canadiantire.ca]. Confirm the gauge. A lithium-specific or class D unit is not a substitute.
- **An extinguisher does not stop a burning lithium pack.** US Fire Administration: "don't try to put it out. Evacuate and call 911 immediately" and it can reignite [P: https://www.usfa.fema.gov/a-z/lithium-ion-batteries/community-education/]. The extinguisher is for the fire around it, before the cells go.
- Health Canada tells consumers to charge large batteries away from exit doors and to **never build their own lithium-ion battery** [P: canada.ca fact sheet, 2025-07-07]. **This project goes against that advice.** Factory-welded modules reduce the risk but do not remove it. The owner should know this, and the video should say so.
- My advice (no single source): charge outdoors or in a detached building, on the cart, on concrete, several metres from the house and from the car, never under a bedroom, never overnight, someone there the whole time, a clear way out, smoke alarm, storage at about half charge. Attached garage: avoid.

### 8.3 Hand cart

Rule EV.4.10: carries the pack without tipping, two or more wheels, pack fixed to it, and a brake that is on by default. The brake may be released by a held handle **or by lifting part of the cart off the ground**.

- Cheap way: a two-wheel hand truck that stands on its feet, with a bolted tray and straps. My reading is that this meets the "lifting" clause. Mastercraft 600 lb, 59.99 CAD [S: canadiantire.ca] + EST 60 CAD for the tray.
- Bought brake: Magliner Y-cable brake truck MN119, 867.99 CAD [S: staples.ca].
- A platform cart at charging height is nicer, but needs a dead-man brake: Canadian price NOT FOUND.

## 9. Fasteners

| Part | Price (Aircraft Spruce Canada) [P] |
|---|---|
| AN4 (1/4-28), AN5 (5/16-24), AN6 (3/8-24) bolts | from 1.09, 1.29 and 3.45 CAD each |
| MS21042 all-metal lock nuts: -3, -4, -5, -6 | 1.22, 1.12, 3.35, 2.71 CAD |
| Safety wire, 0.032 stainless, 1 lb, 05-02685 | 30.75 CAD |

- Critical fasteners need Grade 5, metric 8.8 or AN, **hex or socket head** (no button or countersunk), a visible positive lock, and two full threads showing (T.8.2). Lock washers, Loctite and nylon-patch bolts do not count. Nylon nuts only below 80 C.
- AN bolts are listed drilled for a cotter pin. With lock nuts, order the undrilled "A" version.
- Keep AN for frame, belts and suspension; metric 10.9 or 12.9 only where a bought part needs it. Metric prices in Canada: NOT FOUND.
- In the high current path: no plain steel bolt as conductor, no nylon nuts (SCCA K 2.2.D), all-metal lock nuts only.

## 10. Law, clubs, insurance

(Local road law, clubs and tracks are left out of the public copy: ask in your own region.)

**SCCA (USA), 2027 Solo rules** [P: https://www.scca.com/wp-content/uploads/2026/08/Autocross_Rulebook.pdf]. Canadian clubs use SCCA classes, so this is the best guide to what an inspector may ask:

- 18.5: a car built to **any single year's FSAE rules**, with all its safety items, may run in class FSAE. No past inspection needed. The text only gives petrol restrictor sizes, so the place of electric cars is not clear.
- 3.1: a custom electric drivetrain **must** comply with Appendix K (which is itself titled "Recommendations").
- Appendix K points that go beyond FSAE and affect our design:

| Appendix K | Effect |
|---|---|
| Box walls **0.125 in** in total, aluminium or steel (less only with aramid) | Our 0.125 in choice |
| **Only bought, unmodified modules.** The entrant may not assemble cylindrical or pouch cells. Bolted prismatic cells are allowed | Supports the brief: buy welded modules |
| Groups in parallel, **one single series string**; no parallel strings | Pack layout |
| Orange shielded double-insulated cable at 14 AWG or more, 105 C | Cable choice |
| Fuse inside the box, before the relays; disconnect, insulation monitor, kill switch | Same idea as FSAE |

### 10.3 Extinguisher and insurance

FSAE forbids a hand-held extinguisher on the car, yet some tracks ask for one. A bought fixed on-board fire system (no AFFF, no halon) satisfies both. Tell the home insurer about a large lithium battery in the building.

## 11. Budget and weight check

### 11.1 Real electric FSAE cars

| Source | Money |
|---|---|
| **Gator Motorsports, first electric car, 2022-23** [P: https://gatormotorsports.com/F23_Sponsorship_Brochure.pdf] | **65,164 USD** to build |
| UNC Charlotte, 2021 [P: https://crowdfund.charlotte.edu/project/30262] | 40,000 USD: powertrain 25,000, chassis 4,000, dynamics 3,900, low voltage 3,150, ergonomics 1,700 |
| UVic UV23e cost report, 2023 [P: https://www.fsaeonline.com/content/Sample-FSAE-Cost-UV23e-NoDrawings.pdf] | 34,825 USD in SAE **catalogue** prices, not real spending. Example: harness 45 USD, buttons 3 USD |
| MIT, 2027 program [P: https://fsae.mit.edu/sponsor-packet-2027.pdf] | 200,000 USD for the whole team year |

Gator split, USD:

| Group | Cost | Share |
|---|---|---|
| Accumulator | 22,750 | 35 % |
| Chassis | 11,742 | 18 % |
| Drivetrain | 5,726 | 9 % |
| Motor | 5,595 | 9 % |
| Suspension | 5,286 | 8 % |
| Electrical | 4,834 | 7 % |
| Aerodynamics | 3,470 | 5 % |
| Brakes | 3,468 | 5 % |
| Cockpit | 1,654 | 3 % |
| Controls, tools | 639 | 1 % |

Teams get free parts, discounts and university machines. **A private builder should expect more than these figures.** 65,164 USD is about 93,000 CAD. Without the wings, about 88,000 CAD.

**Weight, all 83 cars with a weight listed at Formula SAE Electric 2026, WITHOUT the battery pack** (CALC from https://www.fsaeonline.com/CompResources/2026/07af50d8-cbb6-4b9b-aaf8-5ff6a7e44057/FSAE_2026_MI6_results.pdf) [P]:

| Group | Lightest | Median | Heaviest |
|---|---|---|---|
| All 83 | 164.7 kg | 205.9 kg | 258.1 kg |
| **One motor, 58 cars** | 173.1 kg | **209.2 kg** | 258.1 kg |

- **Low voltage is rare but real:** UC Santa Cruz 125 V, 218.2 kg; Michigan-Dearborn 150 V, 195.3 kg; Colorado State 225 V, 207.0 kg.
- Packs: a 40 kg target in Lisbon, 54 kg in a 240 kg car in Rome [S]. Subsystem weights for a full electric car: NOT FOUND.
- Planning figure for us (EST): 215-240 kg without pack + 45-60 kg pack = **260-300 kg without driver**.

### 11.2 This file's share, CAD

| Group | CAD | Mostly |
|---|---|---|
| Frame: raw tube 1,790, notching and bending EST 1,700, laser parts EST 900, jig EST 400 | 4,790 | EST |
| Attenuator and glue | 1,124 | P |
| Harness, hardware, foam, padding, seat | 1,512 | mixed |
| Firewall, floor, body | 985 | mixed |
| Battery, charger, switches, sound, lights, labels | 1,054 | mixed |
| Wire, connectors, crimp tool | 1,405 | mixed |
| Fasteners, safety wire | 530 | EST |
| Extinguishers, cart | 192 | S |
| High voltage gear and tools | 2,140 | S |
| Driver gear | 2,573 | S |
| **Total** | **about 16,300** | |

Not included: welder, on-board fire system, trailer, track fees, sensors.

## 12. Open points

1. **VR3 price** for the frame kit: only a quote will tell. It is the biggest unknown in this file.
3. **Inertia switch** tripping at 8-11 g: exact Sensata part number.
4. **Crotch belts** of the Sabelt harness if the seat leans past 30 degrees.
5. **Buzzer** loud enough at 2 m, and a TSMS lock: small, but no bought part found.
7. All **[S]** prices, above all driver gear and tools.
8. Head restraint, belts and battery protection tubes must fit the 95th percentile template: see `rules.md` section 3.

## Main sources

- [R27] Formula SAE Rules 2027 V1.0, 1 Sept 2026: https://www.fsaeonline.com/cdsweb/gen/DownloadDocument.aspx?DocumentID=da79bcb4-0935-4f7b-83d7-0dbb8ce68d38
- [SES27] 2027 Structural Equivalency Spreadsheet, steel tube, v1.2: same address, DocumentID=e0ffcddb-3cc9-4dd8-a96f-f58283f974e5
- Honeycomb attenuator drawing: same address, DocumentID=4b461bcc-22ff-494f-b6d6-adc23473ab2e
- Schroth installation manual EA 8.2 (2025-04): https://www.schroth.com/en/racing/service/installation-instructions/
- SAE FAQ 369 (status lamps) and 370 (ready-to-move lamps): https://www.fsaeonline.com/cdsweb/rqa/ViewFAQ.aspx?faqnum=370
