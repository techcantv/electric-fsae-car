# Placement helpers (run with exec inside gen_pcb.py: they use its b).


def value_of(fp):
    return re.sub(r" (0402|0603|1206)$", "", fp.GetValue())


def nets_of(r):
    return {p.GetNetname() for p in b.fps[r].Pads()}


def key(r):
    return re.match(r"[A-Z]+", r)[0], int(re.search(r"\d+", r)[0])


def part(value, *nets, grp=None):
    """The first part not placed yet with this value and these nets."""
    for r in sorted(b.fps, key=key):
        if r not in b.placed and value_of(b.fps[r]) == value and set(nets) <= nets_of(r) and (grp is None or b.groups.get(r) == grp):
            return r
    raise SystemExit(f"no {value} on {nets} {grp or ''}")


def pin(ref, net):
    return next(p.GetNumber() for p in b.fps[ref].Pads() if p.GetNetname() == net and p.GetNumber())


def aim(ref, x, y, pad, toward, back=False):
    """ref at (x, y), turned so that `pad` (or the middle of several) points `toward`."""
    d = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}[toward]
    best = None
    for rot in (0, 90, 180, 270):
        b._put(b.fps[ref], x, y, rot, back)
        q = [b.pad(ref, p) for p in ([pad] if isinstance(pad, str) else pad)]
        px, py = (sum(t) / len(q) for t in zip(*q))
        s = (px - x) * d[0] + (py - y) * d[1]
        if best is None or s > best[0] + 1e-6:
            best = (s, rot)
    return b.fixed(ref, x, y, best[1], back)


def close(ref, x, y, back=False, both=True):
    for r in (2.5, 5, 9, 16, 40):
        for side in ((back, not back) if both else (back,)):
            try:
                return b.near(ref, x, y, rots=(0, 90, 180, 270), back=side, sides=(side,), rmax=r)
            except SystemExit:
                pass
    raise SystemExit(f"{ref} ({b.fps[ref].GetValue()}): no room by {x:.1f}, {y:.1f}")


def by(ref, owner, net, d=1.4, back=None, both=True):
    """ref right outside the owner's pad on `net` (or pad number), on the owner's side first."""
    back = b.fps[owner].IsFlipped() if back is None else back
    ox, oy = (t / 1e6 for t in (b.fps[owner].GetPosition().x, b.fps[owner].GetPosition().y))
    px, py = b.pad(owner, net if net.isdigit() else pin(owner, net))
    k = 1 + d / max(math.hypot(px - ox, py - oy), 0.1)
    return close(ref, ox + (px - ox) * k, oy + (py - oy) * k, back, both)


def bar(net, layer, pts, w):
    """A current path the router may not cut: a wide track."""
    for p, q in zip(pts, pts[1:]):
        t = pcbnew.PCB_TRACK(b.board)
        t.SetStart(pcbnew.VECTOR2I_MM(*p)); t.SetEnd(pcbnew.VECTOR2I_MM(*q))
        t.SetWidth(pcbnew.FromMM(w)); t.SetLayer(b.layer(layer)); t.SetNet(b.nets[net])
        b.board.Add(t)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def stitch(x, y, net="GND", d=0.5, drill=0.25, gap=0.62):
    holes = [(t.GetPosition().x / 1e6, t.GetPosition().y / 1e6) for t in b.board.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
    if 0.8 < x < W - 0.8 and 0.8 < y < H - 0.8 and all(math.hypot(x - p, y - q) > gap for p, q in holes):
        return b.via(x, y, net, d, drill, 0.27)


def label(s, x, y, size, back=False):
    t = b.text(s, x, y, size, "B.SilkS" if back else "F.SilkS")
    if back:
        t.SetMirrored(True)




_fixed = b.fixed


def fixed(ref, x, y, rot=0, back=False):
    """b.fixed(), but a collision says with what."""
    try:
        return _fixed(ref, x, y, rot, back)
    except SystemExit as e:
        me = b.courtyard(b.fps[ref])
        hit = [r for r in b.placed for q in (b.courtyard(b.fps[r]),) if me[0] < q[2] + .3 and q[0] < me[2] + .3 and me[1] < q[3] + .3 and q[1] < me[3] + .3]
        raise SystemExit(f"{e}: courtyard {[round(v, 2) for v in me]}; near {[(r, [round(v, 2) for v in b.courtyard(b.fps[r])]) for r in hit]}") from None


b.fixed = fixed
