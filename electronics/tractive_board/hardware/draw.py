"""Drawing helpers for the sheets drawn by hand: positions in units of 2.54 mm, every part with its own reference."""
import parts
from sch_lib import uid

U = 2.54
SHEETS = []


class Sheet:
    def __init__(self, design, filename, title):
        self.d, self.s, self.q = design, design.sheet(filename, title), []
        SHEETS.append(self)

    def group(self, name):
        self.d.group = name

    def w(self, *pts):
        self.s.wire(*[(x * U, y * U) for x, y in pts])

    def frame(self, x0, y0, x1, y1, title):
        self.s.items.append(["rectangle", ["start", x0 * U, y0 * U], ["end", x1 * U, y1 * U], ["stroke", ["width", 0.254], ["type", "dash"]], ["fill", ["type", "none"]], ["uuid", uid()]])
        self.s.text(title, (x0 + 1) * U, (y0 + 1.5) * U, size=2.0)

    def note(self, text, x, y):
        self.s.text(text, x * U, y * U, size=1.5)

    def part(self, lib_id, ref, value, x, y, nets, footprint, **kw):
        if value not in parts.T and not ref.startswith(("TP", "JP", "H", "FID")):
            raise SystemExit(f"{ref}: {value} has no part number in parts.py")
        return self.s.place(lib_id, ref.rstrip("0123456789"), value, x * U, y * U, nets, ref=ref, footprint=footprint, **kw)

    def r(self, ref, value, x, y, a, b, **kw):          # pin 1 on top; rot=90: on the left
        self.part("Device:R", ref, value, x, y, {"1": a, "2": b}, parts.fp_of(value, parts.R0603), **kw)

    def c(self, ref, value, x, y, a, b, **kw):
        self.part("Device:C", ref, value, x, y, {"1": a, "2": b}, parts.fp_of(value, parts.C0603), **kw)

    def d2(self, ref, value, x, y, k, a, fp=parts.SOD123, sym="Device:D", **kw):   # rot=0: cathode left; 270: cathode on top; 90: anode on top; 180: anode left
        self.part(sym, ref, value, x, y, {"1": k, "2": a}, fp, **kw)

    def tag(self, net, x, y, dx=0, dy=-1):
        self.s.tag(net, (x * U, y * U), (dx * U, dy * U))

    def lab(self, net, x, y, d="right"):
        self.s.label(net, (x * U, y * U), d)

    def fl(self, net, x, y, rot=0):
        self.s.flag(net, x * U, y * U, rot=rot)

    def pw(self, net, x, y, rot=0):
        """A power symbol; drawn when the sheet is finished (flush), so it does not matter what comes first."""
        self.q.append((net, x, y, rot))

    def flush(self):
        for net, x, y, rot in self.q:
            at = (round(x * U, 2), round(y * U, 2))
            bare = [o for px, py, n, ref, o in self.s.pin_points if (round(px, 2), round(py, 2)) == at and n == net and not ref.startswith("#")]
            on = any(min(a[0], b[0]) - .01 <= at[0] <= max(a[0], b[0]) + .01 and min(a[1], b[1]) - .01 <= at[1] <= max(a[1], b[1]) + .01 for a, b in self.s.segments)
            if bare and not on:
                if net not in ("P_M", "V_M", "V_SGND"):      # a bare pin on a rail gets its symbol by itself
                    continue
                dx, dy = bare[0]                             # ... but these three would be drawn upside down
                self.w((x, y), (x + dx, y + dy))
                x, y, rot = x + dx, y + dy, 180 if dy < 0 else 0
            self.s.power(net, (x * U, y * U), rot=rot)
        self.q = []

    def tp(self, ref, net, x, y):
        self.part("Connector:TestPoint", ref, net, x, y, {"1": net}, parts.TP)

    def names(self, pins, x, y0, side, reach=2):
        for i, net in enumerate(pins):
            if net:
                self.w((x, y0 + i), (x + side * reach, y0 + i))
                self.s.label(net, ((x + side * reach) * U, (y0 + i) * U), "left" if side < 0 else "right")
