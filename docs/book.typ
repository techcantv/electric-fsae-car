#let D = json("data.json")
#let ink = rgb("#1b252d"); #let red = rgb("#b5122b"); #let pale = rgb("#f3f5f7"); #let mid = rgb("#5a6873")
#set document(title: "Electric Formula SAE style car: build book")
#set page(paper: "us-letter", margin: (x: 20mm, y: 18mm), footer: context [#set text(8pt, fill: mid); Electric Formula SAE style car, build book, rev A, 28 December 2026. A design on paper: nothing is built or tested. #h(1fr) #counter(page).display()])
#set text(font: ("Liberation Sans", "DejaVu Sans"), size: 9.6pt, fill: ink); #set par(leading: .62em, spacing: .95em)
#show heading.where(level: 1): it => { pagebreak(weak: true); block(below: 10pt, text(20pt, weight: 700, it.body)) }
#show heading.where(level: 2): it => block(above: 14pt, below: 6pt, text(12.5pt, weight: 650, it.body))
#let tab(cols, head, ..rows) = table(columns: cols, inset: (x: 5pt, y: 3.6pt), stroke: none, fill: (_, y) => if y == 0 { ink } else if calc.odd(y) { white } else { pale }, ..head.map(h => text(fill: white, weight: 600, size: 8.6pt, h)), ..rows.pos().flatten().map(c => text(size: 8.8pt, c)))
#let warn(t) = block(width: 100%, fill: rgb("#fdecee"), inset: 9pt, radius: 3pt, stroke: (left: 3pt + red), t)
#let note(t) = block(width: 100%, fill: pale, inset: 9pt, radius: 3pt, t)
#let s(x) = [#x]
#let step(..x) = enum(tight: false, spacing: 7pt, ..x)

#align(left)[#text(27pt, weight: 750)[Electric Formula SAE style car] \ #text(13pt, fill: mid)[Build book, revision A]]
#image("pics/car_iso.png", width: 100%)
#grid(columns: 4, gutter: 10pt, ..((str(calc.round(D.mass.car_kg)) + " kg", "car, ready to drive"), ("86 V", "battery, 5.4 kWh"), ("about 3 s", "0 to 50 km/h"), ("C$" + str(calc.round(D.total / 1000)) + "k", "parts, before tax")).map(p => [#text(17pt, weight: 700, p.at(0)) \ #text(9pt, fill: mid, p.at(1))]))
#v(4pt)
#warn[*Read this first.* This is a complete design, not a proven car. Every strength, speed and weight in this book is calculated. Nobody has built it, measured it or driven it. It can injure or kill through a crash, a fire or an electric shock. Before anyone drives it: have the welds made or inspected by a certified welder, have the frame, suspension and brakes checked by a qualified engineer, and have the battery and wiring checked by someone trained in high voltage. It is for closed courses only.]

= Before you spend money
These answers can change the car or stop the project. Get them in this order. None of them costs anything.
#tab((auto, 1fr, 1fr), ("", "Ask", "Why"),
 ("1", "A club or track: will you let a home built, electric, open wheel car run?", "Nothing they publish says yes or no. A car you can't drive anywhere is the most expensive mistake here."),
 ("2", "Your home insurer: may a 5.4 kWh battery be stored and charged on the property?", "Health Canada advises against building your own lithium battery. This design uses factory welded bricks, which lowers that risk but doesn't remove it."),
 ("3", "Enepaq: datasheet of the 1s7p P45B brick. Exact size, fuse rating of each cell, price, shipping to Canada.", "The pack layout, the 300 A main fuse and the largest cost all depend on it. If the cell fuses are below 65 A, the main fuse must be smaller."),
 ("4", "RCV: are the inner tripod housings for the Drexler differential (D4825 long, D4630 short) sold, and which goes on which side?", "One of two checks found it in their shop, the other didn't. Without it the rear hubs, shafts and differential don't connect."),
 ("5", "Keizer: the load rating of the 13 x 7 wheel, and which way round the two halves go.", "None is published. The design needs at least 3,300 N upward together with 3,300 N sideways on one wheel. The offset can move the track by a few mm."),
 ("6", "Electric Motorsport: can the kit be programmed for torque commands by CAN, forward only, field weakening on, 4,600 rpm and 500 A limits?", "It decides how the vehicle controller talks to the motor, and the top speed: about 85 km/h without field weakening, about 115 with it."),
 ("7", "A frame shop (VR3 in Ontario): price for bending two hoops and notching all tubes from the supplied files.", "The biggest saving of time. The main hoop is 1.25 x 0.095 in, bend radius 4.41 in: ask if their die takes that wall."))
