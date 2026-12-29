# Silkscreen names of connectors, fuses, lamps and test points. Run by gen_pcb.py after the placement.
b.text("FSAE EV", 16.5, 21.5, 2.0)
b.text("VEHICLE CONTROLLER", 16.5, 24.4, 1.1)
b.text(f"rev {REV}", 16.5, 26.6, 1.1)
for ref in ("J1", "J2"):
    b.fps[ref].Reference().SetVisible(False)
for s_, x, y, size, rot in (
        ("APPS1", 17, 11.3, 1.0, 0), ("APPS2", 31.5, 11.3, 1.0, 0), ("BRAKE PRESSURE", 47.5, 11.3, 1.0, 0), ("DISPLAY", 66.5, 11.3, 1.0, 0), ("WHEELS + WATER", 91.7, 14.0, 1.0, 0),
        ("BMS CAN", 105.9, 17.5, 1.0, 90), ("COCKPIT", 108.8, 37.5, 1.0, 90), ("TRACTIVE BOARD", 68, 85.8, 1.0, 0), ("SHUTDOWN BOARD", 92.5, 85.8, 1.0, 0),
        ("PUMP", 19.5, 83.7, 1.0, 0), ("FAN", 30.5, 83.7, 1.0, 0), ("LIGHTS", 50.2, 79.4, 0.9, 90), ("+12V", 8, 42.6, 1.1, 0), ("0V", 8, 57.5, 1.1, 0),
        ("PUMP 10A", 20.8, 54.5, 0.9, 0), ("FAN 10A", 29.3, 54.5, 0.9, 0), ("LIGHTS 7.5A", 37.8, 54.5, 0.9, 0), ("LOGIC 3A", 46.2, 54.5, 0.9, 0)):
    t = b.text(s_, x, y, size)
    t.SetTextAngle(pcbnew.EDA_ANGLE(rot, pcbnew.DEGREES_T))


LAMPS = {"D5": "3V3", "D36": "RUN", "D37": "READY", "D38": "BMS", "D39": "MOTOR", "D40": "FAULT"}


def free_labels():
    """The names of small parts: at the closest place where they touch no pad, part or other text."""
    mm = pcbnew.ToMM
    box = lambda r: (mm(r.GetLeft()), mm(r.GetTop()), mm(r.GetRight()), mm(r.GetBottom()))
    taken = [box(p.GetBoundingBox()) for fp in b.fps.values() for p in fp.Pads()]
    taken += [box(g.GetBoundingBox()) for fp in b.fps.values() for g in fp.GraphicalItems() if g.GetLayer() == pcbnew.F_SilkS]
    taken += [box(d.GetBoundingBox()) for d in b.board.GetDrawings() if d.GetLayer() == pcbnew.F_SilkS]
    taken += [box(fp.GetBoundingBox(False)) for r, fp in b.fps.items() if r[0] in "USQDLY" or r == "J17"]
    names = LAMPS | {"TP1": "GND", "TP2": "12V", "TP3": "5V", "TP4": "3V3", "TP5": "A1", "TP6": "A2", "TP7": "WS", "TP8": "BL",
                      "SW2": "RST", "SW1": "BOOT", "JP1": "T1", "JP2": "T2", "J17": "SWD"}
    for ref, name in names.items():
        fp = b.fps[ref]
        name = name or fp.GetValue()
        x0, y0, x1, y1 = box(fp.GetBoundingBox(False))
        cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, len(name) * 0.72 + 0.1, 0.9
        ring = sorted(((cx + i * .25, cy + j * .25) for i in range(-30, 31) for j in range(-24, 25)),
                      key=lambda p: math.hypot(max(x0 - p[0] - w / 2, p[0] - w / 2 - x1, 0), max(y0 - p[1] - h / 2, p[1] - h / 2 - y1, 0)) + .02 * math.hypot(p[0] - cx, p[1] - cy))
        for x, y in ring:                                                    # the closest free place, at most 2.5 mm from the part
            if math.hypot(max(x0 - x - w / 2, x - w / 2 - x1, 0), max(y0 - y - h / 2, y - h / 2 - y1, 0)) > 2.5:
                continue
            if not any(x - w / 2 - .12 < c and a < x + w / 2 + .12 and y - h / 2 - .12 < e and f < y + h / 2 + .12 for a, f, c, e in taken):
                b.text(name, x, y, 0.8)
                taken.append((x - w / 2, y - h / 2, x + w / 2, y + h / 2))
                break
        else:
            print(f"silk: no room for {name} at {ref}")


free_labels()
