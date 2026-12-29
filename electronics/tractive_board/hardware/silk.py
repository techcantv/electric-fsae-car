# What is printed: the three areas, their borders, every plug (run with exec inside gen_pcb.py).
TP_UP = ("TP8", "TP12")
for back in (False, True):
    for y in (YB + 0.4, YL - 0.4):
        for x0, x1 in ((1.0, 42.4), (87.4, 119.0)) if not back else ((1.0, 24.0), (36.0, 52.5), (75.0, 86.4), (112.0, 119.0)):
            rule(x0, y, x1, y, back)
    for x in (XP + 0.4, XV - 0.4):
        rule(x, 1.0, x, 34.5, back)
silk("HIGH VOLTAGE", 37.0, 3.4, 1.4); silk("PACK SIDE", 37.0, 5.8, 1.4); silk("live, relays open or not", 37.0, 8.2, 0.9); silk("101 V DC, 4 kA", 37.0, 10.2, 0.9)
silk("HIGH VOLTAGE", 64.4, 18.3, 1.2); silk("VEHICLE SIDE", 64.4, 20.5, 1.2); silk("up to 120 V DC", 64.4, 22.6, 0.9)
silk("HIGH VOLTAGE PRESENT", 61.0, 30.8, 0.8)
silk("BARRIER: NO WIRES", 13.0, 56.5, 1.2); silk("BARRIER", 111.5, 56.5, 1.2)
silk("PACK | VEHICLE", 50.0, 18.0, 1.0, False, 90)
silk("FSAE EV", 71.5, 80.2, 1.6); silk(f"TRACTIVE BOARD  rev {REV}", 71.5, 82.9, 1.3); silk("12 V SIDE", 71.5, 77.2, 1.6)
for t_, x_, y_ in (("SHUTDOWN", 16.5, 89.1), ("RELAYS", 31.0, 89.1), ("SIGNALS", 60.0, 89.1), ("LAMP", 87.5, 89.1), ("LAMP", 97.0, 89.1), ("PACK", 14.4, 3.2), ("PRE-R", 56.4, 14.4), ("SEVCON", 70.9, 14.4), ("VEHICLE", 91.2, 14.1), ("RUN", 3.6, 76.65), ("PLUS", 3.6, 79.8), ("STOP", 3.6, 83.2)):
    silk(t_, x_, y_, 0.8)
for t_, x_, y_ in (("F1  PV-4A10-2P", 26.0, 20.15), ("F2  PV-1A10-2P", 26.0, 31.41), ("F3  PV-6A10-2P", 94.0, 20.15), ("F4  PV-1A10-2P", 94.0, 31.41)):
    silk(t_, x_, y_, 1.2)
silk("HIGH VOLTAGE  PACK SIDE", 26.0, 35.0, 1.5, True); silk("HIGH VOLTAGE  VEHICLE SIDE", 66.0, 26.4, 1.0, True); silk("12 V SIDE", 48.0, 96.8, 1.5, True); silk("BARRIER", 12.0, 56.5, 1.2, True)
# every test point carries the name of its net
for r_ in sorted(b.fps):
    if r_.startswith("TP"):
        q_ = b.fps[r_].GetPosition()
        n_ = b.fps[r_].GetValue().replace("V_SGND", "SGND")
        silk(n_, q_.x / 1e6, q_.y / 1e6 + (-1.55 if r_ in TP_UP else 1.55), 0.8)