#v(4pt)
Buy in this order: driver gear and seat belts last (they expire), hubs, wheels and dampers first (the uprights and brackets are made to fit them), then the differential, then the motor kit, and the battery only when the rest of the car stands on its wheels.

= The car in numbers
#grid(columns: (1fr, 1fr), gutter: 14pt,
 tab((1fr, auto), ("Size and weight", ""), ("Wheelbase", s[#D.wb mm]), ("Track, front / rear", s[#D.tf / #D.tr mm]), ("Weight without driver", s[#calc.round(D.mass.car_kg) kg]), ("With an 80 kg driver", s[#calc.round(D.mass.with_driver) kg]), ("Front / rear", s[#calc.round(100 - 100 * D.mass.cg.at(1) / D.wb, digits: 0) / #calc.round(100 * D.mass.cg.at(1) / D.wb, digits: 0) %]), ("Height of the centre of gravity", s[#calc.round(D.mass.cg.at(2)) mm]), ("Ground clearance", "65 mm"), ("Frame tubes", s[#D.frame_kg kg])),
 tab((1fr, auto), ("Performance, calculated", ""), ("0 to 50 km/h", "3.2 s"), ("75 m from standstill", "5.9 to 6.1 s"), ("Top speed", "83 to 116 km/h"), ("Peak power at the shaft", "27 to 35 kW"), ("Peak battery current", "limit 500 A"), ("Driving time, gentle / hard", "about 45 / 25 min"), ("Brake pedal force to lock all wheels", "430 to 550 N"), ("Charge on 120 V / 240 V", "about 4.5 / 2.5 h")))
#note[*Why ranges?* The motor maker's own papers disagree about its voltage constant, and top speed depends on whether the controller is programmed for field weakening. Measure the motor on the bench first (spin it, read the volts), then the numbers narrow down.]
#image("pics/bare.png", width: 82%)

== What was chosen, and why
#tab((auto, 1fr), ("Part", "Choice and reason"),
 ("Motor", "Motenergy ME1616 with Sevcon Gen4 Size 6. The only pair found that is sold tested, together, to anyone, below 120 V."),
 ("Battery", "24 cells in series, 14 in parallel, 100.8 V full. Low enough for one person to service with care, and four modules stay under the rules' 6 MJ and 12 kg limits."),
 ("Frame", "4130 steel tubes in the rules' sizes or thicker. The hoops and side tubes are thicker than required because the 0.095 in wall is on back order and passes the rule by only 0.8 %."),
 ("Suspension", "Double wishbones, pushrods, Ohlins dampers. Bump steer under 0.06 degrees over 54 mm of wheel travel."),
 ("Differential", "Drexler, because its drawing is public. The Taylor Race MK4 is US$2,000 cheaper but its mounting drawing couldn't be opened."),
 ("Rules", "Formula SAE Rules 2027, version 1.0, electric class. The last pages list what was checked."))

= Frame
#image("pics/frame.png", width: 100%)
== Tube to buy
#tab((auto, auto, auto, 1fr), ("Size, 4130N", "Net length", "Pieces", "Where"), ..D.sizes.map(x => (x.at(0) + " in", str(x.at(1)) + " m", str(x.at(2)), if x.at(0).starts-with("1.250") { "main hoop, shoulder belt bar" } else if x.at(0).ends-with("0.120") { "front hoop, side impact, belt tube, upper rear rails" } else if x.at(0).ends-with("0.065") { "bulkhead, braces, side diagonals, battery mounts, lower rails" } else { "bulkhead support, diagonals, rear" })))
Measure the wall of every length when it arrives. Files: `cut_list.csv` (every tube, its length and what each end is notched to), `notch_templates_full_size_letter.pdf` (print at 100 %, wrap, mark, grind), `frame_welded_tubes.step` for a shop.
== Order of work
#step(
 [*Jig.* A flat steel table or two straight rails at least 2.4 m long, level within 1 mm. Mark the centre line and the front axle line. Bolt on upright plates that hold the front bulkhead, both hoops and the rear bulkhead square to the centre line. Use the point table on the next page: all points are tube centres.],
 [*Hoops first.* Front hoop: 1.0 x 0.120, bend radius 3.25 in. Main hoop: 1.25 x 0.095, bend radius 4.41 in. Both stand vertical. Check them against a full size print of the drawing.],
 [*Lower tubes,* then the two bulkheads, then the upper side tubes, then braces, then diagonals. Long straight runs are one tube; notch the others to them.],
 [*Fit every notch to under 0.5 mm of gap.* Tack all joints, measure both diagonals of each bay, correct, then weld short lengths on opposite sides so the frame doesn't pull.],
 [*TIG, ER80S-D2, no grinding of welds* (rule F.3.4.4). Weld three test joints of each wall, cut and bend them before touching the frame. If you haven't welded thin 4130 before, pay a certified welder: this frame is what stands between the driver and the ground.],
 [*Brackets last.* Bolt the real rod ends, dampers, rack and motor plate to their brackets, hold them at the points in the table, then tack. A wrong bracket is one hour of work before paint and a week after it.],
 [*Cap* the open ends of the four bulkhead tubes. Weld the eight bolt sleeves of the front bulkhead and the four belt inserts at both ends. Drill no other hole in the frame.])
== Points for the jig, mm
x to the driver's left from the centre line, y rearward from the front axle, z up from the ground. Every point also exists on the right with x negative. The map after the table shows the names.
#let half(a) = (a.slice(0, calc.ceil(a.len() / 2)), a.slice(calc.ceil(a.len() / 2)))
#grid(columns: (1fr, 1fr), gutter: 14pt, ..half(D.nodes).map(h => tab((1fr, auto, auto, auto), ("Point", "x", "y", "z"), ..h.map(r => r.map(c => str(c))))))
#image("pics/hoops.png", width: 88%)
#image("pics/frame_map.png", width: 100%)
== Strength, calculated
A beam model of the whole frame, checked against textbook cases. Driving loads include a 1.2 factor and a tyre grip of 1.7. Normalised 4130 yields at about 435 MPa; the rules allow counting on 305 MPa.
#tab((1fr, auto, auto, auto), ("Load", "Highest stress", "Buckling used", "Movement"), ..D.stat.map(r => (r.case, str(r.mpa) + " MPa", str(calc.round(100 * r.buck)) + " %", if r.defl == none { "" } else { str(r.defl) + " mm" })))
#note[In the two roll-over cases the stress passes the yield of the steel. The hoop is meant to bend a little there and keep the driver's space, as in any FSAE car: the calculated movement is under 18 mm where the usual limit is 25. After any roll-over or hard crash, scrap the frame. Twist stiffness from front to rear axle: about #D.torsion Nm per degree. Welds, joints and fatigue are not in this model.]

== Joints and small parts, calculated by hand
#tab((1fr, auto, auto, auto), ("Where", "Load", "Stress / limit, MPa", "Factor"), ..D.details.map(r => (r.what, r.load, str(r.value) + " / " + str(calc.round(r.limit)), str(r.sf))))

= Suspension and steering
#grid(columns: (1fr, 1fr), gutter: 12pt, image("pics/susp.png"), [
 == Made parts
 - Four uprights and four spacers: drawings and STEP files. Machine them only after the real hubs, bearings and wheels are measured.
 - Eight arms, jig welded. Ream the cups after welding.
 - Four rockers.
 == Bolts
 - Inner arm pivots, rods, dampers: AN5 (5/16).
 - Outer ball joints and rocker pivots: AN6 (3/8).
 - All-metal lock nuts, new every time, two threads showing.
 - A washer larger than the bearing's bore on every joint.])
== Link lengths, centre to centre, at ride height
#grid(columns: (1fr, 1fr), gutter: 14pt, ..half(D.links).map(h => tab((1fr, auto), ("Link", "mm"), ..h.map(r => (r.at(0), str(r.at(1)))))))
== Points, mm, left side
#tab((1fr, auto, auto, auto), ("Point", "x", "y", "z"), ..D.hp.map(r => r.map(c => str(c))))
== First setup
#tab((1fr, auto, auto), ("Setting", "Front", "Rear"), ("Spring", "200 lb/in", "250 lb/in"), ("Damper length at ride height, driver in", "176 mm", "176 mm"), ("Camber", "-2.0 deg", "-1.5 deg"), ("Toe", "1 mm out", "2 mm in"), ("Tyre pressure, cold", "14 psi", "14 psi"), ("Roll centre height", str(D.rc.at(0)) + " mm", str(D.rc.at(1)) + " mm"))
Camber: shims between the upper cup and fork or rod end turns on the upper arm (one full turn on both legs is about 0.25 degrees). Toe: tie rod and toe link. Ride height: spring perch, never the pushrod alone.
== Wheel travel, calculated
#grid(columns: (1fr, 1fr), gutter: 12pt, ..("front_travel", "rear_travel").map(k => tab((auto, auto, auto, auto, auto), (if k.starts-with("f") { "Front mm" } else { "Rear mm" }, "camber", "toe", "damper", "ratio"), ..D.at(k).map(r => r.map(c => str(c))))))
== Steering
KAZ rack across the frame at z 185 mm. Its pinion must sit *behind and below* the rack bar: then the wheels turn the same way as the steering wheel. *Check this by hand before the first drive.* Two clamped collars stop the rack at 28 mm each way: further, the front rims would reach the lower arms. The two inner tie rod ends have a 1/4 in bore (part 3063-4), the others 5/16. Two universal joints, column in 3/4 x 0.065 tube, two bearings in the sleeve welded to the centre post. A cover hides the rack and the lower joint from the legs. Free play at the wheel under 7 degrees.

= Brakes and pedals
#step(
 [Bolt the Tilton box to the 4.8 mm plate with its six 5/16 bolts, pads in the lowest position, the plate to tabs on the two cross tubes. *Not to the front bulkhead* (rules). Keep 25 mm between the box or the pedals at full travel and the bulkhead.],
 [Front circuit: 5/8 in cylinder, 1.12 in calipers. Rear: 3/4 in cylinder, 1.00 in calipers. Separate reservoirs. One pressure sensor in each.],
 [Balance bar: start with about 63 % of the pedal force on the front cylinder.],
 [*Two separate return springs* from the throttle pedal to two frame tabs. Each one alone must close the pedal: unhook one, test, then the other. The bought pedal has none. Set the steel stop so that the pedal, not the sensor, ends the travel.],
 [Pedal sensors: set the linkage so the two signals never cross. Unplug each one: the motor must stay dead.],
 [Over-travel switch behind the brake pedal, pushed off if a circuit fails, out of the driver's reach.],
 [Bleed, then press with 2,000 N (a 90 kg person pushing hard with both legs braced, or a jack and scale) for a minute. No leak, nothing bent. *Do this before every first drive of the day.*])
#note[Calculated line pressure for a stop at grip 1.5: about 82 to 105 bar front, 31 to 39 bar rear, depending on the pad. At 2,000 N on the pedal the front line sees about 350 bar. No maximum was found for the calipers or cylinders: ask Wilwood and Tilton.]

= Motor and driveline
#image("pics/drive.png", width: 88%)
#step(
 [Bolt the motor to its 6.35 mm steel plate with four 5/16-18 bolts, 12 to 18 mm into the case, safety wired. The plate and the two differential carriers bolt to tabs welded on the frame tubes, two M8 bolts to a tab. Weld the tabs with the real motor and differential in place.],
 [*Measure the differential before machining its two carriers.* The maker's drawing gives 140 mm between bearings and 50 mm seats, but not where the flange sits between them.],
 [Sprockets: 14 teeth on the motor (7/8 in bore, 3/16 key, held by a 7/16-20 bolt and thick washer in the shaft end), 54 teeth on the differential flange. 530 chain without O-rings, 68 links.],
 [Chain in line within 0.5 mm over the whole run. Slack 10 to 15 mm in the middle. Set it with the slots of the motor plate, then lock.],
 [Chain guard in 3.2 mm steel, 62 mm wide, centred on the chain. The chain must be 20.5 mm wide or less, or the guard is too narrow. Side covers over both sprockets. *Never run the motor without them.*],
 [Half shafts: put the car at ride height, centre both tripods in their cups, measure, then cut the shafts (19 in left, 21 in right). The two sides are different lengths. Boots packed with the maker's grease.],
 [Cooling: *plain water, no antifreeze* (rules). Drain it before frost. Catch can on the vent.])

= Battery
#warn[The battery is always live. Work with a second person who knows how to cut power and call 911. Class 0 gloves with leather covers, insulated tools, no rings or watch, one module connected at a time. If a cell swells, smokes or gets hot: leave, close the door, call. Water cools a burning pack, an extinguisher doesn't stop it.]
#grid(columns: (1fr, 1fr), gutter: 12pt, image("pics/pack.png"), [
 == What is inside
 - Four modules in four closed cells, each two layers of six 1s7p bricks
 - 300 A fuse, two GV200 relays, precharge
 - Orion BMS 2, *split version* (96-S)
 - Bender insulation monitor
 - Tractive board (own design)
 - 48 temperature sensors, 28 fused sense wires
 - Three maintenance links (orange), reached as soon as the lid is off
 - One relief vent per module, into the closed space beside the box])
== Build
#step(
 [Weld the container, test the welds, then line all metal with Nomex 410 and Formex GK-17. No bare metal may face a cell.],
 [Check every brick on arrival: voltage within 10 mV of the others, no dent, no leak. Send back what isn't.],
 [Build one module on an insulated bench. Cover each finished group before the next. Torque from the maker, paint mark on each nut.],
 [Temperature sensors on the negative busbar, one per brick. Fuse in every sense wire, right at the cell.],
 [Lower each module into its cell on its four M6 rods, FR4 plate on top, all-metal nuts. The lid holds nothing. *Leave the three maintenance links out* until everything else is closed.],
 [Test the insulation with a 250 V tester: more than 50 kilo-ohm from each pole to the box, and far more when new.],
 [Raise the closed box from below on a scissor lift. Four lugs at the bottom corners, four plates at the top corners, two M8 class 10.9 bolts each. The top bolts are fitted with the lid off and the links out; cap their heads inside the cells.],
 [Orange plugs on last. Every live stud under its cover.])
== Charging
Outdoors or in a detached building, away from the exit, somebody awake and near it the whole time. Never overnight. Stop at 98.4 V for daily use. Store at about half charge. The charger's own shut-off is not enough: the charging box cuts the mains when the BMS, the insulation monitor or the stop button says so.

= Wiring
#image("hv.svg", width: 100%)
#image("sdc.svg", width: 100%)
#note[*Three things that are easy to get wrong.* (1) The discharge resistor goes from the controller's plus terminal, after the disconnect, to the tractive board (J6 pin 3), and its return from the controller's minus: then it still empties the capacitors when the disconnect is pulled. (2) Order the main relays with a normally closed auxiliary contact and wire it to the tractive board, or a welded relay stays unnoticed. (3) If the car is shut down while rolling, the turning motor itself keeps the high voltage side above 60 V until about 58 km/h. The 5 second rule only holds below that speed.]
== The three circuit boards
#tab((auto, 1fr), ("Board", "What it does"),
 ("Shutdown board", "Cuts the battery when the driver brakes hard while the motor still pulls more than 5 kW, when the insulation is damaged, or when the BMS sees a fault. No software. Stays off until someone resets it beside the car."),
 ("Tractive board", "In the battery container. Charges the controller's capacitors slowly before the main relay closes, lights the high voltage lamp and the two amber lamps, and carries signals to the controller across an isolation gap."),
 ("Vehicle controller", "Reads the pedals, checks them against each other, asks the motor for torque, sounds the buzzer, runs the pump and fan, fills the display and the log."))
