"""Board of the tractive board: 120 x 100 mm, four layers, three copper islands that never come within 5 mm of each other.

    /usr/bin/python3 hardware/gen_pcb.py [--no-route] [--work DIR]

Seen from above, y down, mm:
  y  0 .. 52.85   high voltage. PACK x 0 .. 47.25 | barrier | VEHICLE x 52.75 .. 120. Fuses, relay contacts, plugs on top, small parts below
  y 52.85 .. 60.1 barrier: no copper on any layer, slots under the isolators
  y 60.1 .. 100   12 V side
The three relays stand across the horizontal barrier, coil down. K1 (precharge) also stands across the vertical one: its two poles are in
series, pack plus on the left pole, the resistor on the right one, X_MID joins them.
  F.Cu parts, power | In1 grounds: GND, P_M, V_M, V_SGND | In2 signals, supplies | B.Cu parts, signals
"""
import math
import os
import re
import shutil
import sys
import tomllib

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("PCB_ROUTER", os.path.join(HERE, "router.py"))
import sch_lib  # noqa: E402,F401
from npi.pcb.build import Board  # noqa: E402
from npi.pcb.place import find_config  # noqa: E402

NAME = "tractive_board"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
if "--no-route" in sys.argv[1:] and not os.environ.get("PRODUCT_STUDIO_BUILD"):
    SRC, OUT = OUT, os.path.join(OUT, "floorplan")
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(SRC):
        if f.endswith((".kicad_sch", ".kicad_pro")) or f == "placement_groups.json":
            shutil.copy2(os.path.join(SRC, f), OUT)
REV = tomllib.load(open(find_config(HERE), "rb"))["product"]["rev"]
W, H = 120.0, 100.0
YB, YL, XP, XV = 52.85, 60.1, 47.25, 52.75            # edges of the islands
HOLES = {"H1": (4.5, 4.5), "H2": (115.5, 4.5), "H3": (4.5, 95.5), "H4": (115.5, 95.5)}
WASHER, RHV = 4.5, 9.75                               # washer radius; no high voltage copper nearer to the screw than this

HV = ["P_HV", "P_BATP", "P_BATN", "P_D?", "V_HV", "V_BUSP", "V_BUSN", "V_PRE", "V_KEY", "V_KEYM", "V_LEDP", "V_LEDN", "V_L?", "V_O1", "V_O2", "V_OA2", "V_OK2", "V_D1", "V_D2", "V_D3",
      "V_DH1", "V_DH2", "V_ZF1", "V_ZF2"]
SG = ["V_SGND", "V_5", "V_CANH", "V_CANL", "V_CAN_T", "V_TP", "V_TN", "V_AP", "V_AN", "V_THO", "V_THR", "V_SPARE"]
b = Board(OUT, NAME, size=(W, H), corner=2.0, layers=4, route_layers=("F.Cu", "In2.Cu", "B.Cu"), stackup="JLC04161H-7628", fp_dirs=[os.path.join(HERE, "lib")],
          netclasses={"Default": (0.2, 0.18, 0.6, 0.3), "HV": (0.5, 0.5, 0.8, 0.4), "Dis": (1.2, 0.5, 0.9, 0.5), "SEV": (0.25, 0.35, 0.6, 0.3), "Mid": (1.5, 2.7, 0.8, 0.4), "Power": (0.6, 0.2, 0.8, 0.4), "Coil": (1.5, 0.25, 0.8, 0.4)},
          net_patterns={"HV": HV, "SEV": SG, "Mid": ["X_MID"], "Dis": ["V_DISR", "V_DISM", "V_DISN"], "Power": ["VSDC", "+12V", "GLV_IN", "GLV_F", "+5V", "BUCK_SW", "P_M", "V_M", "LAMP1", "LAMP2"], "Coil": ["SDC_IN", "SDC_F", "COIL_M", "COIL_P"]},
          class_layers={} if os.environ.get("IN2_FREE") else {"kicad_default": ("F.Cu", "B.Cu"), "Default": ("F.Cu", "B.Cu")},
          router_args=(os.environ.get("ROUTE_ARGS") or "-it 160 --patience 60 --via-cost 800 --hist-inc 2 --pres-growth 1.06 --shove 4 --rescue 30 --rescue-time 240 -mt 8 --mem 5").split())
b.load(os.path.join(OUT, NAME + ".kicad_sch"))
exec(open(os.path.join(HERE, "place.py")).read())

SLOTS = [(49.3, 35.9, 50.7, 42.6)]                    # between the two poles of K1


