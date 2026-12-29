"""Board V from the schematic: 120 x 100 mm, four layers, parts on the front only.

    /usr/bin/python3 hardware/gen_pcb.py [--no-route] [--work DIR]

  F.Cu    parts, signals, power pours at the 12 V input and the switches
  In1.Cu  solid GND plane
  In2.Cu  +3V3 under the logic, 12 V branches under the power corner
  B.Cu    signals, 12 V branches, GND fill
Floorplan: studio.toml [placement.pins]. Bottom left = 12 V in, fuses, switches; top = pedals, display, wheels; right = CAN,
cockpit, USB, card; bottom right = links to the other two boards.
"""
import math
import os
import re
import shutil
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ["PCB_ROUTER"] = os.path.join(HERE, "router.py")               # a finished routing is kept in hardware/routed/
import sch_lib  # noqa: E402,F401  (puts npi on the path)
import pcbnew  # noqa: E402

from npi.pcb.build import Board  # noqa: E402
from npi.pcb.place import find_config  # noqa: E402

NAME = "vehicle_controller"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
if "--no-route" in sys.argv[1:] and not os.environ.get("PRODUCT_STUDIO_BUILD"):
    SRC, OUT = OUT, os.path.join(OUT, "floorplan")
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(SRC):
        if f.endswith((".kicad_sch", ".kicad_pro")) or f == "placement_groups.json":
            shutil.copy2(os.path.join(SRC, f), OUT)
with open(find_config(HERE), "rb") as f:
    REV = tomllib.load(f)["product"]["rev"]

b = Board(OUT, NAME, layers=4, plane=("In1.Cu", "GND"), stackup="JLC04161H-7628",
          netclasses={"Default": (0.15, 0.15, 0.6, 0.3), "Rail": (0.25, 0.15, 0.6, 0.3), "Power": (1.0, 0.2, 0.8, 0.4), "Feed": (0.5, 0.15, 0.6, 0.3), "Out": (0.4, 0.2, 0.6, 0.3)},
          net_patterns={"Rail": ["+3V3", "+3V3A", "5V_*", "APPS?_5V", "WS_5V", "BP_REF", "V33_IN", "VBUS", "DISP_5V", "LEDBAR_5V", "+12V_AUX", "START_LAMP",
                                 "VIN", "+12V", "+12V_PUMP", "+12V_FAN", "+12V_OUT", "PUMP_OUT", "FAN_OUT"],  # these seven: the pours carry the current
                        "Power": ["BK_SW"], "Feed": ["+12V_LOG", "+5V"],
                        "Out": ["BRAKE_LIGHT", "BUZZER", "SPARE?"]},
          router_args=("-it", "160", "--patience", "50", "--via-cost", "1000", "-mt", "8"))
b.load(os.path.join(OUT, NAME + ".kicad_sch"))


def one_via_each(ses, read=b._read_ses):
    """The router may put two vias of one net so close that their drills nearly touch. Keep the first; join what ended at the
    second to it with a short track, all inside the two vias' own copper."""
    text = open(ses).read()
    unit = 1000.0 * int(re.search(r"\(resolution um (\d+)\)", text[text.index("(routes"):])[1])
    merged = 0

    def net(m):
        nonlocal merged
        kept = []
        ends = {(lay, x, y) for lay, pts in re.findall(r"\(path (\S+) [\d.]+((?:\s+-?[\d.]+)+)\s*\)", m[0])
                for x, y in [tuple(pts.split()[:2]), tuple(pts.split()[-2:])]}

        def via(v):
            nonlocal merged
            x, y = float(v[1]), float(v[2])
            near = min(kept, key=lambda k: math.hypot(k[0] - x, k[1] - y), default=None)
            if near and math.hypot(near[0] - x, near[1] - y) < 0.56 * unit:
                merged += 1
                return "".join(f"(wire (path {lay} {0.3 * unit:.0f} {v[1]} {v[2]} {near[0]:.0f} {near[1]:.0f}))\n" for lay in b.copper_names() if (lay, v[1], v[2]) in ends)
            kept.append((x, y))
            return v[0]
        return re.sub(r'\(via "?[^\s"]+"?\s+(-?[\d.]+)\s+(-?[\d.]+)\s*\)', via, m[0])
    i = text.index("(network_out")
    text = text[:i] + re.sub(r"\(net .*?(?=\n\s*\(net |\Z)", net, text[i:], flags=re.S)
    print(f"  {merged} double vias merged")
    open(ses + ".merged", "w").write(text)
    return read(ses + ".merged")


b._read_ses = one_via_each
b.auto()
b.hide_refs()
b.outline()


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


F, I2, BK = "F.Cu", "In2.Cu", "B.Cu"
# a lane 1.5 mm wide stays open between VIN and +12V on every layer: the gate of Q1 is reached through it
for lay in (I2, BK):
    b.pour(rect(0.6, 43, 19.2, 57.2), lay, "VIN", priority=6)
    b.pour([(20.7, 44), (51.4, 44), (51.4, 62.5), (17.2, 62.5), (17.2, 58.2), (20.7, 58.2)], lay, "+12V", priority=6)