#image("pics/boards.png", width: 100%)
How they connect was checked pin by pin between their three connector tables. In the box behind the driver: the vehicle controller's back sits on the aluminium wall through a thermal pad, the shutdown board stands on rubber (its relays are rated for 10 g), and the box has openings so that its air stays under 45 °C. The vehicle controller's firmware gives no torque until the CAN settings of the real motor controller and BMS are confirmed and one switch in the code is set.

Their schematics, layouts, order files, connector tables and bench tests are in the `electronics` folder. *Test each board on the bench with a current limited supply before it meets the battery.*

= Cockpit, belts and body
#step(
 [Seat: back 30 degrees from vertical, lowest point above the frame tubes, at least 25 mm from the firewall at the battery.],
 [Lap and crotch belts on the four eyebolts of the thick cross tube under the thighs, one belt to an eye, through the edged openings of the seat. Shoulder belts wrapped round the bar behind, 200 mm apart. The chosen belts need a HANS device.],
 [Helmet at least 50 mm under a straight edge laid across both hoops, with the real driver, belts tight. Head pad within 25 mm of the helmet. *If you are taller than about 1.87 m, check this in a wooden mock-up before you bend the hoops.*],
 [Firewall: aluminium, out to both side panels, sealed all round, grommets at every tube and wire, bonded to the frame. No view of the battery or motor from the seat, and no gap that smoke could use.],
 [Attenuator glued over its whole base to the steel plate, the plate held by eight 5/16 bolts through the welded sleeves (the 2027 sheet forbids welding it to round tubes). Nothing hard in front of it but the light nose.],
 [Body: glass fibre in moulds, two or three layers. The nose is meant to crush.])