def island(r):
    n = nets_of(r)
    p, v = any(x.startswith("P_") for x in n), any(x.startswith("V_") for x in n)
    lv = any(x and not x.startswith(("P_", "V_", "X_")) for x in n)
    return "P" if p and not v and not lv else "V" if v and not p and not lv else "L" if lv and not p and not v else "*"


_fits = b._fits_at
ISLE = {r: island(r) for r in b.fps}


def allowed(fp, x, y, rot, side, edge=True):
    if not _fits(fp, x, y, rot, side, edge):
        return False
    r = fp.GetReference()
    k = ISLE.get(r, "*")
    if k == "*":
        return True
    x0, y0, x1, y1 = (t / 1e6 for t in b._shape(fp, rot, side)[0])
    x0, y0, x1, y1 = x + x0, y + y0, x + x1, y + y1
    if k == "L":
        return y0 > YL + 0.1 and all(math.hypot(max(x0 - hx, hx - x1, 0), max(y0 - hy, hy - y1, 0)) > 5.0 for hx, hy in (HOLES["H3"], HOLES["H4"]))
    if y1 > YB or y0 < 1.2 or (k == "P" and not (1.2 < x0 and x1 < XP)) or (k == "V" and not (XV < x0 and x1 < W - 1.2)):
        return False
    return all(math.hypot(max(x0 - hx, hx - x1, 0), max(y0 - hy, hy - y1, 0)) > RHV for hx, hy in (HOLES["H1"], HOLES["H2"]))


b._fits_at = allowed
T, BK_ = False, True                                  # sides
for h, (x, y) in HOLES.items():
    b.fixed(h, x, y)

# ------------------------------------------------------------------ what stands on top
b.fixed("F1", 26.0, 20.15); b.fixed("F2", 26.0, 31.41); b.fixed("F3", 94.0, 20.15, 180); b.fixed("F4", 94.0, 31.41)
b.fixed("K1", 53.75, 64.5, 180); b.fixed("K3", 68.4, 64.5, 180); b.fixed("K2", 83.5, 64.5, 180)
b.fixed("J5", 20.0, 4.2); b.fixed("J7", 56.4, 4.2); b.fixed("J8", 64.6, 4.2); b.fixed("J6", 87.0, 4.2)
b.fixed("J1", 15.0, 92.8); b.fixed("J2", 28.0, 92.8); b.fixed("J3", 58.0, 92.8); b.fixed("J4", 87.5, 92.8); b.fixed("J9", 97.0, 92.8)

# status lights of the logic at the left edge
for i, (r, dd) in enumerate((("R70", "D10"), ("R71", "D11"), ("R72", "D12"))):
    aim(dd, 3.6, 78.0 + 3.4 * i, "2", "right"); aim(r, 7.0, 78.0 + 3.4 * i, "2", "left")

# isolators across the barrier, on the back, under the relays
ISO = {"U5": 30.0, "U153": 58.2, "U154": 69.2, "U155": 90.2, "U6": 99.2, "U122": 108.6}
for u, x in ISO.items():
    lvpin = {"U5": "9", "U6": "9", "U153": "1", "U154": "2", "U155": "1", "U122": "3"}[u]
    aim(u, x, 56.5, lvpin, "down", BK_)
    if u not in ("U155", "U122"):
        SLOTS.append((x - 4.9, 55.75, x + 4.9, 57.25))
b.cutout_boxes = lambda: SLOTS

# ------------------------------------------------------------------ pack side
for i, r in enumerate(("R10", "R11", "R12", "R13")):
    aim(r, 41.0 - 3.65 * i, 47.0, "1", "right", BK_)
close("R14", 26.6, 47.0, BK_, False); close("C10", 26.6, 45.0, BK_, False)
for r, n in (("FB51", "P_INP"), ("FB52", "P_AGND"), ("C13", "1"), ("C12", "1"), ("C11", "1"), ("C15", "5"), ("C14", "5")):
    by(r, "U5", n, 1.6, BK_, False)
# ------------------------------------------------------------------ vehicle side: measuring
for i, r in enumerate(("R30", "R31", "R32", "R33")):
    aim(r, 88.0 + 3.65 * i, 38.5, "1", "left", BK_)
close("R34", 102.4, 38.5, BK_, False); close("C30", 102.4, 40.5, BK_, False)
for r, n in (("FB61", "V_INP"), ("FB62", "V_AGND"), ("C33", "1"), ("C32", "1"), ("C31", "1"), ("C35", "5"), ("C34", "5")):
    by(r, "U6", n, 1.6, BK_, False)
