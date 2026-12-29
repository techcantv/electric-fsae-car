"""Drawing helpers for sheets placed by hand. Positions in grid units of 2.54 mm, y down. npi.sch checks every wire against the netlist."""
import parts
from sch_lib import uid

U = 2.54
FP = {"0603R": "Resistor_SMD:R_0603_1608Metric", "1206R": "Resistor_SMD:R_1206_3216Metric", "2512R": "Resistor_SMD:R_2512_6332Metric",
      "0603C": "Capacitor_SMD:C_0603_1608Metric", "0805C": "Capacitor_SMD:C_0805_2012Metric", "1206C": "Capacitor_SMD:C_1206_3216Metric",
      "1210C": "Capacitor_SMD:C_1210_3225Metric"}
SOT23 = "Package_TO_SOT_SMD:SOT-23"
SO8, SO14, SO16 = (f"Package_SO:SOIC-{n}_3.9x{h}mm_P1.27mm" for n, h in ((8, "4.9"), (14, "8.7"), (16, "9.9")))


class Sheet:
    def __init__(self, design, filename, title, paper="A3"):
        self.d, self.s = design, design.sheet(filename, title)
        self.s.paper = paper

    def block(self, name, x0, y0, x1, y1, *notes, group=None):
        self.d.group = group or name
        self.s.items.append(["rectangle", ["start", round(x0 * U, 3), round(y0 * U, 3)], ["end", round(x1 * U, 3), round(y1 * U, 3)],
                             ["stroke", ["width", 0.254], ["type", "dash"]], ["fill", ["type", "none"]], ["uuid", uid()]])
        self.s.text(name, (x0 + 1) * U, (y0 + 1.6) * U, size=2.0)
        for i, n in enumerate(notes):
            self.s.text(n, (x0 + 1) * U, (y1 - 1.1 - 1.3 * (len(notes) - 1 - i)) * U, size=1.4)

    def note(self, t, x, y, size=1.4):
        self.s.text(t, x * U, y * U, size=size)

    def w(self, *pts):
        self.s.wire(*[(round(x * U, 3), round(y * U, 3)) for x, y in pts])

    def lab(self, net, x, y, way="right"):
        """The net's name one unit away from (x, y), on its own piece of wire."""
        dx, dy = {"right": (1, 0), "left": (-1, 0), "up": (0, -1), "down": (0, 1)}[way]
        self.w((x, y), (x + dx, y + dy))
        self.s.label(net, (round((x + dx) * U, 3), round((y + dy) * U, 3)), way)

    def tag(self, net, x, y, dx=0, dy=-1):
        self.s.tag(net, (x * U, y * U), (dx * U, dy * U))

    def pw(self, net, x, y, rot=0):
        self.s.power(net, (x * U, y * U), rot=rot)

    def part(self, lib, prefix, value, x, y, nets, fp, **kw):
        return self.s.place(lib, prefix, value, x * U, y * U, nets, footprint=fp, **kw)

    def two(self, lib, prefix, value, x, y, a, b, fp, horizontal=False, **kw):
        """Pin 1 (net a) at (x, y); pin 2 (net b) 3 units below, or to the right."""
        cx, cy = (x + 1.5, y) if horizontal else (x, y + 1.5)
        return self.part(lib, prefix, value, cx, cy, {"1": a, "2": b}, fp, rot=90 if horizontal else 0, **kw)

    def r(self, value, x, y, a, b, h=False, **kw):
        size = "2512R" if "1W" in value else "1206R" if "1206" in value else "0603R"
        return self.two("Device:R", "R", value, x, y, a, b, FP[size], h, **kw)

    def c(self, value, x, y, a, b="GND", h=False, **kw):
        size = "1206C" if "C0G" in value else "1210C" if "10uF 50V" in value else "0805C" if "uF" in value and value != "1uF" else "0603C"
        return self.two("Device:C", "C", value, x, y, a, b, FP[size], h, **kw)

    def diode_up(self, lib, value, x, y, k, a, fp, **kw):
        """Cathode at (x, y), anode 3 units below."""
        return self.part(lib, "D", value, x, y + 1.5, {"1": k, "2": a}, fp, rot=270, **kw)

    def clamp(self, x, y, net, rail):
        """BAV199 between GND and a rail, its middle at (x, y) reached from above: pin 1 left = GND, pin 2 right = rail."""
        return self.part("Diode:BAV99", "D", "BAV199", x, y + 2, {"1": "GND", "2": rail, "3": net}, SOT23, mirror="x", fields="under")

    def tp(self, net, x, y, rot=0):
        return self.part("Connector:TestPoint", "TP", net, x, y, {"1": net}, "TestPoint:TestPoint_Pad_D1.0mm", rot=rot, fields="under" if rot else "above")


assert parts
