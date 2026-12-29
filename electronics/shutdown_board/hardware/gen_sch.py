"""Schematic of the shutdown board of an electric Formula SAE style car: BSPD, BMS and IMD latches, status lamps. No programmable part.

    python3 -m npi.sch.check hardware/gen_sch.py      # regenerate + netlist parity + ERC + BOM

Every sheet is placed by hand (draw.py). Four separate 5 V supplies: B = BSPD, I = IMD, M = BMS, L = lamps and status. Net name endings say
which one a signal belongs to. _N = active low. Component values are worked out in calc/thresholds.py; calc/check_values.py compares.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_lib  # noqa: E402

gen_lib.main()
import parts  # noqa: E402
from draw import SO8, SO14, SO16, SOT23, Sheet  # noqa: E402
from sch_lib import Design  # noqa: E402

NAME = "fsae_ev_shutdown_board"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
d = Design(OUT, "FSAE EV shutdown board")
d.mpn, d.lcsc = dict(parts.MPN), dict(parts.LCSC)
MF1 = "Connector_Molex:Molex_Micro-Fit_3.0_43650-0{n}00_1x0{n}_P3.00mm_Horizontal"
MF2 = "Connector_Molex:Molex_Micro-Fit_3.0_43045-{p:02d}00_2x0{r}_P3.00mm_Horizontal"
SMA, SMB, SMC, SOD123 = "Diode_SMD:D_SMA", "Diode_SMD:D_SMB", "Diode_SMD:D_SMC", "Diode_SMD:D_SOD-123"
QUAD = "Package_DFN_QFN:WQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm"
CP = {1: ("4", "2", "16"), 2: ("6", "5", "15"), 3: ("11", "9", "13"), 4: ("8", "7", "14")}          # unit -> +, -, output pin


NEAR = {}                                                             # capacitor -> (chip, net): gen_pcb.py puts it at that chip's pin


def dec(h, chip, value, x, y, net):
    NEAR[str(h.c(value, x, y, net))] = (chip, net)


def conn1(h, ref, value, x, y, nets, **kw):
    """Single row, pins to the right."""
    n = len(nets)
    return h.part(f"Connector_Generic:Conn_01x0{n}", "J", value, x, y, {str(i + 1): v for i, v in enumerate(nets)}, MF1.format(n=n), ref=ref, mirror="y", **kw)


def conn2(h, ref, value, x, y, nets, **kw):
    n = len(nets)
    return h.part(f"Connector_Generic:Conn_02x0{n // 2}_Top_Bottom", "J", value, x, y, {str(i + 1): v for i, v in enumerate(nets)},
                  MF2.format(p=n, r=n // 2), ref=ref, **kw)


def cmp4(h, ref, unit, x, y, plus, minus, out, flip=False):
    """One comparator of a TLV9024; + on top, or - on top with flip."""
    a, b, c = CP[unit]
    h.part("fsae_s:TLV9024RTE", "U", "TLV9024", x, y, {a: plus, b: minus, c: out}, QUAD, ref=ref, unit=unit, mirror="x" if flip else None, fields="above")


def cmp4_power(h, ref, x, y, rail):
    h.part("fsae_s:TLV9024RTE", "U", "TLV9024", x, y, {"1": rail, "12": "GND", "17": "GND", "3": None, "10": None}, QUAD, ref=ref, unit=5, fields="right")
    dec(h, ref, "100nF", x + 7, y - 1.5, rail)


def gate_power(h, lib, ref, value, unit, x, y, rail, fp=SO14):
    h.part(lib, "U", value, x, y, {"14": rail, "7": "GND"}, fp, ref=ref, unit=unit, fields="right")
    dec(h, ref, "100nF", x + 7, y - 1.5, rail)


def ff(h, ref, unit, x, y, n):
    """Half a 74HC74; n: D, C, S_N, R_N, Q, Q_N."""
    pins = ("2", "3", "4", "1", "5", "6") if unit == 1 else ("12", "11", "10", "13", "9", "8")
    h.part("74xx:74HC74", "U", "74HC74", x, y, dict(zip(pins, n)), SO14, ref=ref, unit=unit, fields="right")


def reset(h, x, y, k):
    """The reset button as one domain sees it: filter 24 ms, Schmitt trigger. Pressed = low, let go = rising edge = reset."""
    h.lab("RST_IN", x, y, "left")
    h.w((x, y), (x + 1, y))
    h.r("47k", x + 1, y, "RST_IN", f"RST_F_{k}", True)
    h.w((x + 4, y), (x + 14, y))
    h.tag(f"RST_F_{k}", x + 5, y)
    h.r("47k", x + 7, y, f"RST_F_{k}", "GND")
    h.c("1uF", x + 11, y, f"RST_F_{k}")
    h.part("74xGxx:SN74LVC1G14DBV", "U", "74HC1G14", x + 20, y, {"1": None, "2": f"RST_F_{k}", "3": "GND", "4": f"RELEASE_{k}", "5": f"+5V{k}"},
           "Package_TO_SOT_SMD:SOT-353_SC-70-5", ref={"B": "U34", "M": "U35", "I": "U36"}[k], fields="right")
    h.w((x + 25, y), (x + 27, y))
    h.lab(f"RELEASE_{k}", x + 27, y)
    dec(h, {"B": "U34", "M": "U35", "I": "U36"}[k], "100nF", x + 34, y - 1, f"+5V{k}")


def relay(h, ref, x, y, gate, a, b, tp):
    """Relay with its driver below: coil from +12VP, contact between a and b."""
    n = ref[1:]
    h.part("Relay:G2RL-1A-E", "K", "G2RL-1A-E DC12", x, y, {"A1": "+12VP", "A2": f"COIL{n}", "13": a, "14": b}, "Relay_THT:Relay_SPST_Omron_G2RL-1A-E", ref=ref,
           fields="right")
    h.part("fsae_s:SZNUD3124", "Q", "SZNUD3124", x - 5.5, y + 7, {"1": gate, "2": "GND", "3": f"COIL{n}"}, SOT23, ref=f"Q{n}", fields="below")
    h.w((x - 2, y + 3), (x - 2, y + 6))
    h.tag(f"COIL{n}", x - 2, y + 4.5, 1, 0)
    h.w((x - 12, y + 7), (x - 9, y + 7))
    h.lab(gate, x - 12, y + 7, "left")
    h.tp(tp, x - 10.5, y + 7)


# ================================================================= 1 supplies
h = Sheet(d, "supplies.kicad_sch", "12 V input, four 5 V supplies")
h.block("12 V from the master switch", 8, 8, 100, 34, "After the GLVMS, before nothing else: this board must see 12 V whenever the low voltage system is on. Fuse the feed at 10 A or less.",
        group="input")
conn1(h, "J1", "12V IN", 14, 18, ["+12V_IN", "GND"])
h.w((16, 18), (22, 18)), h.tag("+12V_IN", 19, 18)
h.w((16, 19), (18, 19), (18, 21)), h.pw("GND", 18, 21)
h.part("Device:Fuse", "F", "5A", 23.5, 18, {"1": "+12V_IN", "2": "V_FUSED"}, "Fuse:Fuse_Littelfuse-NANO2-451_453", rot=90, ref="F1")
h.w((25, 18), (41, 18)), h.tag("V_FUSED", 28, 18)
h.part("Device:D_TVS", "D", "SMCJ24CA", 34, 19.5, {"1": "V_FUSED", "2": "GND"}, SMC, rot=270)
h.part("fsae_s:PMOS_DPAK", "Q", "FDD5614P", 43, 19, {"1": "PG", "2": "V_FUSED", "3": "+12VP"}, "Package_TO_SOT_SMD:TO-252-2", rot=90, ref="Q7", fields="above")
h.w((45, 18), (86, 18))
h.w((43, 21), (43, 23), (51, 23)), h.tag("PG", 46, 23, 0, 1)
h.diode_up("Device:D_Zener", "12V", 51, 20, "+12VP", "PG", SOD123)
h.w((51, 18), (51, 20))
h.r("10k", 47, 23, "PG", "GND")
h.c("10uF 50V", 60, 18, "+12VP"), h.c("10uF 50V", 66, 18, "+12VP"), h.c("100nF", 72, 18, "+12VP")
h.pw("+12VP", 80, 18), h.w((80, 18), (81, 18))
h.tp("+12VP", 86, 18), h.tp("GND", 90, 24, 180), h.w((90, 24), (94, 24)), h.tp("GND", 94, 24, 180), h.w((92, 24), (92, 26)), h.pw("GND", 92, 26)
for i, n in enumerate(("GND", "+12VP", "PRE5_B", "PRE5_I", "PRE5_M", "PRE5_L")):          # a connector, a FET and resistors feed these: told to the rule check
    h.s.flag(n, (112 + 8 * i) * 2.54, 16 * 2.54)
h.note("Power flags for the rule check", 108, 10)
for i, (k, what) in enumerate((("B", "BSPD"), ("I", "IMD"), ("M", "BMS"), ("L", "Lamps and status"))):
    x, y = 8 + 78 * (i % 2), 38 + 34 * (i // 2)
    h.block(f"5 V for {what}", x, y, x + 74, y + 30, "100 ohm and the Zener diode: a regulator shorted through gives 5.6 V, not 12 V, and nothing gets hot.", group=f"supply_{k}")
    yy = y + 9
    v = f"PRE5_{k}"
    h.pw("+12VP", x + 4, yy), h.w((x + 4, yy), (x + 6, yy))
    h.r("100 1W", x + 6, yy, "+12VP", v, True)
    h.w((x + 9, yy), (x + 17, yy)), h.tag(v, x + 11, yy)
    dec(h, f"U{i + 1}", "2.2uF", x + 14, yy, v)
    h.part("fsae_s:NCV4264-2C", "U", "NCV4264-2C", x + 22, yy, {"1": v, "2": "GND", "3": f"+5V{k}"}, "Package_TO_SOT_SMD:SOT-223-3_TabPin2", ref=f"U{i + 1}", fields="below")
    h.w((x + 27, yy), (x + 52, yy)), h.w((x + 27, yy + 1), (x + 28, yy + 1), (x + 28, yy + 3)), h.pw("GND", x + 28, yy + 3)
    dec(h, f"U{i + 1}", "10uF", x + 33, yy, f"+5V{k}")
    h.diode_up("Device:D_Zener", "5.6V 1.5W", x + 39, yy, f"+5V{k}", "GND", SMA)
    h.pw(f"+5V{k}", x + 44, yy)
    h.tp(f"+5V{k}", x + 48, yy)
    h.part("fsae_s:MAX809", "U", "MAX809L", x + 56.5, yy, {"3": f"+5V{k}", "2": f"POR_{k}_N", "1": "GND"}, SOT23, ref=f"U{30 + i}", fields="below")
    h.w((x + 61, yy), (x + 63, yy)), h.lab(f"POR_{k}_N", x + 63, yy)
    h.w((x + 61, yy + 1), (x + 62, yy + 1), (x + 62, yy + 3)), h.pw("GND", x + 62, yy + 3)
    dec(h, f"U{30 + i}", "100nF", x + 56, yy + 7, f"+5V{k}")

# ================================================================= 2 sensors
h = Sheet(d, "sensors.kicad_sch", "BSPD sensor inputs and their copies")
for i, (ref, val, k) in enumerate((("J5", "BRAKE 1", "P1"), ("J6", "BRAKE 2", "P2"))):
    y = 8 + 30 * i
    h.block(f"Brake pressure {i + 1} ({'front' if i == 0 else 'rear'}): 0.5 V at 0 bar, 4.5 V at 207 bar", 8, y, 88, y + 28, group=f"sensor_{k.lower()}")
    h.part("fsae_s:TLE4250-2G", "U", "TLE4250-2G", 24, y + 8, {"3": "+12VP", "1": "+5VB", "4": f"VS_{k}", "2": "GND", "5": "GND"}, "fsae_s:Infineon_PG-SCT595-5",
           ref=f"U{5 + i}", fields="below")
    dec(h, f"U{5 + i}", "100nF", 12, y + 7, "+12VP")
    h.w((29, y + 7), (37, y + 7)), h.tag(f"VS_{k}", 32, y + 7)
    h.w((29, y + 9), (30, y + 9), (30, y + 12)), h.w((29, y + 10), (30, y + 10)), h.pw("GND", 30, y + 12)
    dec(h, f"U{5 + i}", "2.2uF", 37, y + 7, f"VS_{k}")
    conn1(h, ref, val, 14, y + 19, [f"VS_{k}", "GND", f"SIG_{k}"])
    h.w((16, y + 18), (18, y + 18)), h.lab(f"VS_{k}", 18, y + 18)
    h.w((16, y + 19), (24, y + 19), (24, y + 24)), h.pw("GND", 24, y + 24)
    h.w((16, y + 20), (56, y + 20)), h.tag(f"SIG_{k}", 29, y + 20)
    h.c("10nF", 36, y + 20, f"SIG_{k}"), h.r("100k", 42, y + 20, f"SIG_{k}", "GND")
    h.r("10k", 56, y + 20, f"SIG_{k}", f"S_{k}", True)
    h.w((59, y + 20), (80, y + 20)), h.c("100nF", 63, y + 20, f"S_{k}"), h.clamp(71, y + 20, f"S_{k}", "+5VB")
    h.tp(f"S_{k}", 76, y + 20), h.lab(f"S_{k}", 80, y + 20)
h.block("Battery current: LEM DHAB S/124, two outputs, +-75 A and +-500 A, 2.5 V at 0 A", 8, 68, 160, 102,
        "The test coil (CS+ and CS- jacks) goes through the opening of this sensor in the battery box and does not touch this board.", group="sensor_i")
h.part("fsae_s:TLE4250-2G", "U", "TLE4250-2G", 24, 76, {"3": "+12VP", "1": "+5VB", "4": "VS_I", "2": "GND", "5": "GND"}, "fsae_s:Infineon_PG-SCT595-5", ref="U7", fields="below")
dec(h, "U7", "100nF", 12, 75, "+12VP")
h.w((29, 75), (37, 75)), h.tag("VS_I", 33, 75), h.w((29, 77), (30, 77), (30, 80)), h.w((29, 78), (30, 78)), h.pw("GND", 30, 80), dec(h, "U7", "2.2uF", 37, 75, "VS_I")
conn2(h, "J7", "CURRENT", 20, 88, ["VS_I", "SIG_IA", "GND", "GND", "SIG_IB", None])
h.w((18, 87), (15, 87)), h.lab("VS_I", 15, 87, "left"), h.w((18, 88), (17, 88), (17, 84), (52, 84), (52, 82), (56, 82)), h.tag("SIG_IA", 34, 84)
h.w((18, 89), (17, 89), (17, 92)), h.pw("GND", 17, 92), h.w((23, 87), (26, 87)), h.pw("GND", 26, 87)
h.w((23, 88), (52, 88), (52, 92), (56, 92)), h.tag("SIG_IB", 34, 88)
for k, y in (("IA", 82), ("IB", 92)):
    h.c("47nF", 58, y, f"SIG_{k}"), h.r("100k", 64, y, f"SIG_{k}", "GND"), h.w((56, y), (76, y))
    h.r("10k", 76, y, f"SIG_{k}", f"S_{k}", True)
    h.w((79, y), (112, y)), h.c("100nF", 84, y, f"S_{k}"), h.clamp(93, y, f"S_{k}", "+5VB"), h.tp(f"S_{k}", 106, y), h.lab(f"S_{k}", 112, y)
h.block("Copies for the vehicle controller", 91, 8, 160, 66, "Taken at the connector through their own 10 k, given out through 1 k:", "whatever happens on that cable cannot move the BSPD thresholds.",
        group="copies")
OA = {"1": "BP1_O", "2": "BP1_O", "3": "BP1_I", "5": "BP2_I", "6": "BP2_O", "7": "BP2_O", "8": "+5VB", "4": "GND"}
for i, y in ((1, 18), (2, 34)):
    h.lab(f"SIG_P{i}", 100, y - 1, "left"), h.r("10k", 100, y - 1, f"SIG_P{i}", f"BP{i}_I", True), h.w((103, y - 1), (112, y - 1)), h.c("100nF", 106, y - 1, f"BP{i}_I")
    h.tag(f"BP{i}_I", 109, y - 1)
    h.part("Amplifier_Operational:MCP6002-xSN", "U", "MCP6002", 115, y, OA, SO8, ref="U8", unit=i, fields="above")
    h.w((118, y), (123, y)), h.w((120, y), (120, y + 4), (111, y + 4), (111, y + 1), (112, y + 1)), h.tag(f"BP{i}_O", 115, y + 4, 0, 1)
    h.r("1k", 123, y, f"BP{i}_O", f"BP{i}", True), h.w((126, y), (133, y)), h.c("10nF", 129, y, f"BP{i}"), h.lab(f"BP{i}", 133, y)
h.part("Amplifier_Operational:MCP6002-xSN", "U", "MCP6002", 104, 48, OA, SO8, ref="U8", unit=3, fields="right")
dec(h, "U8", "100nF", 114, 46.5, "+5VB")
h.pw("+5VB", 120, 48), h.w((120, 48), (123, 48)), h.r("1k", 123, 48, "+5VB", "BP_REF", True), h.w((126, 48), (133, 48)), h.c("10nF", 129, 48, "BP_REF"), h.lab("BP_REF", 133, 48)
conn1(h, "J11", "BRAKE COPY", 148, 28, ["BP1", "BP2", "BP_REF", "GND"], fields="above")

# ================================================================= 3 windows
h = Sheet(d, "windows.kicad_sch", "BSPD: open or shorted sensor wires")
h.block("Limits, all four from one string", 8, 8, 40, 70, group="windows")
ys = [14, 21, 28, 41, 48]
nets = ["+5VB", "W_IH", "W_PH", "W_PL", "W_IL", "GND"]
for i, v in enumerate(("1k", "1.5k", "45.3k", "1.5k", "1k")):
    h.r(v, 18, ys[i], nets[i], nets[i + 1])
    if i:
        h.w((18, ys[i - 1] + 3), (18, ys[i]))
for i, (n, t) in enumerate((("W_IH", "4.90 V"), ("W_PH", "4.75 V"), ("W_PL", "0.25 V"), ("W_IL", "0.10 V"))):
    y = (19, 26, 33, 46)[i]
    h.w((18, y), (31, y)), h.lab(n, 31, y), h.c("10nF", 26, y, n), h.note(t, 20, y - .5)
for i, (ref, p, c) in enumerate((("U12", "P1", "IA"), ("U13", "P2", "IB"))):
    x = 44 + 58 * i
    h.block(f"Pressure {i + 1} and current output {'1 (75 A)' if i == 0 else '2 (500 A)'}", x, 8, x + 55, 70, group=f"window_{'ab'[i]}")
    for j, (u, sig, lim, hi) in enumerate(((1, f"S_{p}", "W_PH", True), (2, f"S_{p}", "W_PL", False), (3, f"S_{c}", "W_IH", True), (4, f"S_{c}", "W_IL", False))):
        y = 16 + 10 * j
        cmp4(h, ref, u, x + 20, y, lim if hi else sig, sig if hi else lim, "RANGE_RAW")
        for n, yy in ((lim if hi else sig, y - 1), (sig if hi else lim, y + 1)):
            h.w((x + 13, yy), (x + 17, yy)), h.lab(n, x + 13, yy, "left")
        h.w((x + 23, y), (x + 30, y))
    h.w((x + 30, 16), (x + 30, 46)), h.w((x + 30, 16), (x + 34, 16)), h.lab("RANGE_RAW", x + 34, 16)
    cmp4_power(h, ref, x + 18, 60, "+5VB")
h.block("Filter 5 ms", 8, 74, 60, 92, group="range_filter")
h.lab("RANGE_RAW", 17, 82, "left"), h.w((17, 82), (24, 82)), h.r("10k", 21, 79, "+5VB", "RANGE_RAW")
h.r("1k", 24, 82, "RANGE_RAW", "RANGE_N", True), h.w((27, 82), (45, 82)), h.c("4.7uF", 34, 82, "RANGE_N"), h.tp("RANGE_N", 40, 82), h.lab("RANGE_N", 45, 82)


h.block("A sensor supply wire shorted to the 12 V (above about 7.6 V)", 64, 74, 158, 100, "The tracker outputs survive it, the sensor may not: its reading is worthless, so this counts as a fault.", group="range_filter")
for i, n in enumerate(("VS_P1", "VS_P2", "VS_I")):                    # 10 k each: a shorted supply must not lift the other two
    y = 80 + 5 * i
    h.lab(n, 74, y, "left"), h.part("Device:D_Zener", "D", "6.2V", 75.5, y, {"1": n, "2": f"OV{i + 1}"}, SOD123, fields="above"), h.w((77, y), (82, y)), h.tag(f"OV{i + 1}", 79, y)
    h.r("10k", 82, y, f"OV{i + 1}", "OV", True), h.w((85, y), (88, y))
h.w((88, 80), (88, 90)), h.w((88, 85), (98, 85)), h.tag("OV", 91, 85), h.r("10k", 95, 85, "OV", "GND"), h.r("4.7k", 98, 85, "OV", "OV_B", True), h.w((101, 85), (106, 85)), h.tag("OV_B", 103, 85)
h.part("Transistor_BJT:MMBT3904", "Q", "MMBT3904", 108, 85, {"1": "OV_B", "2": "GND", "3": "RANGE_RAW"}, SOT23, ref="Q10", fields="right")
h.w((109, 83), (109, 79), (114, 79)), h.lab("RANGE_RAW", 114, 79)


# ================================================================= 4, 5 BSPD channels
def channel(k, press, cur, ref, gate, top, mid, fb, first):
    s = Sheet(d, f"bspd_{k.lower()}.kicad_sch", f"BSPD channel {k}: braking and current")
    g = f"bspd_{k.lower()}"
    P, I, V, H, L, IN = f"S_{press}", f"S_{cur}", f"LIM_P_{k}", f"LIM_IH_{k}", f"LIM_IL_{k}", f"I{k}_N"
    s.block(f"Hard braking: pressure {press[1]} above 30 bar", 8, 8, 72, 34, group=g)
    s.r("37.4k 0.1%", 24, 18, "+5VB", V), s.w((24, 21), (24, 25)), s.r("10k 0.1%", 24, 25, V, "GND")
    s.w((24, 24), (43, 24)), s.tag(V, 32.5, 24), s.c("10nF", 30, 24, V)
    cmp4(s, ref, 1, 46, 23, V, P, "BRAKE_N", flip=True)
    s.w((40, 22), (43, 22)), s.lab(P, 40, 22, "left")
    s.r("1M", 36, 28, V, "BRAKE_N", True), s.w((34, 24), (34, 28), (36, 28)), s.w((39, 28), (52, 28), (52, 23)), s.w((49, 23), (62, 23)), s.lab("BRAKE_N", 62, 23)
    if first:
        s.r("10k", 55, 17, "+5VB", "BRAKE_N"), s.w((55, 20), (55, 23)), s.tp("BRAKE_N", 59, 23)
    s.block(f"Battery current above {'50' if k == 'A' else '47'} A, either direction (LEM output {'1, +-75 A' if k == 'A' else '2, +-500 A'})", 8, 36, 72, 66, group=g)
    s.r(top, 24, 42, "+5VB", H), s.w((24, 45), (24, 50)), s.r(mid, 24, 50, H, L), s.w((24, 53), (24, 58)), s.r(top, 24, 58, L, "GND")
    s.w((24, 47), (43, 47)), s.tag(H, 32.5, 47), s.c("10nF", 30, 47, H)
    s.w((24, 56), (43, 56)), s.tag(L, 32.5, 56), s.c("10nF", 30, 56, L)
    cmp4(s, ref, 2, 46, 46, H, I, IN, flip=True), s.w((40, 45), (43, 45)), s.lab(I, 40, 45, "left")
    cmp4(s, ref, 3, 46, 55, I, L, IN), s.w((40, 54), (43, 54)), s.lab(I, 40, 54, "left")
    s.r(fb, 37, 51, H, IN, True), s.w((34, 47), (34, 51), (37, 51)), s.w((40, 51), (55, 51))
    s.w((49, 46), (62, 46)), s.w((49, 55), (55, 55), (55, 46)), s.lab(IN, 62, 46)
    s.r("10k", 55, 40, "+5VB", IN), s.w((55, 43), (55, 46)), s.tp(IN, 59, 46)
    s.block("Both together: the capacitors fill, 0.43 s later the trip line goes low", 8, 68, 128, 100, group=g)
    D, T, X, TH, TR = f"DEMAND_{k}", f"TIMER_{k}", f"FAST_{k}", f"LIM_T_{k}", f"TRIP_{k}_N"
    s.part("74xx:74HC02", "U", "74HC02", 30, 84, {"2": "BRAKE_N", "3": IN, "1": D}, SO14, ref=gate, unit=1, fields="above")
    s.w((24, 83), (27, 83)), s.lab("BRAKE_N", 24, 83, "left"), s.w((24, 85), (27, 85)), s.lab(IN, 24, 85, "left")
    s.w((33, 84), (48, 84)), s.tag(D, 36, 84, 0, 1), s.r("1M 0.1%", 48, 84, D, T, True), s.w((51, 84), (95, 84)), s.tag(T, 88, 84)
    s.r("1k", 41, 77, D, X, True), s.w((40, 84), (40, 77), (41, 77))
    s.part("Diode:BAV99", "D", "BAV199", 49, 77, {"1": T, "3": X, "2": X}, SOT23, mirror="y", fields="above")
    s.w((44, 77), (46, 77)), s.w((45, 77), (45, 79), (49, 79)), s.w((52, 77), (54, 77), (54, 84)), s.tag(X, 47, 79, 0, 1)
    for x in (57, 64, 71, 78):
        s.c("100nF C0G", x, 84, T)
    s.tp(T, 84, 84)
    cmp4(s, ref, 4, 98, 85, TH, T, TR, flip=True)
    s.r("10k 0.1%", 87, 89, "+5VB", TH), s.r("19.6k 0.1%", 87, 93, TH, "GND"), s.w((87, 92), (87, 93)), s.w((87, 92), (94, 92), (94, 86), (95, 86)), s.tag(TH, 94, 89, 1, 0)
    s.w((101, 85), (114, 85)), s.r("22k", 105, 78, "+5VB", TR), s.w((105, 81), (105, 85)), s.tp(TR, 111, 85), s.lab(TR, 114, 85)
    s.block("Supplies, unused gates", 76, 8, 128, 66, group=g)
    cmp4_power(s, ref, 88, 18, "+5VB"), gate_power(s, "74xx:74HC02", gate, "74HC02", 5, 87, 34, "+5VB")
    for u, (a, b, c), y in ((2, ("5", "6", "4"), 45), (3, ("8", "9", "10"), 52), (4, ("11", "12", "13"), 59)):
        s.part("74xx:74HC02", "U", "74HC02", 104, y, {a: "GND", b: "GND", c: None}, SO14, ref=gate, unit=u, fields="right")


channel("A", "P1", "IA", "U14", "U16", "11.8k 0.1%", "26.7k 0.1%", "1M", True)
channel("B", "P2", "IB", "U15", "U17", "23.2k 0.1%", "3.57k 0.1%", "4.7M", False)

# ================================================================= 6 BSPD latch
h = Sheet(d, "bspd_latch.kicad_sch", "BSPD latches, one per channel")
h.block("A sensor fault or missing 5 V trips both channels", 8, 8, 76, 40, group="trip_or")
for i, (n, y) in enumerate((("RANGE_N", 18), ("POR_B_N", 31))):
    h.part("Diode:BAT54C", "D", "BAT54C", 34, y, {"1": "TRIP_A_N", "2": "TRIP_B_N", "3": n}, SOT23, fields="above")
    h.w((31, y), (26, y)), h.lab("TRIP_A_N", 26, y, "left"), h.w((37, y), (42, y)), h.lab("TRIP_B_N", 42, y)
    h.w((34, y + 2), (34, y + 4), (42, y + 4)), h.lab(n, 42, y + 4)
h.block("Reset button at the car", 80, 8, 128, 40, "Acts when the button is let go, so a stuck button or a wire", "shorted to 12 V never resets anything.", group="reset_b")
reset(h, 90, 20, "B")
for k, ref, x, q in (("A", "U18", 8, "1"), ("B", "U19", 70, "2")):
    h.block(f"Latch {k}", x, 44, x + 58, 84, "Q high = relay on. After power-up it stays low until the reset button." if k == "A" else "", group=f"latch_{k.lower()}")
    ff(h, ref, 1, x + 22, 58, ("+5VB", "RELEASE_B", "+5VB", f"TRIP_{k}_N", f"RUN_B{k}", None))
    h.w((x + 13, 58), (x + 19, 58)), h.lab("RELEASE_B", x + 13, 58, "left"), h.w((x + 22, 61), (x + 22, 63), (x + 13, 63)), h.lab(f"TRIP_{k}_N", x + 13, 63, "left"), dec(h, ref, "1nF", x + 17, 63, f"TRIP_{k}_N")
    h.w((x + 25, 57), (x + 34, 57)), h.tag(f"RUN_B{k}", x + 29, 57), h.r("1k", x + 34, 57, f"RUN_B{k}", f"GATE{q}", True), h.w((x + 37, 57), (x + 41, 57)), h.lab(f"GATE{q}", x + 41, 57)
    ff(h, ref, 2, x + 22, 72, ("GND", "GND", "+5VB", "+5VB", None, None))
    h.part("74xx:74HC74", "U", "74HC74", x + 42, 72, {"14": "+5VB", "7": "GND"}, SO14, ref=ref, unit=3, fields="right"), dec(h, ref, "100nF", x + 50, 70.5, "+5VB")


# ================================================================= 7, 8 IMD and BMS
def latch(k, name, ref, q1, q2, title):
    s = Sheet(d, f"{name.lower()}.kicad_sch", title)
    g = name.lower()
    rail, OK, S = f"+5V{k}", f"OK_{k}", f"S_{k}"
    s.block("Reset button at the car", 108, 8, 158, 36, "Acts when the button is let go.", group=g + "_reset")
    reset(s, 118, 18, k)
    s.block("Relay latch and fault memory", 8, 48, 158, 100, "Left: the relays need a healthy signal and the reset button; the fault opens them at once, the second relay even with the flip-flop stuck.",
            "Right: the fault memory drives the lamps until reset. It ignores the first 8 s after switching on.", group=g + "_latch")
    ff(s, ref, 1, 34, 68, (rail, f"RELEASE_{k}", rail, OK, f"RUN_{k}", None))
    s.w((25, 68), (31, 68)), s.lab(f"RELEASE_{k}", 25, 68, "left"), s.w((25, 74), (34, 74), (34, 71)), s.lab(OK, 18, 74, "left"), dec(s, ref, "1nF", 29, 74, OK)
    s.w((37, 67), (50, 67)), s.tag(f"RUN_{k}", 41, 67), s.r("1k", 50, 67, f"RUN_{k}", f"GATE{q1}", True), s.w((53, 67), (62, 67)), s.lab(f"GATE{q1}", 62, 67)
    s.w((46, 67), (46, 74), (50, 74)), s.r("10k", 50, 74, f"RUN_{k}", f"GATE{q2}", True), s.w((53, 74), (62, 74)), s.lab(f"GATE{q2}", 62, 74)
    s.part("fsae_s:BAT54", "D", "BAT54", 57, 77.5, {"3": OK, "1": f"GATE{q2}"}, SOT23, rot=90, fields="right"), s.w((57, 74), (57, 76)), s.w((57, 79), (57, 82), (62, 82)), s.lab(OK, 62, 82)
    s.part("fsae_s:BAT54", "D", "BAT54", 18, 78.5, {"3": f"POR_{k}_N", "1": OK}, SOT23, rot=90, fields="right"), s.w((18, 77), (18, 74), (25, 74)), s.lab(f"POR_{k}_N", 18, 80, "down")
    ff(s, ref, 2, 112, 68, ("GND", f"RELEASE_{k}", f"SET_{k}_N", f"POR_{k}_N", None, f"FLT_{k}_N"))
    s.w((103, 68), (109, 68)), s.lab(f"RELEASE_{k}", 103, 68, "left"), s.w((103, 74), (112, 74), (112, 71)), s.lab(f"POR_{k}_N", 103, 74, "left")
    s.w((115, 69), (122, 69)), s.lab(f"FLT_{k}_N", 122, 69), s.w((112, 65), (112, 60), (103, 60)), s.lab(f"SET_{k}_N", 103, 60, "left")
    s.r("10k", 90, 74, OK, f"SET_{k}_N"), s.lab(OK, 90, 74, "up"), s.lab(f"SET_{k}_N", 90, 77, "down")
    s.part("74xx:74HC74", "U", "74HC74", 138, 68, {"14": rail, "7": "GND"}, SO14, ref=ref, unit=3, fields="right"), dec(s, ref, "100nF", 146, 66.5, rail)
    return s


s = latch("M", "BMS", "U20", 5, 6, "BMS: supervised input, latch, fault memory")
s.block("Orion BMS 2, discharge enable: pulls to 0 V when healthy, through 2.2 k in the plug at the Orion", 8, 8, 104, 46, "Healthy 2.5 V. Open wire 5 V, shorted wire 0 V: both are faults.", group="bms_in")
s.lab("BMS_OK_IN", 20, 20, "left"), s.w((20, 20), (34, 20)), s.r("2.2k", 26, 14, "+5VM", "BMS_OK_IN"), s.w((26, 17), (26, 20)), s.c("10nF", 22, 20, "BMS_OK_IN")
s.r("10k", 34, 20, "BMS_OK_IN", "S_M", True), s.w((37, 20), (72, 20)), s.c("1uF", 40, 20, "S_M"), s.clamp(47, 20, "S_M", "+5VM"), s.tag("S_M", 53, 20)
s.r("10k", 57, 23, "+5VM", "WM_H"), s.w((57, 26), (57, 29)), s.r("13.3k", 57, 29, "WM_H", "WM_L"), s.w((57, 32), (57, 35)), s.r("10k", 57, 35, "WM_L", "GND")
D2 = {"8": "+5VM", "4": "GND", "3": "WM_H", "2": "S_M", "1": "OK_M", "5": "S_M", "6": "WM_L", "7": "OK_M"}
s.part("Comparator:LM393", "U", "TLV9022", 75, 21, D2, SO8, ref="U22", unit=1, mirror="x", fields="above")
s.part("Comparator:LM393", "U", "TLV9022", 75, 32, D2, SO8, ref="U22", unit=2, fields="above")
s.w((57, 28), (66, 28), (66, 22), (72, 22)), s.tag("WM_H", 60, 28), s.w((57, 33), (72, 33)), s.tag("WM_L", 60, 33, 0, 1), s.w((69, 20), (69, 31), (72, 31))
s.w((78, 21), (94, 21)), s.w((78, 32), (82, 32), (82, 21)), s.r("10k", 86, 15, "+5VM", "OK_M"), s.w((86, 18), (86, 21)), s.tp("OK_M", 90, 21), s.lab("OK_M", 94, 21)
s.part("Comparator:LM393", "U", "TLV9022", 91, 34, D2, SO8, ref="U22", unit=3, fields="right"), dec(s, "U22", "100nF", 98, 32.5, "+5VM")

s = latch("I", "IMD", "U21", 3, 4, "IMD: supervised input, latch, fault memory")
s.block("Bender IR155-3204 or iso175, OKHS: 12 V when healthy, through 1.0 k in the plug at the IMD", 8, 8, 104, 46, "Healthy about half of the 12 V. Open or shorted to 0 V reads 0 V, shorted to 12 V reads 12 V: all faults.",
        group="imd_in")
s.lab("IMD_OK_IN", 20, 20, "left"), s.w((20, 20), (32, 20)), s.c("10nF", 22, 20, "IMD_OK_IN"), s.r("1.2k 1206", 28, 20, "IMD_OK_IN", "GND")
s.r("47k", 32, 20, "IMD_OK_IN", "S_I", True), s.w((35, 20), (72, 20)), s.r("22k", 38, 20, "S_I", "GND"), s.c("1uF", 42, 20, "S_I"), s.clamp(48, 20, "S_I", "+5VI"), s.tag("S_I", 53, 20)
s.r("75k", 57, 23, "+12VP", "WI_H"), s.w((57, 26), (57, 29)), s.r("16.5k", 57, 29, "WI_H", "WI_L"), s.w((57, 32), (57, 35)), s.r("8.06k", 57, 35, "WI_L", "GND")
s.c("1uF", 62, 28, "WI_H"), s.c("1uF", 62, 35, "WI_L"), s.w((62, 33), (62, 35))
D2 = {"8": "+5VI", "4": "GND", "3": "WI_H", "2": "S_I", "1": "OK_I", "5": "S_I", "6": "WI_L", "7": "OK_I"}
s.part("Comparator:LM393", "U", "TLV9022", 75, 21, D2, SO8, ref="U23", unit=1, mirror="x", fields="above")
s.part("Comparator:LM393", "U", "TLV9022", 75, 32, D2, SO8, ref="U23", unit=2, fields="above")
s.w((57, 28), (66, 28), (66, 22), (72, 22)), s.tag("WI_H", 59, 28), s.w((57, 33), (72, 33)), s.tag("WI_L", 59, 33, 0, 1), s.w((69, 20), (69, 31), (72, 31))
s.w((78, 21), (94, 21)), s.w((78, 32), (82, 32), (82, 21)), s.r("10k", 86, 15, "+5VI", "OK_I"), s.w((86, 18), (86, 21)), s.tp("OK_I", 90, 21), s.lab("OK_I", 94, 21)
s.part("Comparator:LM393", "U", "TLV9022", 91, 34, D2, SO8, ref="U23", unit=3, fields="right"), dec(s, "U23", "100nF", 98, 32.5, "+5VI")
s.part("Diode:BAV99", "D", "BAV199", 48, 38, {"1": "GND", "2": "+5VI", "3": "WI_H"}, SOT23, mirror="x", fields="under"), s.w((48, 36), (48, 35)), s.lab("WI_H", 48, 35, "up")
s.block("Start-up blanking from the lamp clock", 108, 38, 158, 47, group="blanking")
s.part("Diode:BAT54A", "D", "BAT54A", 134, 42, {"1": "SET_M_N", "2": "SET_I_N", "3": "BLANK"}, SOT23, fields="above")
s.w((131, 42), (126, 42)), s.lab("SET_M_N", 126, 42, "left"), s.w((137, 42), (141, 42)), s.lab("SET_I_N", 141, 42), s.w((134, 44), (134, 45), (140, 45)), s.lab("BLANK", 140, 45)

# ================================================================= 9 lamp logic
h = Sheet(d, "lamp_logic.kicad_sch", "Lamp clock, check and logic")
h.block("Clock 55 to 63 Hz, flash = clock / 16", 8, 8, 78, 46, group="clock")
CNT = {"9": "OSC_C", "10": "OSC_R", "11": "OSC_S", "12": "CLEAR", "7": "FLASH", "13": "CNT256", "15": "CNT512", "16": "+5VL", "8": "GND"}
h.part("74xx:74HC4060", "U", "74HC4060", 50, 26, CNT | {n: None for n in ("1", "2", "3", "4", "5", "6", "14")}, SO16, ref="U24", fields="right")
h.w((45, 21), (32, 21), (32, 22)), h.tag("OSC_C", 34, 21), h.tag("OSC_R", 41, 22, 0, 1), h.c("100nF C0G", 32, 22, "OSC_C", "OSC_X"), h.w((32, 25), (32, 28))
h.w((45, 22), (40, 22)), h.r("73.2k", 37, 22, "OSC_X", "OSC_R", True), h.w((37, 22), (35, 22), (35, 26), (32, 26))
h.r("150k", 37, 28, "OSC_X", "OSC_S", True), h.w((32, 28), (37, 28)), h.tag("OSC_X", 33, 28, 0, 1), h.w((40, 28), (43, 28), (43, 23), (45, 23)), h.tag("OSC_S", 42, 28, 0, 1)
h.lab("CLEAR", 45, 25, "left")
h.w((55, 21), (60, 21)), h.lab("FLASH", 60, 21), h.w((55, 26), (60, 26)), h.lab("CNT256", 60, 26), h.w((55, 27), (60, 27)), h.lab("CNT512", 60, 27)
dec(h, "U24", "100nF", 68, 32, "+5VL")
h.block("Lamp check 4.3 s, blanking of the red light 8.4 s", 82, 8, 158, 46, group="lamp_timers")
ff(h, "U25", 1, 104, 22, ("+5VL", "CNT256", "+5VL", "POR_L_N", "CHECK_N", "CHECK"))
ff(h, "U25", 2, 104, 36, ("+5VL", "CNT512", "+5VL", "POR_L_N", None, "BLANK"))
for y, n in ((22, "CNT256"), (36, "CNT512")):
    h.w((96, y), (101, y)), h.lab(n, 96, y, "left")
h.w((107, 21), (112, 21)), h.lab("CHECK_N", 112, 21), h.w((107, 23), (112, 23)), h.lab("CHECK", 112, 23), h.w((107, 37), (112, 37)), h.lab("BLANK", 112, 37)
h.part("74xx:74HC74", "U", "74HC74", 134, 22, {"14": "+5VL", "7": "GND"}, SO14, ref="U25", unit=3, fields="right"), dec(h, "U25", "100nF", 142, 20.5, "+5VL")
N3 = lambda u, x, y, a, b, c, o: h.part("74xx:74LS10", "U", "74HC10", x, y, dict(zip({1: ("1", "2", "13", "12"), 2: ("3", "4", "5", "6"), 3: ("9", "10", "11", "8")}[u], (a, b, c, o))), SO14, ref="U26", unit=u, fields="above")  # noqa: E731
N2 = lambda u, x, y, a, b, o: h.part("74xx:74HC00", "U", "74HC00", x, y, dict(zip({1: ("1", "2", "3"), 2: ("4", "5", "6"), 3: ("9", "10", "8"), 4: ("12", "13", "11")}[u], (a, b, o))), SO14, ref="U27", unit=u, fields="above")  # noqa: E731
N3(3, 134, 37, "POR_L_N", "POR_L_N", "POR_L_N", "CLEAR")
for i in (-1, 0, 1):
    h.w((129, 37 + i), (131, 37 + i))
h.w((129, 36), (129, 38)), h.w((129, 37), (127, 37)), h.lab("POR_L_N", 127, 37, "left"), h.w((137, 37), (140, 37)), h.lab("CLEAR", 140, 37)
h.block("Cockpit lamps: on at a fault until reset, on while not healthy, on during the lamp check", 8, 49, 78, 78, "A dead BMS or IMD supply reads as a fault here.", group="lamp_gates")
for i, (k, o, u) in enumerate((("M", "L_BMS", 1), ("I", "L_IMD", 2))):
    y = 57 + 10 * i
    h.r("10k", 24, y, f"FLT_{k}_N", f"F{k}_N", True), h.lab(f"FLT_{k}_N", 24, y, "left"), h.r("47k", 24, y + 4, f"OK_{k}", f"G{k}", True), h.lab(f"OK_{k}", 24, y + 4, "left")
    N3(u, 50, y, "CHECK_N", f"F{k}_N", f"G{k}", o)
    h.w((44, y - 1), (47, y - 1)), h.lab("CHECK_N", 44, y - 1, "left"), h.w((27, y), (47, y)), h.tag(f"F{k}_N", 30, y), h.w((27, y + 4), (42, y + 4), (42, y + 1), (47, y + 1)), h.tag(f"G{k}", 30, y + 4)
    h.w((53, y), (58, y)), h.lab(o, 58, y)
h.block("Status light: green = no fault; red flashing = BMS or IMD fault", 82, 49, 158, 78, group="lamp_gates")
N2(1, 96, 57, "FM_N", "FI_N", "FAULT"), h.lab("FM_N", 93, 56, "left"), h.lab("FI_N", 93, 58, "left"), h.w((99, 57), (104, 57), (104, 58), (118, 58)), h.tag("FAULT", 101, 57)
N2(2, 121, 59, "FAULT", "CHECK_N", "L_GREEN"), h.w((113, 60), (118, 60)), h.lab("CHECK_N", 113, 60, "left"), h.w((124, 59), (128, 59)), h.lab("L_GREEN", 128, 59)
N2(3, 112, 69, "FAULT", "FLASH", "BLINK_N"), h.w((104, 58), (104, 68), (109, 68)), h.w((104, 70), (109, 70)), h.lab("FLASH", 104, 70, "left"), h.w((115, 69), (128, 69)), h.tag("BLINK_N", 120, 69)
N2(4, 131, 70, "BLINK_N", "CHECK_N", "L_RED"), h.lab("CHECK_N", 128, 71, "left"), h.w((134, 70), (138, 70)), h.lab("L_RED", 138, 70)
gate_power(h, "74xx:74LS10", "U26", "74HC10", 4, 20, 90, "+5VL"), gate_power(h, "74xx:74HC00", "U27", "74HC00", 5, 44, 90, "+5VL")

# ================================================================= 10 lamp outputs
h = Sheet(d, "lamp_outputs.kicad_sch", "Lamp outputs, car side connectors")
h.block("Protected high-side switches, 0.5 A each: a shorted lamp wire switches off that lamp only", 8, 8, 158, 52, group="lamp_drive")
LAMP = (("7", "L_GREEN", "LAMP_GREEN", "1"), ("6", "L_RED", "LAMP_RED", "2"), ("8", "L_BMS", "LAMP_BMS", "14"), ("9", "L_IMD", "LAMP_IMD", "13"))
h.part("fsae_s:BTS5200-4EKA", "U", "BTS5200-4EKA", 62, 26, {p: "D" + n[1:] for p, n, _, _ in LAMP} | {o: v for _, _, v, o in LAMP} |
       {"10": "DIAG_OFF", "5": "DIAG_OFF", "4": "DIAG_OFF", "15": "+12VP", "12": None, "11": "GND", "3": None}, "fsae_s:Infineon_PG-DSO-14-48-EP", ref="U28", fields="below")
for i, (p, n, v, o) in enumerate(LAMP):
    y, yy = 22 + i, 15 + 5 * i
    x = (47, 45, 43, 41)[i] if yy < y else (41, 43, 45, 47)[i]
    h.r("4.7k", 24, yy, n, "D" + n[1:], True), h.lab(n, 24, yy, "left")
    h.w((27, yy), (x, yy), (x, y), (56, y)) if yy != y else h.w((27, yy), (56, y))
    h.tag("D" + n[1:], 30, yy)
    x, yy = (74, 72, 72, 74)[i], (15, 21, 28, 35)[i]
    h.w((68, 24 + i), (x, 24 + i), (x, yy), (88, yy)), h.c("10nF", 80, yy, v), h.lab(v, 88, yy)
h.w((56, 27), (54, 27)), h.w((56, 28), (54, 28)), h.w((56, 29), (54, 29)), h.w((54, 27), (54, 34)), h.tag("DIAG_OFF", 54, 31, -1, 0), h.r("4.7k", 54, 34, "DIAG_OFF", "GND")
h.w((68, 22), (68, 17), (66, 17)), h.pw("+12VP", 66, 17), h.w((68, 30), (70, 30), (70, 40)), h.pw("GND", 70, 40)
dec(h, "U28", "10uF 50V", 32, 36, "+12VP"), dec(h, "U28", "100nF", 38, 36, "+12VP")
conn2(h, "J9", "LAMPS", 122, 26, ["LAMP_GREEN", "LAMP_RED", "LAMP_BMS", "LAMP_IMD", "GND", "GND", "GND", "CHECK_OUT"], fields="above")
h.w((125, 25), (128, 25)), h.w((125, 26), (128, 26)), h.w((125, 27), (128, 27)), h.w((128, 25), (128, 30)), h.pw("GND", 128, 30), h.w((125, 28), (133, 28)), h.lab("CHECK_OUT", 133, 28)
h.block("Lamp check signal to the tractive board: 12 V through 1 k during the check, else 0 V", 8, 56, 78, 88, group="check_out")
h.lab("CHECK", 18, 72, "left"), h.r("10k", 18, 72, "CHECK", "CK_B", True), h.w((21, 72), (28, 72)), h.tag("CK_B", 24, 72)
h.part("Transistor_BJT:MMBT3904", "Q", "MMBT3904", 30, 72, {"1": "CK_B", "2": "GND", "3": "CK_C"}, SOT23, ref="Q8", fields="right")
h.w((31, 70), (31, 66), (36, 66)), h.r("10k", 36, 66, "CK_C", "CK_P", True), h.tag("CK_C", 33, 66), h.w((39, 66), (46, 66)), h.tag("CK_P", 41, 66, 0, 1)
h.r("10k", 44, 63, "+12VP", "CK_P")
h.part("Transistor_BJT:MMBT3906", "Q", "MMBT3906", 48, 66, {"1": "CK_P", "2": "+12VP", "3": "CK_O"}, SOT23, ref="Q9", mirror="x", fields="right")
h.w((49, 68), (49, 74), (54, 74)), h.tag("CK_O", 51, 74), h.r("1k 1206", 54, 74, "CK_O", "CHECK_OUT", True), h.w((57, 74), (68, 74)), h.r("10k", 61, 74, "CHECK_OUT", "GND"), h.c("10nF", 65, 74, "CHECK_OUT"), h.lab("CHECK_OUT", 68, 74)
h.block("BMS, IMD, reset button, sense wires", 82, 56, 158, 88, "The 2.2 k (pin 1) and 1.0 k (pin 3) sit in the far plugs, not here.", group="inputs")
conn2(h, "J8", "BMS IMD RESET", 112, 70, ["BMS_OK_IN", "GND", "IMD_OK_IN", "GND", "RST_12V", "RST_IN", "SDC3_IN", "SDC4_IN", "SDC5_IN", "GND"], fields="above")
for i, n in enumerate(("BMS_OK_IN", None, "IMD_OK_IN", None, "RST_12V")):
    y = 68 + i
    h.w((110, y), (107, y))
    if n:
        h.lab(n, 107, y, "left")
for i, n in enumerate(("RST_IN", "SDC3_IN", "SDC4_IN", "SDC5_IN")):
    h.w((115, 68 + i), (118, 68 + i)), h.lab(n, 118, 68 + i)
h.w((115, 72), (116, 72), (116, 76)), h.pw("GND", 116, 76)
h.r("1k 1206", 134, 66, "+12VP", "RST_12V"), h.lab("RST_12V", 134, 69, "down"), h.c("100nF", 146, 66, "RST_IN")

# ================================================================= 11 shutdown circuit
h = Sheet(d, "shutdown_circuit.kicad_sch", "Shutdown circuit contacts")
for i, (name, ref, a, mid, b, what) in enumerate((("BSPD", "J2", "BSPD_1", "BSPD_MID", "BSPD_2", "channel A and channel B"), ("IMD", "J3", "IMD_1", "IMD_MID", "SDC1", "latch, and latch with direct cut-off"),
                                                   ("BMS", "J4", "SDC2", "BMS_MID", "BMS_2", "latch, and latch with direct cut-off"))):
    y = 8 + 27 * i
    h.block(f"{name}: {what}", 8, y, 158, y + 25, group=f"contacts_{name.lower()}")
    h.part("Connector_Generic:Conn_02x02_Odd_Even", "J", name, 20, y + 11, {"1": a, "3": a, "2": b, "4": b}, MF2.format(p=4, r=2), ref=ref, fields="above")
    h.w((18, y + 11), (17, y + 11)), h.w((18, y + 12), (17, y + 12)), h.w((17, y + 11), (17, y + 12)), h.lab(a, 17, y + 11, "left")
    h.w((23, y + 11), (24, y + 11)), h.w((23, y + 12), (24, y + 12)), h.w((24, y + 11), (24, y + 12)), h.lab(b, 24, y + 11)
    for j, (n, p, q, x) in enumerate(((2 * i + 1, mid, a, 66), (2 * i + 2, mid, b, 122))):
        relay(h, f"K{n}", x, y + 11, f"GATE{n}", p, q, f"GATE{n}")
        h.w((x + 2, y + 14), (x + 2, y + 17), (x + 8, y + 17)), h.lab(p, x + 8, y + 17)
        h.w((x + 3, y + 8), (x + 3, y + 5), (x + 10, y + 5)), h.lab(q, x + 10, y + 5)
    h.tp(mid, 86, y + 13)

# ================================================================= 12 status
h = Sheet(d, "status.kicad_sch", "Status to the vehicle controller")
h.block("Sense: looks through 47 k, cannot feed back", 8, 8, 62, 100, group="sense")
SENSE = (("SDC1", "SN1"), ("SDC2", "SN2"), ("SDC3_IN", "SN3"), ("SDC4_IN", "SN4"), ("SDC5_IN", "SN5"))
for i, (a, b) in enumerate(SENSE):
    y = 17 + 9 * i
    h.lab(a, 22, y, "left"), h.r("47k", 22, y, a, b, True), h.w((25, y), (42, y)), h.r("47k", 32, y, b, "GND"), h.c("100nF", 37, y, b), h.lab(b, 42, y)
for i, (a, b) in enumerate((("RUN_I", "SR_I"), ("RUN_M", "SR_M"))):
    y = 64 + 5 * i
    h.lab(a, 22, y, "left"), h.r("47k", 22, y, a, b, True), h.w((25, y), (42, y)), h.lab(b, 42, y)
h.part("Diode:BAT54A", "D", "BAT54A", 32, 80, {"1": "RUN_BA", "2": "RUN_BB", "3": "SR_B"}, SOT23, fields="above")
h.w((29, 80), (25, 80)), h.lab("RUN_BA", 25, 80, "left"), h.w((35, 80), (39, 80)), h.lab("RUN_BB", 39, 80), h.w((32, 82), (32, 85), (42, 85)), h.lab("SR_B", 42, 85), h.r("10k", 36, 88, "+5VL", "SR_B"), h.lab("SR_B", 36, 91, "down")
h.note("BSPD is ok only with both channels set", 18, 97)
h.block("Schmitt buffers", 66, 8, 158, 62, group="status")
BUF = (("2", "SR_B", "18", "ST_BSPD", "BSPD_OK"), ("4", "SR_I", "16", "ST_IMD", "IMD_OK"), ("6", "SR_M", "14", "ST_BMS", "BMS_OK"), ("8", "SN1", "12", "ST_1", "SDC1_OUT"),
       ("17", "SN2", "3", "ST_2", "SDC2_OUT"), ("15", "SN3", "5", "ST_3", "SDC3_OUT"), ("13", "SN4", "7", "ST_4", "SDC4_OUT"), ("11", "SN5", "9", "ST_5", "SDC5_OUT"))
h.part("74xx:74HC244", "U", "74HCS244", 86, 34, {a: n for a, n, _, _, _ in BUF} | {o: s_ for _, _, o, s_, _ in BUF} | {"1": "GND", "19": "GND", "20": "+5VL", "10": "GND"},
       "Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm", ref="U29", fields="right")
for i, (a, n, o, st, out) in enumerate(BUF):
    y = 29 + i
    h.w((78, y), (81, y)), h.lab(n, 78, y, "left")
    h.w((91, y), (94, y)), h.lab(st, 94, y)
    yy = 14 + 5.5 * i
    h.lab(st, 118, yy, "left"), h.r("1k", 118, yy, st, out, True), h.lab(out, 121, yy)
h.w((81, 38), (80, 38), (80, 42)), h.w((81, 39), (80, 39)), h.pw("GND", 80, 42), dec(h, "U29", "100nF", 74, 48, "+5VL")
h.block("To the vehicle controller", 66, 66, 112, 100, "High = ok. Unplugged = not ok.", group="to_vcu")
conn2(h, "J10", "TO VCU", 88, 80, [q[4] for q in BUF] + ["RST_SENSE", "GND", "GND", None], fields="above")
for i in range(6):
    h.w((86, 78 + i), (83, 78 + i)), h.lab(BUF[i][4], 83, 78 + i, "left")
for i, n in enumerate((BUF[6][4], BUF[7][4], "RST_SENSE")):
    h.w((91, 78 + i), (94, 78 + i)), h.lab(n, 94, 78 + i)
h.w((91, 81), (92, 81), (92, 86)), h.w((91, 82), (92, 82)), h.pw("GND", 92, 86)
h.lab("RST_IN", 84, 93, "left"), h.r("10k", 84, 93, "RST_IN", "RST_SENSE", True), h.lab("RST_SENSE", 87, 93)
h.block("Board lights", 116, 66, 158, 86, group="leds")
for i, (n, t) in enumerate((("ST_BSPD", "BSPD"), ("ST_IMD", "IMD"), ("ST_BMS", "BMS"), ("+5VL", "5 V"))):
    x = 122 + 9 * i
    h.r("1k", x, 72, n, f"LED_{i + 1}"), h.w((x, 75), (x, 76)), h.part("Device:LED", "D", "green", x, 77.5, {"2": f"LED_{i + 1}", "1": "GND"}, "LED_SMD:LED_0603_1608Metric", rot=90, ref=f"D{101 + i}")
    h.note(t, x - 1, 83), h.tag(f"LED_{i + 1}", x, 75.5, 1, 0)
h.block("Holes for M4, not connected", 116, 89, 158, 100, group="mech")
for i in range(4):
    h.part("Mechanical:MountingHole", "H", "M4", 122 + 9 * i, 95, {}, "MountingHole:MountingHole_4.3mm_M4", ref=f"H{i + 1}")

d.write()
json.dump(NEAR, open(os.path.join(OUT, "near.json"), "w"), indent=1)
single = {n: c for n, c in d.nets().items() if len([x for x in c if not x[0].startswith("#")]) < 2}
if single:
    raise SystemExit(f"nets with a single connection: {single}")
print(f"{OUT}: {len(d.nets())} nets, {len(d.hints)} parts")
