"""Distance between the three isolated copper groups, measured on the finished .kicad_pcb (rule EV.7.5.7 and EV.5.4.3).

    /usr/bin/python3 hardware/spacing.py BOARD.kicad_pcb [--out spacing.json] [--png spacing.png]

Every track, via, pad and filled zone of every copper layer is read with KiCad's own library and turned into polygons. The groups come
from the net names: P_ pack side, V_ vehicle side, X_MID the link inside the precharge relay's two poles, everything else 12 V side.
A pad without a net counts for the area it lies in. The 9 mm washer of each M4 screw counts as 12 V copper, because the screw touches the
metal box. The layers are laid on top of each other before measuring, so a pair on two different layers counts as if it were on one
("spacing applies between traces on the same layer and traces on different layers"). Slots are not credited, although they lengthen the real path.
Exit code 1 when a pair is under 5.0 mm.
"""
import json
import math
import sys

import numpy as np
import pcbnew

LIMIT, WASHER = 5.0, 4.5
NAMES = {"P": "PACK side", "V": "VEHICLE side", "L": "12 V side", "X": "X_MID (link between K1's poles)"}
LAYERS = [(pcbnew.F_Cu, "F.Cu"), (pcbnew.In1_Cu, "In1.Cu"), (pcbnew.In2_Cu, "In2.Cu"), (pcbnew.B_Cu, "B.Cu")]


def group(net, x, y):
    if net and not net.startswith("unconnected-"):
        return "P" if net.startswith("P_") else "V" if net.startswith("V_") else "X" if net.startswith("X_") else "L"
    return "L" if y > 56.5 else "P" if x < 50 else "V"


def read(board):
    """{group: {layer: SHAPE_POLY_SET}} and the counts."""
    poly = {g: {n: pcbnew.SHAPE_POLY_SET() for _, n in LAYERS} for g in NAMES}
    count = dict(tracks=0, vias=0, pads=0, zones=0, loose=[])
    err = pcbnew.FromMM(0.002)
    for t in board.GetTracks():
        p = t.GetPosition()
        g = group(t.GetNetname(), p.x / 1e6, p.y / 1e6)
        via = t.Type() == pcbnew.PCB_VIA_T
        count["vias" if via else "tracks"] += 1
        for lid, n in LAYERS:
            if t.IsOnLayer(lid):
                t.TransformShapeToPolygon(poly[g][n], lid, 0, err, pcbnew.ERROR_OUTSIDE)
    for fp in board.GetFootprints():
        for p in fp.Pads():
            c = p.GetPosition()
            x, y = c.x / 1e6, c.y / 1e6
            if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH:
                if p.GetDrillSize().x / 1e6 > 4:             # M4: the washer
                    pts = [(x + WASHER * math.cos(a), y + WASHER * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 180, endpoint=False)]
                    for n in ("F.Cu", "B.Cu"):
                        s = pcbnew.SHAPE_POLY_SET(); s.NewOutline()
                        for q in pts:
                            s.Append(pcbnew.FromMM(q[0]), pcbnew.FromMM(q[1]))
                        poly["L"][n].Append(s)
                continue
            if not p.IsOnCopperLayer():
                continue
            g = group(p.GetNetname(), x, y)
            count["pads"] += 1
            if not p.GetNetname() or p.GetNetname().startswith("unconnected-"):
                count["loose"].append(f"{fp.GetReference()}.{p.GetNumber()}: {NAMES[g]}")
            for lid, n in LAYERS:
                if p.IsOnLayer(lid):
                    p.TransformShapeToPolygon(poly[g][n], lid, 0, err, pcbnew.ERROR_OUTSIDE)
    for z in board.Zones():
        if z.GetIsRuleArea():
            continue
        count["zones"] += 1
        for lid, n in LAYERS:
            if z.IsOnLayer(lid):
                f = z.GetFilledPolysList(lid)
                if not f.OutlineCount():
                    count["loose"].append(f"zone {z.GetNetname()} on {n}: not filled")
                poly[group(z.GetNetname(), 0, 0)][n].Append(f)
    for g in poly:
        for n in poly[g]:
            poly[g][n].Simplify()
    return poly, count