# Sevcon side
for r, u, n in (("C158", "U154", "14"), ("C159", "U154", "14"), ("C154", "U153", "16"), ("C155", "U153", "11"), ("C162", "U155", "8")):
    by(r, u, n, 1.8, BK_, False)
close("D153", 60.0, 49.0, BK_, False); close("JP4", 61.2, 45.0, BK_, False); close("R153", 64.0, 47.0, BK_, False)
close("U156", 82.0, 34.0, BK_, False)
for r, n in (("R157", "V_AP"), ("R158", "V_AN"), ("R159", "V_AP"), ("C163", "V_AP"), ("R160", "V_AN"), ("C164", "V_AN"), ("C172", "8"), ("R161", "V_THO")):
    by(r, "U156", n, 1.5, BK_, False)
close("C165", 77.5, 14.0, BK_, False); close("D154", 74.0, 14.0, BK_, False); close("R154", 86.0, 47.5, BK_, False)
# the two detectors
for k, n, x, y in ((1, 100, 100.0, 10.0), (2, 120, 108.0, 34.0)):
    u = f"U{n + 1}"
    close(u, x, y, BK_, False)
    for r, net in ((f"R{n + 5}", f"V_DIV{k}"), (f"R{n + 4}", f"V_DIV{k}"), (f"R{n + 6}", f"V_ON{k}"), (f"C{n + 1}", f"V_Z{k}"), (f"R{n + 7}", f"V_ON{k}"), (f"U{n}", f"V_REF{k}")):
        by(r, u, net, 1.6, BK_, False)
    by(f"R{n + 3}", f"R{n + 4}", f"V_DH{k}", 2.0, BK_, False); by(f"R{n + 2}", f"U{n}", f"V_REF{k}", 1.4, BK_, False); by(f"D{n}", f"R{n + 2}", f"V_Z{k}", 1.6, BK_, False)
    by(f"C{n}", f"D{n}", f"V_Z{k}", 1.6, BK_, False); by(f"R{n + 1}", f"D{n}", f"V_Z{k}", 2.2, BK_, False); by(f"R{n}", f"R{n + 1}", f"V_ZF{k}", 2.2, BK_, False)
close("Q120", 112.0, 46.0, BK_, False)
for r in ("R131", "R130"):
    close(r, 114.5, 42.0, BK_, False)
aim("Q100", 97.0, 43.2, "1", "down")                       # on top, with copper: half a watt
for r, x in (("D102", 64.5), ("D103", 60.8), ("D104", 57.1)):      # away from the warm corner
    aim(r, x, 33.6, "1", "right")
close("D101", 107.0, 44.0, T, False); aim("R110", 58.0, 27.6, "1", "right"); aim("R111", 63.4, 27.6, "1", "left")
close("Q101", 97.0, 49.0, T, False); close("R109", 101.0, 49.0, T, False); close("R108", 94.0, 49.5, T, False)
for r, x, y in (("TP6", 36.0, 41.5), ("TP7", 30.0, 41.5), ("TP8", 89.0, 49.0), ("TP9", 107.0, 50.5), ("TP12", 71.3, 28.6), ("TP13", 71.3, 31.6)):
    close(r, x, y, T, False)

# ------------------------------------------------------------------ 12 V side: shutdown circuit, coils
aim("F5", 14.5, 86.0, "1", "left"); aim("Q1", 25.0, 81.5, "3", "right"); aim("D1", 14.6, 79.0, "1", "right")
by("D2", "Q1", "SDC_G", 1.8, T, False); by("R1", "Q1", "SDC_G", 2.2, T, False)
aim("U15", 37.5, 79.5, "10", "up"); aim("U16", 46.5, 79.5, "10", "up")
for u, rs in (("U15", (("C60", "VSDC"), ("R81", "LIM_M"), ("R80", "IN_MINUS"))), ("U16", (("C61", "VSDC"), ("R83", "LIM_P"), ("R82", "IN_PLUS")))):
    for r, n in rs:
        by(r, u, n, 1.8, T, False)
close("C1", 32.0, 76.0, T, False); close("C2", 34.5, 73.5, T, False)
close("U1", 9.0, 71.0, T, False)
by("C3", "U1", "+5VS", 2.0, T, False); by("C4", "U1", "+5VS", 2.0, T, False); by("R2", "U1", "+5VS", 3.0, T, False)
for r, x in (("JP1", 41.0), ("R84", 40.0), ("R85", 43.0), ("D13", 45.0), ("R86", 47.0), ("C62", 48.0)):
    close(r, x, 88.0, T, False)
