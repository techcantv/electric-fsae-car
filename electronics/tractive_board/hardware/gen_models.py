"""Simplified 3D bodies (envelope and pins, from the makers' drawings) for the parts KiCad has no model of: lib/tract.3dshapes/*.step

    python hardware/gen_models.py        # needs build123d
Footprint frame: x right, y up (KiCad's models), z = 0 on the board. Dimensions in mm.
"""
import os

from build123d import Align, Box, Color, Compound, Cylinder, Pos, Rot, export_step

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib", "tract.3dshapes")
os.makedirs(OUT, exist_ok=True)
LOW = (Align.CENTER, Align.CENTER, Align.MIN)
BLACK, METAL, CERAMIC, NYLON, BEIGE = Color(0.12, 0.12, 0.13), Color(0.75, 0.75, 0.72), Color(0.88, 0.86, 0.80), Color(0.15, 0.15, 0.16), Color(0.85, 0.82, 0.70)


def body(shape, color, label):
    shape.color, shape.label = color, label
    return shape


def save(name, parts):
    export_step(Compound(label=name, children=parts), os.path.join(OUT, name + ".step"))


def pins(xy, w, t, z0=-3.4, z1=1.0):
    return [body(Pos(x, y, z0) * Box(w, t, z1 - z0, align=LOW), METAL, "pin") for x, y in xy]


z = 11.98 - 5.15
f = [body(Pos(0, 0, z) * Rot(0, 90, 0) * Cylinder(4.9, 19), CERAMIC, "tube")]
f += [body(Pos(s * 14.25, 0, z) * Rot(0, 90, 0) * Cylinder(5.15, 9.5), METAL, "cap") for s in (-1, 1)]
f += [body(Pos(s * 19.2, 0, 1.5) * Box(0.8, 8, 9, align=LOW), METAL, "tab") for s in (-1, 1)] + pins([(s * 19.2, t * 2.55) for s in (-1, 1) for t in (-1, 1)], 0.8, 1.2, -4.0, 2.0)
save("Fuse_PV10x38", f)
save("Relay_G2RG", [body(Pos(3.75, -12.45, 0.2) * Box(12.8, 28.6, 25.7, align=LOW), BLACK, "case")] + pins([(0, 0), (7.5, 0), (0, -20), (0, -25), (7.5, -20), (7.5, -25)], 1.0, 0.5))
save("Relay_G2RL-2", [body(Pos(3.75, -12.1, 0.2) * Box(12.5, 28.8, 15.5, align=LOW), BLACK, "case")] + pins([(0, 0), (7.5, 0)] + [(x, -y) for x in (0, 7.5) for y in (15, 20, 25)], 0.8, 0.5))
save("Fuse_NANO2", [body(Pos(0, 0, 0) * Box(4.2, 2.69, 2.69, align=LOW), BEIGE, "body")] + [body(Pos(s * 2.55, 0, 0) * Box(1.0, 2.69, 2.69, align=LOW), METAL, "cap") for s in (-1, 1)])
for n in (2, 4, 6, 12):
    k = n // 2
    w = 3.0 * (k - 1) + 6.65
    save(f"MicroFit_{n}", [body(Pos(1.5 * (k - 1), -1.5, 0) * Box(w, 8.77 - 1.6, 9.91, align=LOW) - Pos(1.5 * (k - 1), -1.5, 2.0) * Box(w - 1.6, 5.8, 9, align=LOW), NYLON, "housing"),
                            body(Pos(1.5 * (k - 1), -5.6, 0) * Box(4, 1.4, 6.5, align=LOW), NYLON, "latch")] + pins([(3.0 * i, -3.0 * r) for i in range(k) for r in (0, 1)], 0.64, 0.64, -3.0, 8.0))
for n in (2, 4, 6, 8):
    k = n // 2
    w = 4.2 * (k - 1) + 5.4
    save(f"MiniFit_{n}", [body(Pos(2.1 * (k - 1), -2.75, 0) * Box(w, 9.6, 12.8, align=LOW) - Pos(2.1 * (k - 1), -2.75, 3.0) * Box(w - 1.4, 8.2, 12, align=LOW), BEIGE, "housing"),
                          body(Pos(2.1 * (k - 1), -8.2, 0) * Box(4, 1.4, 9, align=LOW), BEIGE, "latch")] + pins([(4.2 * i, -5.5 * r) for i in range(k) for r in (0, 1)], 1.07, 1.07, -3.5, 10.0))
print(len(os.listdir(OUT)), "models in", OUT)