def edges(ps):
    out = []
    for i in range(ps.OutlineCount()):
        for line in [ps.COutline(i)] + [ps.CHole(i, k) for k in range(ps.HoleCount(i))]:
            a = np.array([(line.CPoint(k).x, line.CPoint(k).y) for k in range(line.PointCount())], float) / 1e6
            if len(a) > 1:
                out.append(np.hstack([a, np.roll(a, -1, 0)]))
    return np.vstack(out) if out else np.zeros((0, 4))


def point_segment(p, s):
    """distance and foot of every point p (n, 2) on every segment s (m, 4)."""
    a, d = s[None, :, :2], (s[:, 2:] - s[:, :2])[None]
    t = np.clip(((p[:, None] - a) * d).sum(2) / np.maximum((d * d).sum(2), 1e-18), 0, 1)
    f = a + t[..., None] * d
    return np.hypot(*np.moveaxis(p[:, None] - f, 2, 0)), f


def nearest(e, f, reach=16.0):
    """(distance, point on e, point on f) between two edge sets; copper of two groups never overlaps (that would be a short, seen by DRC)."""
    if not len(e) or not len(f):
        return math.inf, None, None
    best = (math.inf, None, None)
    for a, b, swap in ((e, f, False), (f, e, True)):
        pts = a[:, :2]
        lo, hi = b.reshape(-1, 2).min(0) - reach, b.reshape(-1, 2).max(0) + reach
        pts = pts[((pts > lo) & (pts < hi)).all(1)]
        for i in range(0, len(pts), 200):
            d, foot = point_segment(pts[i:i + 200], b)
            k = np.unravel_index(d.argmin(), d.shape)
            if d[k] < best[0]:
                p, q = tuple(pts[i + k[0]]), tuple(foot[k])
                best = (float(d[k]), q, p) if swap else (float(d[k]), p, q)
    return best


def inside(ps_a, ps_b):
    """True when copper of the two groups overlaps in the projection."""
    s = pcbnew.SHAPE_POLY_SET(ps_a)
    s.BooleanIntersection(ps_b)
    return s.OutlineCount() > 0


