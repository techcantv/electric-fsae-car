"""Simple 3D bodies (envelope and pins from the makers' drawings) for the parts KiCad ships no model of: lib/fsae_s.3dshapes/*.step

    product_studio/.venv/bin/python hardware/gen_models.py      # only after a change here; the STEP files are kept in git
Footprint frame: x right, y up, z = 0 on the board, mm.
"""
import os

from build123d import Align, Box, Color, Compound, Pos, export_step

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib", "fsae_s.3dshapes")
os.makedirs(OUT, exist_ok=True)
LOW = (Align.CENTER, Align.CENTER, Align.MIN)
BLACK, METAL, NYLON, BEIGE = Color(0.12, 0.12, 0.13), Color(0.75, 0.75, 0.72), Color(0.16, 0.16, 0.17), Color(0.85, 0.82, 0.70)


def body(shape, color, label):
    shape.color, shape.label = color, label
    return shape


def save(name, parts):
    export_step(Compound(label=name, children=parts), os.path.join(OUT, name + ".step"))


def pins(xy, w, t, z0=-3.4, z1=1.0):
    return [body(Pos(x, y, z0) * Box(w, t, z1 - z0, align=LOW), METAL, "pin") for x, y in xy]


# Omron G2RL: 28.8 x 12.5 x 15.5 mm, coil pins at one end, two pairs of contact pins at the other
save("Relay_G2RL-1A-E", [body(Pos(3.75, -12.1, 0.2) * Box(12.5, 28.8, 15.5, align=LOW), BLACK, "case")] + pins([(0, 0), (7.5, 0)] + [(x, -y) for x in (0, 7.5) for y in (20, 25)], 0.8, 0.5))
save("Fuse_NANO2", [body(Pos(0, 0, 0) * Box(4.2, 2.69, 2.69, align=LOW), BEIGE, "body")] + [body(Pos(s * 2.55, 0, 0) * Box(1.0, 2.69, 2.69, align=LOW), METAL, "cap") for s in (-1, 1)])
# Molex Micro-Fit 3.0 right angle: housing from 1.04 mm behind pin 1 to 8.97 mm before it, open at the front
for rows, ns, side, high in ((1, (2, 3, 4), 3.38, 5.57), (2, (2, 3, 4, 5, 6), 3.62, 9.65)):
    for k in ns:
        w, cx = 3.0 * (k - 1) + 2 * side, 1.5 * (k - 1)
        shell = Pos(cx, 3.965, 0) * Box(w, 10.01, high, align=LOW)
        shell -= [Pos(3.0 * i, 6.0, 0.9 + 3.0 * r) * Box(2.5, 7.0, 2.5, align=LOW) for i in range(k) for r in range(rows)]
        parts = [body(shell, NYLON, "housing"), body(Pos(cx, 7.4, high) * Box(3.2, 3.0, 1.2, align=LOW), NYLON, "latch")]
        parts += pins([(3.0 * i, -3.0 * r) for i in range(k) for r in range(rows)], 0.64, 0.64, -3.2, 1.0)
        parts += [body(Pos(3.0 * i, 5.0, 1.8 + 3.0 * r) * Box(0.64, 5.0, 0.64, align=LOW), METAL, "contact") for i in range(k) for r in range(rows)]
        parts += [body(Pos(3.0 * i, -3.0, 1.0) * Box(0.64, 0.64, 4.0, align=LOW), METAL, "tail") for i in range(k) if rows == 2]
        save(f"MicroFit_RA_{rows}x{k}", parts)
print(len(os.listdir(OUT)), "models in", OUT)