= First power and first drives
#warn[Wheels off the ground, car on four stands, nobody in line with the chain, one person at the stop button. Every line must pass before the next.]
#step(
 [*12 V only, no battery fitted.* Every lamp lights at switch-on. Each button, switch, plug and the over-travel switch opens the shutdown circuit. Shake the inertia switch: it opens too.],
 [*Ground.* Under 0.3 ohm from the battery minus post to the frame, firewall, container, motor and pedals.],
 [*Battery side on, controller unplugged.* The relays close in order, the test points show the pack voltage. Switch off: under 60 V within 5 seconds. Measure it, don't trust the lamp.],
 [*Insulation monitor.* A 25 kilo-ohm test resistor from HV+ to the frame, then from HV-: the relays open within 30 seconds and stay open.],
 [*Brake check.* Press the brake and feed current through the test loop of the sensor: the relays open in under half a second and stay open.],
 [*Pedal checks.* No torque without brake plus start button. Unplug each sensor: no torque. Brake and throttle together: no torque until the throttle is released.],
 [*Wheels turn* forward, slowly. Turn the steering wheel left: the wheels go left.],
 [*First roll,* 10 km/h, empty lot on private ground. Stop. Look at every bolt. Then 20, 30, 50.],
 [*Brakes.* Switch the motor off, then brake: all four wheels must be able to lock, fronts first.],
 [*After the first 10 minutes, 1 hour and every day:* every bolt's paint mark, front wheel bearings (their calculated margin is the thinnest on the car), chain, belts, insulation reading.])

= Rules check
Geometry of the design against Formula SAE Rules 2027, version 1.0. Not an inspection.
#tab((auto, 1fr, 25mm, 42mm), ("Rule", "What", "Design", "Limit"), ..D.rules.map(r => (r.rule, r.what, r.value.slice(0, calc.min(r.value.len(), 26)), r.limit)))
== Where this design knowingly departs or needs a judge
- Main hoop braces: they meet the lower support at the node of the rear bulkhead, through the thin diagonal, not along one straight lower tube. Allowed as "multiple tubes", but an inspector must agree.
- A hand held extinguisher may not ride on the car, yet some tracks ask for one: fit a bought fixed system or agree it with the track.
- No bought master switch had both a removable red key and a padlock point. The switch panel needs a small lockable cover.
- The energy meter that SAE lends at events is not fitted.
- The 48 mm wide battery slots of the firewall and every tube that passes it must be sealed on the real car.

= What the checks found
Two separate reviews went through this design before this version. They found real mistakes, and the design was changed for each: the lap belt tube had no straight path into the frame (1,080 MPa, now 325), the pedal box touched the front bulkhead, the battery box could not be put together, the firewall left gaps beside the battery, the throttle had no return springs, live terminals were open, the front rims could reach the arms at full lock, the main hoop braces used 82 % of their buckling load (now 34 %). A review can miss things: treat this list as a reason to look for the next one, not as proof that nothing is left.

== What this book can't promise
- *Bought parts were read from drawings and shops, not held in hand.* Where two sources disagreed, the notes in `research/` say so.
- *The circuit boards passed their design checks and simulations. None has been made.* Several findings of the automatic checks were waived with reasons; someone who knows electronics should read them.
- *Not calculated:* welds, bolts under repeated load, crash forces on the body, heat of the motor and battery on a hot day, vibration, the car's behaviour at the limit.
- *Thin margins:* front wheel bearings (about 1.4 on their static rating at the worst load) and the tip-over angle with a tall driver (just above 60 degrees before the tyres give).
- *Prices:* about #D.est_share % of the total is an estimate. Freight, duty, tools and a trailer are not in it.

= Parts and cost
#tab((1fr, auto), ("Group", "C$"), ..D.groups.map(g => (g.at(0), str(g.at(1)))), ([*Total before tax*], [*#D.total*]), ("With sales taxes of about 15 %", str(D.taxed)))
Links and notes are in `bom/bom.xlsx`. Price: P read on the seller's page, S seen in a search result, O 2021 catalogue + 7 %, E our estimate, Q ask for a quote.
#set text(8pt)
#tab((1fr, 32%, auto, auto, auto), ("Item", "Part number", "Qty", "C$", ""), ..D.bom.map(b => (b.item, b.part, str(b.qty), str(calc.round(b.cad)), b.status)))