# relay drivers, on the back under the coils
for q, rs, x in (("Q3", ("R87", "D15", "D14"), 50.0), ("Q5", ("R89", "D19", "D18"), 64.6), ("Q4", ("R88", "D17", "D16"), 79.1)):
    close(q, x, 68.8, BK_, False)
    for r in rs:
        close(r, x, 68.0, BK_, False)
close("Q6", 68.5, 72.0, BK_, False); close("Q7", 47.0, 69.5, BK_, False)
for r in ("R90", "R91", "JP2"):
    close(r, 71.0, 73.0, BK_, False)
# logic, on top between the coils and J3
close("U9", 27.0, 65.5, T, False); close("U10", 8.5, 80.0, BK_, False)
close("U11", 15.0, 64.5, T, False)
close("U12", 20.0, 71.5, BK_, False); close("U13", 30.5, 71.5, BK_, False); close("U14", 21.0, 84.5, BK_, False); close("U7", 45.0, 71.5, T, False)
for r, u, n in (("C51", "U9", "+5VS"), ("R59", "U9", "OK_RAW"), ("R58", "U9", "VH_HYS"), ("R53", "U9", "VH_CMP"), ("R54", "U9", "VH_CMP"), ("R52", "U9", "PK_LOW"), ("R51", "U9", "PK_HIGH"), ("R50", "U9", "PK_HIGH"), ("R60", "U9", "OK_RAW"),
                ("R57", "U9", "VMIN"), ("R56", "U9", "VMIN"), ("U8", "R56", "VREF"), ("R55", "U8", "VREF"),
                ("C52", "U11", "SDC_S"), ("R63", "U11", "SDC_S"), ("R62", "U11", "SDC_S"), ("R64", "U11", "POR_CT"), ("R65", "U11", "POR"), ("C58", "U11", "+5VS")):
    by(r, u, n, 1.7, T, False)
for r, u, n in (("C55", "U10", "+5VS"), ("C50", "U10", "OK_F"), ("R61", "U10", "OK_F"), ("C53", "U10", "POR_D"), ("R66", "U10", "POR_D"), ("C56", "U12", "+5VS"), ("R69", "U12", "nCLR"), ("D9", "U12", "nCLR"), ("C57", "U13", "+5VS"),
                ("C54", "U14", "TM_CTC"), ("R67", "U14", "TM_RTC"), ("R68", "U14", "TM_RS")):
    by(r, u, n, 1.7, BK_, False)
for r, u, n in (("C23", "U7", "4"), ("R20", "U7", "PK_AP"), ("R21", "U7", "PK_AN"), ("R22", "U7", "PK_AP"), ("C20", "U7", "PK_AP"), ("R23", "U7", "PK_AN"), ("C21", "U7", "PK_AN"), ("R40", "U7", "VH_AP"), ("R41", "U7", "VH_AN"), ("R42", "U7", "VH_AP"),
                ("C40", "U7", "VH_AP"), ("R43", "U7", "VH_AN"), ("C41", "U7", "VH_AN")):
    by(r, u, n, 1.7, T, True)
for r, x in (("R24", 60.0), ("C22", 62.0), ("D7", 63.5), ("R44", 66.0), ("C42", 68.0), ("D8", 70.0)):
    close(r, x, 87.0, T)
for u, rs in (("U5", (("C16", "12"), ("C17", "12"), ("C18", "16"))), ("U6", (("C36", "12"), ("C37", "12"), ("C38", "16"))), ("U154", (("C157", "3"), ("C156", "3"))), ("U153", (("C153", "1"),)), ("U155", (("C161", "1"), ("C160", "2"), ("R156", "2"), ("R155", "2")))):
    for r, n in rs:
        by(r, u, n, 1.8, BK_, False)
# CAN on the 12 V side, back, below the isolators
close("U151", 60.0, 72.0, BK_, False); close("U152", 71.0, 77.0, BK_, False); close("U150", 60.0, 83.5, BK_, False)
for r, u, n in (("C173", "U151", "RXA_D"), ("R176", "U151", "RXA_D"), ("C174", "U151", "RXB_D"), ("R177", "U151", "RXB_D"), ("R151", "U151", "TXB"), ("D151", "U151", "TXB"), ("C151", "U152", "HOLD_A"), ("R152", "U151", "TXA"), ("D152", "U151", "TXA"), ("C152", "U152", "HOLD_B"), ("C171", "U151", "14"), ("C170", "U152", "14"),
                ("C150", "U150", "3"), ("D150", "U150", "CANH"), ("R150", "U150", "CANL"), ("JP3", "U150", "CANH"), ("R170", "U152", "ST_RUN_A"), ("R171", "U152", "ST_RUN_A"), ("R172", "U152", "ST_RUN_C"), ("R173", "U152", "ST_PLUS_A"),
                ("R174", "U152", "ST_PLUS_A"), ("R175", "U152", "ST_PLUS_C")):
    by(r, u, n, 1.7, BK_, False)
