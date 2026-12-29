# Barriers and planes before routing, fills after it (run with exec inside gen_pcb.py).
F, I1, I2, BK = "F.Cu", "In1.Cu", "In2.Cu", "B.Cu"


def fence(pts):
    z = b._zone(pts)
    z.SetIsRuleArea(True); z.SetLayerSet(pcbnew.LSET.AllCuMask(4))
    z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    b.board.Add(z)


def disc(x, y, r, n=48):
    return [(min(max(x + r * math.cos(2 * math.pi * i / n), 0), W), min(max(y + r * math.sin(2 * math.pi * i / n), 0), H)) for i in range(n)]


fence(rect(0, YB, W, YL))
fence(rect(XP, 0, XV, 42.9)); fence(rect(XP, 46.1, XV, YB))      # open only where X_MID crosses, and nothing else fits past its 2.2 mm
for h_ in ("H1", "H2"):
    fence(disc(*HOLES[h_], RHV))
for h_ in ("H3", "H4"):
    fence(disc(*HOLES[h_], WASHER + 0.3))
for r_ in (rect(0, 0, W, 1.0), rect(0, 0, 1.0, YB), rect(W - 1.0, 0, W, YB)):      # high voltage copper 1 mm from the edge
    fence(r_)
bar("X_MID", F, [(46.25, 44.5), (53.75, 44.5)], 1.5)

PACK, VEH, LV = rect(1.0, 1.0, XP, YB), rect(XV, 1.0, W - 1.0, YB), rect(0.3, YL, W - 0.3, H - 0.3)
SGZ = [(XV, 1.0), (84.5, 1.0), (84.5, 36.5), (93.2, 36.5), (93.2, YB), (XV, YB)]
VMZ = [(85.2, 1.0), (W - 1.0, 1.0), (W - 1.0, YB), (93.9, YB), (93.9, 35.8), (85.2, 35.8)]
b.pour(LV, I1, "GND", 0, 0.25, 0.25, True)
b.pour(PACK, I1, "P_M", 0, 0.7, 0.25, True)
b.pour(SGZ, I1, "V_SGND", 0, 0.7, 0.25, True)
b.pour(VMZ, I1, "V_M", 0, 0.7, 0.25, True)

# the spine of every current path as a wide track, which the router cannot cross; the pours below widen it
bar("P_BATP", F, [(20.0, 4.2), (13.8, 12.4), (7.4, 17.0), (6.8, 22.7)], 2.0)
bar("P_HV", F, [(45.2, 17.6), (41.0, 17.6), (41.0, 39.5), (46.0, 39.5)], 2.2); bar("P_HV", F, [(45.2, 22.7), (41.0, 22.7)], 2.2)
bar("V_PRE", F, [(53.75, 39.5), (53.65, 38.0), (53.65, 4.2), (56.4, 4.2)], 1.6)
bar("V_HV", F, [(56.4, 9.7), (57.6, 11.0), (57.6, 20.2), (109.0, 20.2)], 2.5); bar("V_HV", F, [(68.4, 20.2), (68.4, 39.5)], 2.0)
bar("V_BUSP", F, [(87.0, 4.2), (83.7, 4.2), (83.7, 13.7), (109.2, 13.7), (113.2, 17.6), (113.2, 22.7)], 2.0)
bar("VSDC", I2, [(32.4, 79.2), (38.7, 75.2), (47.7, 75.2)], 2.0)
# the current paths, poured before the router runs
b.pour([(18.6, 2.6), (21.4, 2.6), (21.4, 6.0), (10.0, 17.0), (10.0, 24.6), (5.2, 24.6), (5.2, 16.0), (12.5, 13.3)], F, "P_BATP", 2, 0.7, 0.3)
b.pour([(46.9, 15.9), (46.9, 24.6), (42.8, 24.6), (42.8, 37.2), (47.2, 37.2), (47.2, 41.2), (39.2, 41.2), (39.2, 15.9)], F, "P_HV", 2, 0.7, 0.3)
b.pour([(53.0, 41.2), (55.0, 41.2), (55.0, 6.2), (57.8, 6.2), (57.8, 2.6), (53.0, 2.6)], F, "V_PRE", 2, 0.7, 0.3)
b.pour([(56.2, 7.9), (58.2, 7.9), (58.2, 17.0), (110.6, 17.0), (110.6, 26.5), (69.8, 26.5), (69.8, 41.2), (67.0, 41.2), (67.0, 24.6), (56.2, 24.6)], F, "V_HV", 2, 0.7, 0.3)
bar("V_KEY", I2, [(60.9, 39.5), (60.9, 4.2), (68.8, 4.2)], 2.0)
b.pour([(88.5, 33.4), (110.8, 33.4), (110.8, 37.6), (101.2, 37.6), (101.2, 42.0), (92.6, 42.0), (92.6, 37.6), (88.5, 37.6)], F, "V_LEDN", 2, 0.7, 0.3)      # cools Q100
b.pour([(82.4, 2.5), (88.4, 2.5), (88.4, 5.9), (85.0, 5.9), (85.0, 12.1), (111.4, 12.1), (114.9, 15.9), (114.9, 24.6), (111.6, 24.6), (111.6, 15.2), (82.4, 15.2)], F, "V_BUSP", 2, 0.7, 0.3)
b.pour([(10.4, 84.2), (13.4, 84.2), (13.4, 88.2), (19.4, 91.4), (19.4, 93.8), (13.8, 93.8), (10.4, 90.4)], F, "SDC_IN", 3, 0.25, 0.3)
b.pour([(15.6, 84.2), (27.0, 84.2), (27.0, 78.2), (21.2, 78.2), (21.2, 83.2), (15.6, 83.2)], F, "SDC_F", 3, 0.25, 0.3)
b.pour([(28.6, 84.0), (33.0, 84.0), (33.0, 80.6), (50.0, 77.0), (50.0, 72.2), (28.6, 72.2)], I2, "VSDC", 2, 0.25, 0.3)      # 3.6 A for 75 ms per relay
for x_, y_ in ((31.9, 78.8), (31.9, 79.7), (32.8, 78.8), (32.8, 79.7)):
    assert b.via(x_, y_, "VSDC", 0.7, 0.35), "a via of VSDC does not fit"
