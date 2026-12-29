"""The shutdown board from the schematic: 120 x 100 mm, 4 layers, all parts on top.

    /usr/bin/python3 hardware/gen_pcb.py [--no-route] [--work DIR]      (PYTHONPATH = the Product Studio folder)

  F.Cu    parts, signals, shutdown circuit copper
  In1.Cu  solid GND plane
  In2.Cu  signals, 12 V along the right side
  B.Cu    signals, shutdown circuit copper again, GND
Shutdown circuit at the top: three connectors, under each its two relays with the contacts towards the connector. Coils and all logic
stay below y = 38 mm. The contact copper keeps 0.8 mm to everything else, so a solder splash cannot feed 12 V into the circuit.
"""
import os
import shutil
import sys
import tomllib

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sch_lib  # noqa: E402,F401  (puts npi on the path)
from npi.pcb.build import Board  # noqa: E402
from npi.pcb.place import find_config  # noqa: E402

NAME = "fsae_ev_shutdown_board"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
if "--no-route" in sys.argv[1:] and not os.environ.get("PRODUCT_STUDIO_BUILD"):  # by hand: the routed board stays
    SRC, OUT = OUT, os.path.join(OUT, "floorplan")
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(SRC):
        if f.endswith((".kicad_sch", ".kicad_pro")) or f == "placement_groups.json":
            shutil.copy2(os.path.join(SRC, f), OUT)
REV = tomllib.load(open(find_config(HERE), "rb"))["product"]["rev"]
W, H = 120.0, 100.0
SDC = ["BSPD_1", "BSPD_MID", "BSPD_2", "IMD_1", "IMD_MID", "SDC1", "SDC2", "BMS_MID", "BMS_2"]
b = Board(OUT, NAME, size=(W, H), corner=2.0, layers=4, plane=("In1.Cu", "GND"), route_layers=("F.Cu", "In2.Cu", "B.Cu"), stackup="JLC04161H-7628",
          fp_dirs=[os.path.join(HERE, "lib")], rules={"min_via_diameter": 0.5, "min_via_annular_width": 0.1, "min_hole_to_hole": 0.2},
          netclasses={"Default": (0.2, 0.16, 0.5, 0.3), "Power": (0.8, 0.2, 0.8, 0.4), "Rail": (0.3, 0.18, 0.6, 0.3), "SDC": (0.5, 0.8, 0.8, 0.4),
                      "Lamp": (0.5, 0.2, 0.6, 0.3)},
          net_patterns={"Power": ["+12V_IN", "V_FUSED", "+12VP"], "Rail": ["+5V?", "VS_*", "PRE5_?", "COIL?"], "SDC": SDC, "Lamp": ["LAMP_*"]},
          router_args=(os.environ.get("ROUTE_ARGS") or "-it 120 --patience 40 --via-cost 500 --rescue 30 --rescue-time 120 -mt 6").split())
b.load(os.path.join(OUT, NAME + ".kicad_sch"))
EDGE = 8.5                                                           # pin 1 to board edge: the mating face stands 0.5 mm out
PAIRS = [("J2", "K1", "K2"), ("J3", "K3", "K4"), ("J4", "K5", "K6")]
CX = [26.3, 53.5, 80.7]                                           # middle of each pair
for (j, k1, k2), cx in zip(PAIRS, CX):
    b.fixed(j, cx - 1.5, EDGE, 0)
    b.fixed(k1, cx - 2.95, 40.0, 180)
    b.fixed(k2, cx + 10.45, 40.0, 180)
b.fixed("J1", 99.0, EDGE, 0)
b.fixed("J5", EDGE, 23.9, 90)
b.fixed("J6", EDGE, 38.4, 90)
b.fixed("J7", EDGE, 53.1, 90)
b.fixed("J11", EDGE, 70.9, 90)
b.fixed("J10", 31.1, H - EDGE, 180)
b.fixed("J8", 70.1, H - EDGE, 180)
b.fixed("J9", 103.1, H - EDGE, 180)
for h, x, y in (("H1", 5, 5), ("H2", W - 5, 5), ("H3", 5, H - 5), ("H4", W - 5, H - 5)):
    b.fixed(h, x, y)