def picture(poly, res, path, w, h):
    from PIL import Image, ImageDraw, ImageFont
    k = 14
    im = Image.new("RGB", (int(w * k) + 40, int(h * k) + 90), "white")
    dr = ImageDraw.Draw(im, "RGBA")
    col = {"P": (200, 60, 40, 110), "V": (230, 150, 20, 110), "L": (40, 110, 180, 110), "X": (120, 50, 160, 150)}
    for g, ls in poly.items():
        for ps in ls.values():
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            for i in sorted(range(ps.OutlineCount()), key=lambda i: -abs(ps.COutline(i).Area())):
                pts = lambda c: [(20 + c.CPoint(j).x / 1e6 * k, 20 + c.CPoint(j).y / 1e6 * k) for j in range(c.PointCount())]
                ld.polygon(pts(ps.COutline(i)), fill=col[g])
                for q in range(ps.HoleCount(i)):
                    ld.polygon(pts(ps.CHole(i, q)), fill=(0, 0, 0, 0))
            im.paste(Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB"))
    dr = ImageDraw.Draw(im)
    try:
        ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    except OSError:
        ft = None
    for r in res:
        if r["at"]:
            (x0, y0), (x1, y1) = r["at"]
            dr.line([(20 + x0 * k, 20 + y0 * k), (20 + x1 * k, 20 + y1 * k)], fill="black", width=5)
            dr.text((26 + (x0 + x1) / 2 * k, 6 + (y0 + y1) / 2 * k), f"{r['mm']:.2f} mm", fill="black", font=ft)
    x = 20
    for g in "PVLX":
        dr.rectangle([x, im.height - 45, x + 24, im.height - 21], fill=col[g][:3]); dr.text((x + 32, im.height - 46), NAMES[g], fill="black", font=ft); x += 60 + 13 * len(NAMES[g])
    im.save(path)


def main():
    pcb = sys.argv[1]
    opt = lambda n: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else None
    board = pcbnew.LoadBoard(pcb)
    poly, count = read(board)
    print(f"{count['tracks']} tracks, {count['vias']} vias, {count['pads']} pads, {count['zones']} zones on 4 layers")
    print("pads without a net: " + "; ".join(sorted(count["loose"])))
    flat = {}
    for g in poly:
        s = pcbnew.SHAPE_POLY_SET()
        for n in poly[g]:
            s.Append(poly[g][n])
        s.Simplify()
        flat[g] = s
    E = {g: edges(flat[g]) for g in flat}
    El = {g: {n: edges(poly[g][n]) for n in poly[g]} for g in poly}
    out, bad = [], 0
    for a, b_, lim in (("P", "L", LIMIT), ("V", "L", LIMIT), ("P", "V", LIMIT), ("X", "L", LIMIT), ("P", "X", None), ("X", "V", None)):
        d, p, q = nearest(E[a], E[b_])
        if inside(flat[a], flat[b_]):
            d, p, q = 0.0, None, None
        per = {n: round(nearest(El[a][n], El[b_][n])[0], 3) for _, n in LAYERS}
        out.append(dict(a=NAMES[a], b=NAMES[b_], mm=round(d, 3), limit=lim, at=[[round(v, 2) for v in p], [round(v, 2) for v in q]] if p else None, same_layer=per))
    px, xv = out[4]["mm"], out[5]["mm"]
    out.append(dict(a=NAMES["P"], b=NAMES["V"] + " by way of X_MID", mm=round(px + xv, 3), limit=LIMIT, at=None, same_layer={}))
    hv = pcbnew.SHAPE_POLY_SET(flat["P"]); hv.Append(flat["V"])
    bb = board.GetBoardEdgesBoundingBox()
    e = edges(hv).reshape(-1, 2)
    o = (bb.GetX() / 1e6 + 0.05, bb.GetY() / 1e6 + 0.05)
    w, h = bb.GetWidth() / 1e6 - 0.1, bb.GetHeight() / 1e6 - 0.1
    edge = min((e[:, 0] - o[0]).min(), (o[0] + w - e[:, 0]).min(), (e[:, 1] - o[1]).min())
    for r in out:
        ok = r["limit"] is None or r["mm"] >= r["limit"]
        bad += not ok
        r["ok"] = ok
        print(f"  {'ok  ' if ok else 'FAIL'} {r['a']} to {r['b']}: {r['mm']:.3f} mm" + (f" (at least {r['limit']})" if r["limit"] else "") + (f" at {r['at'][0]} - {r['at'][1]}" if r["at"] else "")
              + ("; on one layer: " + ", ".join(f"{k} {v}" for k, v in r["same_layer"].items()) if r["same_layer"] else ""))
    print(f"high voltage copper to the board edge: {edge:.2f} mm")
    least = min(r["mm"] for r in out if r["limit"])
    print(f"smallest isolation distance: {least:.3f} mm, {bad} pairs under {LIMIT} mm")
    if opt("--out"):
        json.dump(dict(board=pcb.split("/")[-1], smallest_mm=least, under_limit=bad, limit_mm=LIMIT, edge_mm=round(float(edge), 2), pairs=out, counts={k: v for k, v in count.items() if k != "loose"}, loose=count["loose"]), open(opt("--out"), "w"), indent=1)
    if opt("--png"):
        picture(poly, [r for r in out if r["limit"] and r["at"]], opt("--png"), w, h)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