b.pour([(0.6, 43), (8.9, 43), (8.9, 34), (15.4, 34), (15.4, 43), (19.7, 43), (19.7, 51.45), (18.2, 51.45), (18.2, 57.2), (0.6, 57.2)], F, "VIN", priority=6)
b.pour([(20.4, 46.3), (25.5, 46.3), (25.5, 44), (51.4, 44), (51.4, 62.5), (17.2, 62.5), (17.2, 58.2), (21.2, 58.2), (21.2, 52.6), (20.4, 52.6)], F, "+12V", priority=6)
for lay in (I2, BK):
    b.pour(rect(16.4, 66.6, 24.7, 83.2), lay, "+12V_PUMP", priority=5)
    b.pour(rect(25.2, 66.6, 35.4, 83.2), lay, "+12V_FAN", priority=5)
    b.pour([(35.9, 66.6), (41.4, 66.6), (41.4, 72.8 if lay == I2 else 77.3), (61, 72.8 if lay == I2 else 77.3), (61, 84), (38, 84), (38, 78), (35.9, 78)], lay, "+12V_OUT", priority=5)
for lay in (F, BK):
    b.pour(rect(12.9, 80.9 if lay == F else 83.8, 25.2, 90.0), lay, "PUMP_OUT", priority=7)
    b.pour([(25.8, 80.9 if lay == F else 83.8), (38.6, 80.9 if lay == F else 83.8), (38.6, 86.8), (37.2, 86.8), (37.2, 90), (25.8, 90)], lay, "FAN_OUT", priority=7)
for net, pts in (("BUZZER", rect(40.4, 81.8, 43.9, 89.6)), ("BRAKE_LIGHT", [(44.3, 81.8), (46.6, 81.8), (46.6, 84.1), (48, 84.1), (48, 85.5), (46.6, 85.5), (46.6, 89.6), (44.3, 89.6)]),
                 ("SPARE2", [(52, 81.8), (55.9, 81.8), (55.9, 85), (49.4, 87.8), (49.4, 89.6), (46.9, 89.6), (46.9, 86.9), (52, 84.6)]),
                 ("SPARE1", [(56.3, 81.8), (59.9, 81.8), (59.9, 85.7), (58.6, 86.2), (52.4, 89.6), (49.8, 89.6), (49.8, 88.1), (56.3, 85.3)])):
    b.pour(pts, F, net, priority=7)
b.pour([(56, 16), (106, 16), (106, 60), (66, 60), (66, 56), (56, 56)], I2, "+3V3", priority=3, thermal=True)

for ref in ("J1", "J2"):
    for pad in b.fps[ref].Pads():
        pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)


def vias(net, pts, d=0.7, drill=0.35):
    mm = pcbnew.ToMM
    holes = [(mm(t.GetPosition().x), mm(t.GetPosition().y)) for t in b.board.GetTracks() if t.GetClass() == "PCB_VIA"]
    for x, y in pts:
        if all(math.hypot(x - a, y - c) > 0.65 for a, c in holes):
            b.via(x, y, net, d, drill)


def grid(cx, cy, nx, ny, px, py):
    return [(cx + (i - (nx - 1) / 2) * px, cy + (j - (ny - 1) / 2) * py) for i in range(nx) for j in range(ny)]


def at(ref):
    p = b.fps[ref].GetPosition()
    return pcbnew.ToMM(p.x), pcbnew.ToMM(p.y)


for ref, net in (("U9", "+12V_PUMP"), ("U10", "+12V_FAN"), ("U11", "+12V_OUT"), ("U12", "+12V_OUT")):
    x, y = at(ref)
    for vx, vy in grid(x, y, 4, 3, 1.05, 0.95):                              # under the switch: current and heat to In2 and B.Cu
        b.via(vx, vy, net, 0.6, 0.3, check=False)                            # the pad's paste windows carry no net and would refuse them


x, y = at("U3")
for vx, vy in grid(x, y, 2, 3, 1.3, 1.2):
    b.via(vx, vy, "GND", 0.6, 0.3, check=False)


def stitch(b):
    """After routing: vias where they fit, to join the layers of the pours and the ground."""
    for net, pts in (("VIN", grid(16.7, 46, 2, 5, 1.6, 1.6)), ("+12V", grid(29, 50, 4, 5, 1.8, 1.8)),
                     ("PUMP_OUT", grid(20, 85.6, 5, 2, 1.6, 1.4)), ("FAN_OUT", grid(32, 85.6, 5, 2, 1.6, 1.4))):
        vias(net, pts)
    mm = pcbnew.ToMM
    banned = [z.GetBoundingBox() for z in b.board.Zones() if z.GetIsRuleArea()]
    banned = [(mm(r.GetLeft()), mm(r.GetTop()), mm(r.GetRight()), mm(r.GetBottom())) for r in banned]
    power = [(0, 32, 21, 58), (19.5, 42, 53, 63), (12, 65, 62, 91)]
    for gx in range(3, 119, 5):
        for gy in range(3, 99, 5):
            for dx, dy in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1.5, 1.5), (-1.5, -1.5)):      # the closest free spot
                x, y = gx + dx, gy + dy
                if any(x0 - .5 < x < x1 + .5 and y0 - .5 < y < y1 + .5 for x0, y0, x1, y1 in banned) or any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in power):
                    continue
                if any(abs(mm(t.GetPosition().x) - x) < 1 and abs(mm(t.GetPosition().y) - y) < 1 for t in b.board.GetTracks() if t.GetClass() == "PCB_VIA"):
                    break
                if b.via(x, y, "GND", 0.6, 0.3):
                    break


exec(open(os.path.join(HERE, "silk.py")).read())


def pours(b):
    stitch(b)
    b.board.BuildConnectivity()                                             # else the filler takes the pours for islands and drops them


b.finish(pours=pours)

for f in (os.path.join(os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, "vehicle_controller"), x) for x in ("placement.json", "floorplan/placement.json")):
    if os.path.exists(f):                                                   # the design is public: no home folder in it
        t = open(f).read().replace(os.path.expanduser("~"), "~")
        open(f, "w").write(t)