# 12 V: connector, fuse, clamp, transistor, straight down the right side
b.fixed("F1", 98.0, 15.5, 180)
b.fixed("D1", 100.6, 21.4, 0 if b.fps["D1"].FindPadByNumber("1").GetNetname() == "V_FUSED" else 180)
b.fixed("Q7", 100.6, 31.0, 90)
# the chips by function, left to right: sensors, BSPD channel A over B, IMD over BMS, lamps, supplies and lamp switches
FLOOR = {"U7": (16.0, 61.5, 0), "U5": (16.0, 67.5, 0), "U6": (16.0, 73.5, 0), "U8": (17.6, 81.0, 0), "U12": (24.6, 51.0, 0), "U13": (24.6, 63.0, 0),
         "U14": (35.4, 51.5, 0), "U16": (48.0, 52.0, 90), "U18": (61.0, 52.0, 90), "U15": (35.4, 67.0, 0), "U17": (48.0, 68.0, 90), "U19": (61.0, 68.0, 90),
         "U34": (61.0, 60.0, 0), "U1": (48.0, 79.5, 0), "U29": (33.0, 80.0, 90),
         "U23": (74.5, 50.5, 0), "U36": (82.0, 47.5, 0), "U21": (75.0, 59.5, 90), "U20": (75.0, 70.0, 90), "U22": (73.0, 80.5, 0), "U35": (82.0, 81.0, 0),
         "U24": (91.0, 50.5, 90), "U25": (91.0, 61.0, 90), "U26": (91.0, 71.0, 90), "U27": (91.0, 81.0, 90),
         "U2": (102.2, 50.0, 0), "U4": (102.2, 61.0, 0), "U3": (113.4, 61.0, 0), "U28": (109.0, 75.5, 0)}
for r, (x, y, rot) in FLOOR.items():
    b.fixed(r, x, y, rot)
import json  # noqa: E402

for i in range(4):                                                   # each supervisor beside its regulator's output
    q = next(p for p in b.fps[f"U{i + 1}"].Pads() if p.GetNumber() == "3").GetPosition()
    b.near(f"U{30 + i}", q.x / 1e6 - 3.4, q.y / 1e6 + (3.0 if i != 0 else -8.5), rots=(0, 90, 180, 270), sides=(False,), rmax=16)
    FLOOR[f"U{30 + i}"] = (b.fps[f"U{30 + i}"].GetPosition().x / 1e6, b.fps[f"U{30 + i}"].GetPosition().y / 1e6, 0)

for c, (u, net) in sorted(json.load(open(os.path.join(HERE, NAME, "near.json") if not os.environ.get("PRODUCT_STUDIO_BUILD") else os.path.join(OUT, "near.json"))).items(),
                          key=lambda q: ("uF" in b.fps[q[0]].GetValue(), len(q[0]), q[0])):
    if u not in FLOOR:
        continue
    px, py = min(((p.GetPosition().x / 1e6, p.GetPosition().y / 1e6) for p in b.fps[u].Pads() if p.GetNetname() == net and p.GetNumber()),
                 key=lambda q: abs(q[0] - FLOOR[u][0]) + abs(q[1] - FLOOR[u][1]) if u == "U28" else 0)
    cx, cy = FLOOR[u][:2]
    k = 1.0 + 1.6 / max(((px - cx) ** 2 + (py - cy) ** 2) ** .5, .5)
    b.near(c, cx + (px - cx) * k, cy + (py - cy) * k, rots=(0, 90, 180, 270), sides=(False,), rmax=12)


