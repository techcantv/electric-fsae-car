"""Drawing helpers for sheets drawn by hand: positions in grid units of 2.54 mm. npi.sch checks every wire against the netlist."""
from sch_lib import uid

U = 2.54


class Sheet:
    def __init__(self, design, filename, title, paper="A3"):
        self.d, self.s = design, design.sheet(filename, title)
        self.s.paper = paper

    def block(self, name, x0, y0, x1, y1, note=None):
        self.d.group = name
        self.s.items.append(["rectangle", ["start", x0 * U, y0 * U], ["end", x1 * U, y1 * U],
                             ["stroke", ["width", 0.254], ["type", "dash"]], ["fill", ["type", "none"]], ["uuid", uid()]])
        self.s.text(name, (x0 + 1) * U, (y0 + 1.6) * U, size=2.0)
        if note:
            self.s.text(note, (x0 + 1) * U, (y1 - 1.2) * U, size=1.5)

    def w(self, *pts):
        self.s.wire(*[(x * U, y * U) for x, y in pts])

    def tag(self, net, x, y, dx=0, dy=-1):
        self.s.tag(net, (x * U, y * U), (dx * U, dy * U))

    def left(self, net, x, y):
        self.s.label(net, (x * U, y * U), "left")

    def right(self, net, x, y):
        self.s.label(net, (x * U, y * U), "right")

    def up(self, net, x, y):
        self.s.label(net, (x * U, y * U), "up")

    def down(self, net, x, y):
        self.s.label(net, (x * U, y * U), "down")

    def power(self, net, x, y, rot=0):
        self.s.power(net, (x * U, y * U), rot=rot)

    def part(self, lib, prefix, value, x, y, nets, fp, **kw):
        return self.s.place(lib, prefix, value, x * U, y * U, nets, footprint=fp, **kw)

    def two(self, lib, prefix, value, x, y, a, b, fp, horizontal=False, **kw):
        """Pin 1 (net a) at (x, y); pin 2 (net b) 3 units below, or to the right."""
        rot = 90 if horizontal else 0
        cx, cy = (x + 1.5, y) if horizontal else (x, y + 1.5)
        return self.part(lib, prefix, value, cx, cy, {"1": a, "2": b}, fp, rot=rot, **kw)