# 12 V of the car, 5 V, lamps: right
aim("F6", 107.0, 86.8, "1", "down"); aim("Q2", 111.5, 77.0, "3", "up"); close("D3", 104.0, 80.0, T, False); close("R3", 104.0, 82.0, T, False); aim("D4", 101.5, 70.5, "1", "right")
close("C5", 101.0, 75.0, T, False)
close("U2", 110.0, 64.0, T, False)
for r, n in (("C6", "BUCK_CB"), ("D5", "BUCK_SW"), ("L1", "BUCK_SW"), ("R4", "BUCK_EN"), ("R5", "BUCK_FB"), ("R6", "BUCK_FB")):
    by(r, "U2", n, 1.8, T, False)
by("C7", "L1", "+5V", 2.4, T, False); by("C8", "L1", "+5V", 2.4, T, False); close("R7", 116.5, 84.0, T, False); close("D6", 117.0, 86.0, T, False)
aim("U131", 89.0, 82.5, "10", "up"); aim("U132", 97.8, 84.0, "10", "up")
for u, k, rs in (("U131", 1, ("C136", "R140", "R139")), ("U132", 2, ("C137", "R142", "R141"))):
    for r, n in zip(rs, ("+12V", f"LIM_L{k}", f"IN_L{k}")):
        by(r, u, n, 1.8, T, False)
close("U130", 100.0, 66.0, BK_, False)
for r, n in (("C135", "16"), ("C134", "RM_CTC"), ("R134", "RM_RTC"), ("R135", "RM_RS"), ("D130", "RTM_Q"), ("R138", "RTM_Q"), ("R136", "RTM_Q"), ("D131", "RTM_Q"), ("R137", "RTM_Q")):
    by(r, "U130", n, 1.8, BK_, False)
for r in ("R133", "C133"):
    by(r, "U122", "nHV60", 1.8, BK_, False)
for r, x, y in (("TP1", 26.0, 74.0), ("TP2", 18.5, 66.5), ("TP3", 96.0, 74.0), ("TP4", 90.0, 72.0), ("TP5", 75.6, 73.0), ("TP10", 54.0, 74.0), ("TP11", 59.0, 74.0), ("TP14", 54.0, 78.0), ("TP15", 59.0, 78.0), ("TP16", 54.0, 82.0), ("TP17", 86.0, 73.0), ("TP18", 80.8, 73.0), ("TP19", 54.0, 86.0)):
    close(r, x, y, T, False)
for r, x, y, back in (("FID1", 9.5, 64.0, T), ("FID2", 105.0, 97.0, T), ("FID3", 23.0, 97.5, BK_), ("FID4", 108.0, 62.5, BK_)):
    close(r, x, y, back, False)
for r in [r for r in sorted(b.fps, key=key) if r not in b.placed]:
    print("by itself:", r, b.fps[r].GetValue(), ISLE[r], sorted(nets_of(r)))
    close(r, *{"P": (25.0, 40.0), "V": (90.0, 40.0)}.get(ISLE[r], (75.0, 80.0)), BK_)
MODELS = {"PV-A10-2P": "Fuse_PV10x38", "G2RG-2A4": "Relay_G2RG", "G2RL-2": "Relay_G2RL-2", "NANO2-451": "Fuse_NANO2"} | {f"43045-{n:02d}12": f"MicroFit_{n}" for n in (2, 4, 6, 12)} | {f"5566-{n:02d}A": f"MiniFit_{n}" for n in (2, 4, 6, 8)}
for fp in b.fps.values():
    for k_, m_ in MODELS.items():
        if k_ in str(fp.GetFPID().GetLibItemName()):
            fp.Models().clear()
            m = pcbnew.FP_3DMODEL(); m.m_Filename = "${KIPRJMOD}/../lib/tract.3dshapes/" + m_ + ".step"
            fp.Models().push_back(m)
b.hide_refs()
b.outline()
exec(open(os.path.join(HERE, "copper.py")).read())