def around(chip, *nets, rmax=15, kinds="RCD"):
    """Every small part on these nets, in this order, as close as it goes to the chip's pin on the net (parts of sensitive, high ohmic nodes)."""
    for net in nets:
        pad = next(p for p in b.fps[chip].Pads() if p.GetNetname() == net)
        c, q = b.fps[chip].GetPosition(), pad.GetPosition()
        dx, dy = (q.x - c.x) / 1e6, (q.y - c.y) / 1e6
        k = 1 + 1.4 / max((dx * dx + dy * dy) ** .5, .5)
        rs = [r for r in b.fps if r not in b.placed and r[0] in kinds and r[1].isdigit() and any(p.GetNetname() == net for p in b.fps[r].Pads())]
        for r in sorted(rs, key=lambda r: (r[0] != "C", b.fps[r].GetArea(), len(r), r)):
            b.near(r, c.x / 1e6 + dx * k, c.y / 1e6 + dy * k, rots=(0, 90, 180, 270), sides=(False,), rmax=rmax)


def value(v, net):
    """An unplaced part by value and net."""
    return next(r for r in sorted(b.fps, key=lambda r: (len(r), r)) if r not in b.placed and b.fps[r].GetValue() == v and any(p.GetNetname() == net for p in b.fps[r].Pads()))


def by_net(prefix, net):
    """The part of this kind on this net (test points, LEDs)."""
    return next(r for r in sorted(b.fps) if r.startswith(prefix) and any(p.GetNetname() == net for p in b.fps[r].Pads()))


b.fixed(value("12V", "PG"), 101.6, 40.2, 180)
b.fixed(value("10k", "PG"), 96.4, 40.2, 0)
for x, y in ((109.2, 31.4), (109.2, 35.6)):
    b.fixed(value("10uF 50V", "+12VP"), x, y, 0)
for cx in CX:                                                         # nothing but the contacts' own copper passes between the contact rows
    z = b._zone([(cx - 12.6, 17.0), (cx + 12.6, 17.0), (cx + 12.6, 18.0), (cx - 12.6, 18.0)])
    z.SetIsRuleArea(True)
    z.SetDoNotAllowTracks(True), z.SetDoNotAllowVias(True), z.SetDoNotAllowPads(False), z.SetDoNotAllowFootprints(False), z.SetDoNotAllowZoneFills(False)
    z.SetLayerSet(pcbnew.LSET.AllCuMask(4))
    z.SetZoneName("shutdown circuit only")
    b.board.Add(z)
LABELS, KEEP = [], []                                                # texts on the front; no part under them


def label(t, x, y, size=1.0, turn=False, wide=None):
    n = max(len(q) for q in t.split("\n")) * size * .98 if wide is None else wide
    h = size * (1.7 * len(t.split("\n")) - .3)
    n, h = (h, n) if turn else (n, h)
    KEEP.append([x - n / 2 - .2, y - h / 2 - .2, x + n / 2 + .2, y + h / 2 + .2])
    LABELS.append((t, x, y, size, turn))


for (j, k1, k2), cx, t in zip(PAIRS, CX, ("BSPD", "IMD", "BMS")):
    label(f"{j}\n{t}\ncontact", cx - 9.3, 4.6)
    for k, x in ((k1, cx - 6.7), (k2, cx + 6.7)):                     # gate test points: touch one to 0 V and this relay alone must open
        b.fixed(by_net("TP", f"GATE{k[1:]}"), x, 44.6)
        label(f"GATE{k[1:]}", x, 46.5, 1.0)
for net, cx in zip(("BSPD_MID", "IMD_MID", "BMS_MID"), CX):             # between the two contacts, on the back
    b.fixed(by_net("TP", net), cx, 20.0, 0, True)
for net, x in (("SDC1", CX[1] + 11.4), ("SDC2", CX[2] - 11.4)):             # the 47 k that look at the circuit sit at the contacts: only they touch it
    r = by_net("R", net)
    b.fixed(r, x, 11.0, 90 if b.fps[r].FindPadByNumber("1").GetNetname() == net else 270)