b.pour([(28.9, 78.3), (33.4, 78.3), (33.4, 80.2), (28.9, 80.2)], F, "VSDC", 3, 0.25, 0.3)
for x_, net_, j_ in ((38.8, "COIL_M", 28.0), (47.8, "COIL_P", 34.0)):
    b.pour(rect(x_ - 0.95, 73.7, x_ + 0.95, 77.0), F, "VSDC", 3, 0.25, 0.3); b.pour([(x_ - 0.95, 81.9), (x_ + 0.95, 81.9), (x_ + 2.0, 84.0), (x_ + 2.0, 85.7), (x_ - 0.95, 85.7)], F, net_, 3, 0.25, 0.3)
    for i_ in (-0.4, 0.55):
        assert b.via(x_ + i_, 75.2, "VSDC", 0.8, 0.45) and b.via(x_ + i_, 84.2, net_, 0.8, 0.45)
    assert b.via(x_ + 0.5, 85.2, net_, 0.8, 0.45) and b.via(x_ + 1.5, 84.7, net_, 0.8, 0.45) and b.via(x_, 74.2, "VSDC", 0.8, 0.45)
    b.pour([(x_ - 1.2, 83.4), (x_ + 2.0, 83.4), (x_ + 2.0, 85.8), (j_ + 1.4, 93.8), (j_ - 1.2, 93.8), (j_ - 1.2, 91.6)], BK, net_, 3, 0.3, 0.3)


def on_pad(x, y, m=0.45):
    return any(q.HitTest(pcbnew.VECTOR2I_MM(x, y), pcbnew.FromMM(m)) for f in b.fps.values() for q in f.Pads())


def fills(b):
    for x in range(12, 110, 5):
        for y in range(62, 99, 5):
            if not on_pad(x, y):
                stitch(float(x), float(y), "GND", 0.6, 0.3)
    for lay in (F, I2, BK):
        b.pour(LV, lay, "GND", 0, 0.25, 0.25, True)
        b.pour(PACK, lay, "P_M", 0, 0.7, 0.25, True)
        b.pour(SGZ, lay, "V_SGND", 0, 0.7, 0.25, True)
        b.pour(VMZ, lay, "V_M", 0, 0.7, 0.25, True)
    b.board.BuildConnectivity()



def silk(s, x, y, size, back=False, rot=0):
    t = b.text(s, x, y, size, "B.SilkS" if back else "F.SilkS")
    t.SetMirrored(back)
    if rot:
        t.SetTextAngleDegrees(rot)


def rule(x0, y0, x1, y1, back):
    s = pcbnew.PCB_SHAPE(b.board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(pcbnew.VECTOR2I_MM(x0, y0)); s.SetEnd(pcbnew.VECTOR2I_MM(x1, y1)); s.SetLayer(pcbnew.B_SilkS if back else pcbnew.F_SilkS); s.SetWidth(pcbnew.FromMM(0.25)); b.board.Add(s)


exec(open(os.path.join(HERE, "silk.py")).read())
b.finish(pours=fills, gnd=False)