label("J1 12 V IN", 99.6, 12.2, 1.0)
label("1 +12 V\n2 0 V", 108.6, 12.6, 1.0)
label("J5 BRAKE FRONT", 11.4, 20.9, 1.0, True)
label("J6 BRAKE REAR", 11.4, 35.4, 1.0, True)
label("J7 CURRENT", 14.2, 50.1, 1.0, True)
label("J11 BRAKE COPY", 11.4, 66.4, 1.0, True)
label("J10 TO VEHICLE CONTROLLER", 23.6, 85.8, 1.0)
label("J8 BMS  IMD  RESET", 64.1, 85.8, 1.0)
label("J9 LAMPS", 98.6, 85.8, 1.0)
for i, (n, t) in enumerate((("LED_1", "BSPD OK"), ("LED_2", "IMD OK"), ("LED_3", "BMS OK"), ("LED_4", "5 V"))):
    b.fixed(by_net("D", n), 116.0, 44.0 + 3.0 * i, 180)
    label(t, 110.4, 44.0 + 3.0 * i, 1.0, wide=7.0)
for n, x, y in (("GND", 113.0, 18.0), ("GND", 117.6, 84.0)):
    b.fixed(next(r for r in sorted(b.fps) if r.startswith("TP") and r not in b.placed and any(p.GetNetname() == n for p in b.fps[r].Pads())), x, y)
    label("0 V", x, y - 1.8, 1.0)
label(f"FSAE EV\nSHUTDOWN\nBOARD rev {REV}", 112.4, 24.6, 1.5)
cfg = tomllib.load(open(find_config(HERE), "rb"))["placement"]
cfg["weights"] = {"TIMER_?": 5, "OSC_?": 5, "LIM_T_?": 3, "LIM_P_?": 3, "LIM_I?_?": 3, "W_*": 3, "S_*": 2, "SIG_*": 2, "FAST_?": 4, "WI_?": 3, "WM_?": 3, "PRE5_?": 4, "VS_*": 3, "BP?_?": 2}
cfg["keepouts"] = [[round(v, 2) for v in k] for k in KEEP] + [[0, 0, CX[2] + 13.4, 42.7], [101.2, 34.0, 109.4, 42.0], [0, 74, 4.3, 100], [113.5, 29.5, 117.5, 33.5]]
b.placement(cfg)
for k, u, g in (("A", "U14", "U16"), ("B", "U15", "U17")):
    around(u, f"TIMER_{k}", f"LIM_T_{k}", f"LIM_P_{k}", f"LIM_IH_{k}", f"LIM_IL_{k}")
around("U24", "OSC_S", "OSC_R", "OSC_C")
around("U14", "S_P1", "S_IA")
around("U15", "S_P2", "S_IB")
around("U12", "W_IH", "W_PH", "W_PL", "W_IL")
around("U22", "S_M", "WM_H", "WM_L", "OK_M")
around("U23", "S_I", "WI_H", "WI_L", "OK_I")
for u, k in (("U34", "B"), ("U35", "M"), ("U36", "I")):
    around(u, f"RST_F_{k}")
around("U8", "BP1_I", "BP2_I", "BP1_O", "BP2_O")
for i, k in enumerate("BIML"):
    around(f"U{i + 1}", f"PRE5_{k}", rmax=20)
b.optimize(cfg)
b.hide_refs()
b.outline()
for t, x, y, size, turn in LABELS:
    q = b.text(t, x, y, size)
    if turn:
        q.SetTextAngleDegrees(90)
BACK = [(["J5 front, J6 rear", "1 +5 V", "2 0 V", "3 signal"], 22, 31),
        (["J7 LEM DHAB S/124", "1 +5 V   4 0 V", "2 75 A   5 500 A", "3 0 V    6 -"], 24, 50.5), (["J11 BRAKE COPY", "1 brake 1", "2 brake 2", "3 5 V ref", "4 0 V"], 22, 66.5),
        (["J10 TO VEHICLE CONTROLLER", "1 BSPD ok   7 SDC4", "2 IMD ok    8 SDC5", "3 BMS ok    9 reset", "4 SDC1     10 0 V", "5 SDC2     11 0 V", "6 SDC3     12 -"], 24, 80.5),
        (["J8 BMS IMD RESET", "1 BMS ok *   6 button in", "2 0 V        7 SDC3 sense", "3 IMD ok *   8 SDC4 sense", "4 0 V        9 SDC5 sense", "5 button 12 V   10 0 V", "* 2.2 k (BMS), 1.0 k (IMD)", "in the far plug"], 64, 79),
        (["J9 LAMPS 12 V 0.5 A", "1 status green   5 0 V", "2 status red     6 0 V", "3 BMS lamp       7 0 V", "4 IMD lamp   8 lamp check"], 98, 80.5),
        (["J1", "1 +12 V", "2 0 V"], 101, 14), (["BSPD trips in 0.43 s:", "brake > 30 bar and", "battery > 50 A.", "Test coil CS+ CS- on", "the current sensor,", "not on this board."], 105, 50),
        (["Coat after test.", "Keep coating out of", "connectors, relays."], 105, 34)]
for lines, x, y in BACK:
    for i, t in enumerate(lines):
        q = b.text(t, x, y + 1.6 * (i - (len(lines) - 1) / 2), 1.0, "B.SilkS")
        q.SetMirrored(True)
for (j, k1, k2), cx, t in zip(PAIRS, CX, ("BSPD", "IMD", "BMS")):
    q = b.text(f"{j} {t}: 1, 3 in   2, 4 out", cx, 24.5, 1.0, "B.SilkS")
    q.SetMirrored(True)


for x, y in ((115.5, 31.5), (4.0, 12.0)):                                   # fiducials for the assembly machine
    f = pcbnew.FootprintLoad("/usr/share/kicad/footprints/Fiducial.pretty", "Fiducial_1mm_Mask2mm")
    f.SetReference(f"FID{1 if x > 50 else 2}")
    f.Reference().SetVisible(False)
    f.SetAttributes(f.GetAttributes() | pcbnew.FP_BOARD_ONLY | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    f.SetPosition(pcbnew.VECTOR2I(int(x * 1e6), int(y * 1e6)))
    b.board.Add(f)


def pours(b):
    for (j, k1, k2), cx, (a, mid, c) in zip(PAIRS, CX, (("BSPD_1", "BSPD_MID", "BSPD_2"), ("IMD_1", "IMD_MID", "SDC1"), ("SDC2", "BMS_MID", "BMS_2"))):
        for lay in ("F.Cu", "B.Cu"):
            b.pour([(cx - 2.7, 7.4), (cx - .5, 7.4), (cx - .5, 16.6), (cx - 12.2, 16.6), (cx - 12.2, 13.4), (cx - 2.7, 13.4)], lay, a, 5, 0.8)
            b.pour([(cx + .5, 7.4), (cx + 2.7, 7.4), (cx + 2.7, 13.4), (cx + 12.2, 13.4), (cx + 12.2, 16.6), (cx + .5, 16.6)], lay, c, 5, 0.8)
            b.pour([(cx - 12.2, 18.4), (cx + 12.2, 18.4), (cx + 12.2, 21.6), (cx - 12.2, 21.6)], lay, mid, 5, 0.8)
    b.pour([(97.9, 7.4), (100.1, 7.4), (100.1, 12), (102.7, 13.6), (102.7, 17.2), (99.4, 17.2), (99.4, 13.6), (97.9, 12)], "F.Cu", "+12V_IN", 4, 0.25)
    b.pour([(93.9, 13.6), (97.2, 13.6), (97.2, 18.9), (98.9, 18.9), (98.9, 23.9), (103.6, 23.9), (103.6, 33.3), (97.4, 33.3), (97.4, 23.9), (95.4, 23.9), (95.4, 17.6), (93.9, 17.6)],
           "F.Cu", "V_FUSED", 4, 0.25)
    b.pour([(101.6, 34.3), (106.6, 34.3), (106.6, 29.8), (108.9, 29.8), (108.9, 39.3), (101.6, 39.3)], "F.Cu", "+12VP", 4, 0.25)
    for x in (104.6, 105.8, 107.0, 108.2):
        b.via(x, 38.4, "+12VP", 0.6, 0.3, check=False)
    b.pour([(10, 37), (118.5, 37), (118.5, 86), (92, 86), (92, 46), (10, 46)], "In2.Cu", "+12VP", 2, 0.25, thermal=True)


import re  # noqa: E402

for fp in b.fps.values():                                            # bodies for what KiCad has no model of
    n = str(fp.GetFPID().GetLibItemName())
    q = re.search(r"Micro-Fit_3.0_\d+-\d+_(\d)x0(\d)", n)
    f = f"MicroFit_RA_{q[1]}x{q[2]}" if q else {"Relay_SPST_Omron_G2RL-1A-E": "Relay_G2RL-1A-E", "Fuse_Littelfuse-NANO2-451_453": "Fuse_NANO2"}.get(n)
    if f:
        fp.Models().clear()
        m = pcbnew.FP_3DMODEL()
        m.m_Filename = "${KIPRJMOD}/../lib/fsae_s.3dshapes/" + f + ".step"
        fp.Models().push_back(m)
    if n.startswith("Relay"):                                        # its name in the middle of its place, not between two relays
        t = fp.Reference()
        c = fp.GetCourtyard(pcbnew.F_CrtYd).BBox().GetCenter()
        t.SetPosition(pcbnew.VECTOR2I(c.x, c.y + int(3e6)))
        t.SetTextAngleDegrees(0)
        t.SetTextSize(pcbnew.VECTOR2I(int(1.6e6), int(1.6e6)))
        t.SetTextThickness(int(.24e6))
b.finish(pours=pours)

if "--no-route" not in sys.argv[1:]:                                 # where to put the probe: read from the finished board
    rows = sorted((p.GetNetname(), r, p.GetPosition().x / 1e6, p.GetPosition().y / 1e6, b.fps[r].IsFlipped()) for r in b.fps if r.startswith("TP") for p in b.fps[r].Pads())
    WHAT = {"BRAKE_N": "low = brake above 30 bar", "IA_N": "low = more than 50 A, channel A", "IB_N": "low = more than 47 A, channel B", "TIMER_A": "ramp, trips at 3.31 V, use a 10 M probe",
            "TIMER_B": "ramp, trips at 3.31 V, use a 10 M probe", "TRIP_A_N": "low = channel A tripped", "TRIP_B_N": "low = channel B tripped", "RANGE_N": "low = a sensor wire is open or shorted",
            "OK_M": "high = BMS healthy", "OK_I": "high = IMD healthy", "GND": "0 V", "+12VP": "12 V behind fuse and reverse protection", "S_P1": "brake 1, filtered", "S_P2": "brake 2, filtered",
            "S_IA": "current, 26.7 mV/A around 2.5 V", "S_IB": "current, 4 mV/A around 2.5 V", "BSPD_MID": "between the two contacts", "IMD_MID": "between the two contacts", "BMS_MID": "between the two contacts"}
    t = ["# Test pads", "", "Written by hardware/gen_pcb.py. x from the left edge, y from the top edge, seen from the front, mm.", "", "| Signal | x | y | Side | |", "|---|---|---|---|---|"]
    for n, r, x, y, back in rows:
        w = WHAT.get(n) or (f"touch to 0 V: relay K{n[4:]} must drop" if n.startswith("GATE") else "4.90 to 5.10 V" if n.startswith("+5V") else "")
        t.append(f"| {n} | {x:.1f} | {y:.1f} | {'back' if back else 'front'} | {w} |")
    open(os.path.join(HERE, "..", "docs", "TESTPOINTS.md"), "w").write("\n".join(t) + "\n")
