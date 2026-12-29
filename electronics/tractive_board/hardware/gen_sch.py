"""Schematic of the tractive board: precharge, discharge, voltage indicator, Ready to Move light, isolated CAN, key and throttle.

    python3 -m npi.sch.check hardware/gen_sch.py

Net names carry the domain, hardware/spacing.py measures between them:
  P_...  pack side, before the isolation relays        V_...  vehicle side, after them (V_SGND, the Sevcon's B-, belongs to it)
  X_MID  the link between the two poles of the precharge relay        everything else: 12 V side, chassis ground
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_lib  # noqa: E402

gen_lib.main()
import parts  # noqa: E402
from draw import SHEETS, Sheet  # noqa: E402
from parts import (C1206, FUSE, G2RG, G2RL, HOLE, HTSSOP, JP_CUT, JP_OPEN, LED0603, LED0805, NANO2, SMA, SMC, SOD123, SOIC14, SOIC16, SOIC16W, SOIC8W, SOT23, micro, mini)  # noqa: E402,F401
from sch_lib import Design  # noqa: E402

NAME = "tractive_board"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
d = Design(OUT, "FSAE EV: tractive board")
d.mpn, d.lcsc = dict(parts.MPN), dict(parts.LCSC)
CON = "Connector_Generic:Conn_01x"

# ================================================================== 1 supplies
h = Sheet(d, "supply.kicad_sch", "12 V side: shutdown circuit, supplies, signals")
h.group("sdc")
h.frame(6, 6, 100, 36, "Shutdown circuit in (J1). It feeds every relay coil and the 5 V of the precharge logic; without it nothing here can close a relay")
h.part(CON + "04", "J1", "SHUTDOWN", 12, 16, {"1": "SDC_IN", "2": "SDC_IN", "3": "GND", "4": "GND"}, micro(4), mirror="y", fields="above")
h.w((14, 15), (20, 15)); h.w((14, 16), (16, 16), (16, 15)); h.tag("SDC_IN", 18, 15)
h.w((14, 17), (16, 17), (16, 19)); h.w((14, 18), (16, 18)); h.pw("GND", 16, 19)
h.part("Device:Fuse", "F5", "5A slow", 21.5, 15, {"1": "SDC_IN", "2": "SDC_F"}, NANO2, rot=90)
h.w((23, 15), (28, 15)); h.tag("SDC_F", 25, 15)
h.part("Transistor_FET:Q_PMOS_GDS", "Q1", "SQD50P06-15L", 30, 16, {"D": "SDC_F", "S": "VSDC", "G": "SDC_G"}, "Package_TO_SOT_SMD:TO-252-2", rot=90, fields="left")
h.d2("D2", "BZT52C12", 34, 16.5, "VSDC", "SDC_G", sym="Device:D_Zener", rot=270); h.w((30, 18), (34, 18)); h.tag("SDC_G", 32, 18, 0, 1)
h.r("R1", "10k", 30, 19.5, "SDC_G", "GND"); h.pw("GND", 30, 21)
h.w((32, 15), (65.5, 15))
h.d2("D1", "SMCJ24A", 42, 16.5, "VSDC", "GND", SMC, "Device:D_Zener", rot=270); h.pw("GND", 42, 18)
h.c("C1", "10uF 50V", 48, 16.5, "VSDC", "GND"); h.c("C2", "100nF", 54, 16.5, "VSDC", "GND"); h.pw("GND", 48, 18); h.pw("GND", 54, 18)
h.w((58, 15), (58, 13)); h.pw("VSDC", 58, 13); h.tp("TP1", "VSDC", 61, 15); h.fl("VSDC", 63, 15); h.fl("GND", 16, 18, 270)
h.part("tract:TPS7B6950", "U1", "TPS7B6950", 70, 15, {"1": "VSDC", "2": "GND", "3": "+5VS"}, "Package_TO_SOT_SMD:SOT-223-3_TabPin2", fields="above")
h.w((65.5, 16), (64.5, 16), (64.5, 18)); h.pw("GND", 64.5, 18)
h.w((74.5, 15), (94, 15))
h.c("C3", "10uF", 78, 16.5, "+5VS", "GND"); h.c("C4", "100nF", 83, 16.5, "+5VS", "GND"); h.r("R2", "4.7k", 88, 16.5, "+5VS", "GND")
for x in (78, 83, 88):
    h.pw("GND", x, 18)
h.w((91, 15), (91, 13)); h.pw("+5VS", 91, 13); h.tp("TP2", "+5VS", 94, 15)
h.note("Q1: a reversed supply does not get past it. No series diode, so the coils see the full voltage: GV200MA needs 8.5 V to pull in.\n"
       "D1 clamps at 39 V; everything behind it stands 40 V or more. C1 keeps the coils up for less than 1 ms.\n"
       "The feed is 20 A fused at the battery; F5 protects the copper of this board and opens in the safe direction.", 8, 26)

h.group("glv")
h.frame(6, 40, 120, 78, "12 V of the car (behind the master switch) and the signals to the other boards (J3)")
SIG = ["GLV_IN", "GND", "CANH", "CANL", "KEY_EN", "THR_IN", "LAMP_CHK", "VEH_OUT", "PACK_OUT", "ST_RUN", "ST_PLUS", "GND"]
h.part(CON + "12", "J3", "SIGNALS", 12, 56, {str(i + 1): n for i, n in enumerate(SIG)}, micro(12), mirror="y", fields="above")
h.names(SIG, 14, 51, 1)
h.w((28, 46), (31, 46)); h.lab("GLV_IN", 28, 46, "left")
h.part("Device:Fuse", "F6", "3A", 32.5, 46, {"1": "GLV_IN", "2": "GLV_F"}, NANO2, rot=90)
h.w((34, 46), (38, 46)); h.tag("GLV_F", 36, 46)
h.part("Transistor_FET:Q_PMOS_GDS", "Q2", "SQD50P06-15L", 40, 47, {"D": "GLV_F", "S": "+12V", "G": "GLV_G"}, "Package_TO_SOT_SMD:TO-252-2", rot=90, fields="left")
h.d2("D3", "BZT52C12", 44, 47.5, "+12V", "GLV_G", sym="Device:D_Zener", rot=270); h.w((40, 49), (44, 49)); h.tag("GLV_G", 42, 49, 0, 1)
h.r("R3", "10k", 40, 50.5, "GLV_G", "GND"); h.pw("GND", 40, 52)
h.w((42, 46), (67, 46))
h.d2("D4", "SMCJ24A", 50, 47.5, "+12V", "GND", SMC, "Device:D_Zener", rot=270); h.pw("GND", 50, 49)
h.c("C5", "10uF 50V", 56, 47.5, "+12V", "GND"); h.pw("GND", 56, 49)
h.w((60, 46), (60, 44)); h.pw("+12V", 60, 44); h.tp("TP3", "+12V", 62, 46); h.fl("+12V", 53, 46)
h.part("Regulator_Switching:LMR16006YQ", "U2", "LMR16006X", 72, 48, {"5": "+12V", "4": "BUCK_EN", "1": "BUCK_CB", "6": "BUCK_SW", "3": "BUCK_FB", "2": "GND"}, "Package_TO_SOT_SMD:TSOT-23-6", fields="above")
h.r("R4", "100k", 64, 47.5, "+12V", "BUCK_EN"); h.w((67, 48), (66, 48), (66, 49), (64, 49)); h.tag("BUCK_EN", 64, 49, 0, 1)
h.pw("GND", 72, 52)
h.w((77, 46), (81, 46)); h.c("C6", "100nF", 81, 47.5, "BUCK_CB", "BUCK_SW"); h.w((81, 49), (79, 49), (79, 48)); h.tag("BUCK_CB", 79, 46)
h.w((77, 48), (86, 48)); h.w((86, 48), (88, 48))
h.d2("D5", "SS36", 86, 49.5, "BUCK_SW", "GND", SMA, rot=270); h.pw("GND", 86, 51); h.tag("BUCK_SW", 84, 48)
h.part("Device:L", "L1", "22uH", 89.5, 48, {"1": "BUCK_SW", "2": "+5V"}, "Inductor_SMD:L_Sunlord_SWPA5040S", rot=90)
h.w((91, 48), (118, 48))
h.r("R5", "54.9k", 95, 49.5, "+5V", "BUCK_FB"); h.w((95, 51), (95, 54)); h.r("R6", "10k", 95, 55.5, "BUCK_FB", "GND"); h.pw("GND", 95, 57)
h.w((77, 50), (78, 50), (78, 54), (95, 54)); h.tag("BUCK_FB", 88, 54)
h.c("C7", "22uF", 100, 49.5, "+5V", "GND"); h.c("C8", "22uF", 105, 49.5, "+5V", "GND"); h.pw("GND", 100, 51); h.pw("GND", 105, 51)
h.r("R7", "2.2k", 111, 49.5, "+5V", "LED_5V"); h.w((111, 51), (111, 53)); h.tag("LED_5V", 111, 52, 1, 0); h.d2("D6", "green", 111, 54.5, "GND", "LED_5V", LED0603, "Device:LED", rot=90); h.pw("GND", 111, 56)
h.w((115, 48), (115, 46)); h.pw("+5V", 115, 46); h.tp("TP4", "+5V", 118, 48); h.fl("+5V", 108, 48); h.tp("TP5", "GND", 62, 60); h.w((62, 60), (62, 62)); h.pw("GND", 62, 62)
h.group("holes")
h.frame(6, 82, 120, 98, "Four M4 screws to the metal box (chassis ground side). No copper within 5 mm of a 9 mm washer on the high voltage side")
for i in range(4):
    h.part("Mechanical:MountingHole", f"H{i + 1}", "M4", 14 + 14 * i, 90, {}, HOLE)

# ================================================================== 2 measuring


def diffamp(h, x, y, unit, u, r1, r2, rg, rf, cg, cf, inp, inn, mid, out, gnd, vrf, w_in=True, sym="Amplifier_Operational:TLV9064", val="TLV9064", fp=SOIC14, pins=None):
    """Out = (inp - inn) * Rf / R1. x, y: left end of the upper input resistor's wire."""
    p, m = f"{mid}P", f"{mid}N"
    h.r(r1, "10k 0.1%" if "0.1" in vrf else "10k", x + 1.5, y, inp, p, rot=90)
    h.r(r2, "10k 0.1%" if "0.1" in vrf else "10k", x + 1.5, y + 3, inn, m, rot=90)
    h.w((x + 3, y), (x + 15, y)); h.w((x + 3, y + 3), (x + 12, y + 3), (x + 12, y + 2), (x + 15, y + 2))
    h.tag(p, x + 4, y)
    h.r(rg, vrf, x + 9, y - 1.5, gnd, p, fields="left"); h.c(cg, "1nF C0G", x + 12, y - 1.5, gnd, p); h.w((x + 9, y - 3), (x + 12, y - 3)); h.pw(gnd, x + 12, y - 3, rot=180)
    h.part(sym, u, val, x + 18, y + 1, pins(p, m, out), fp, unit=unit, fields="above")
    h.w((x + 9, y + 3), (x + 9, y + 9), (x + 16.5, y + 9)); h.w((x + 9, y + 6), (x + 16.5, y + 6)); h.tag(m, x + 9, y + 7, -1, 0)
    h.r(rf, vrf, x + 18, y + 6, m, out, rot=90); h.c(cf, "1nF C0G", x + 18, y + 9, m, out, rot=90)
    h.w((x + 19.5, y + 6), (x + 23, y + 6)); h.w((x + 19.5, y + 9), (x + 23, y + 9), (x + 23, y + 1)); h.w((x + 21, y + 1), (x + 26, y + 1)); h.lab(out, x + 26, y + 1)


def channel(h, y, k, u, n, hv, gnd, lv, out, unit, tl):
    """Divider, isolated amplifier with its own isolated supply, difference amplifier. n: first number of its R and C."""
    y -= 15
    for i in range(4):
        h.r(f"R{n + i}", "332k 0.1% 0805", 34, y + 16.5 + 3 * i, hv if i == 0 else f"{k}_D{i}", f"{k}_D{i + 1}" if i < 3 else f"{k}_SNS", fields="left")
    for i in range(1, 4):
        h.tag(f"{k}_D{i}", 34, y + 15 + 3 * i, 1, 0)
    h.r(f"R{n + 4}", "10k 0.1%", 34, y + 28.5, f"{k}_SNS", gnd, fields="left")
    h.w((34, y + 27), (40, y + 27)); h.w((34, y + 30), (42, y + 30)); h.c(f"C{n}", "10nF C0G", 38, y + 28.5, f"{k}_SNS", gnd); h.tag(f"{k}_SNS", 38, y + 27)
    h.part("Device:FerriteBead", f"FB{u[1:]}1", "1.8k bead", 41.5, y + 27, {"1": f"{k}_SNS", "2": f"{k}_INP"}, "Inductor_SMD:L_0402_1005Metric", rot=90)
    h.part("Device:FerriteBead", f"FB{u[1:]}2", "1.8k bead", 43.5, y + 30, {"1": gnd, "2": f"{k}_AGND"}, "Inductor_SMD:L_0402_1005Metric", rot=90, fields="under")
    h.part("Isolator_Analog:AMC3330", u, "AMC3330", 62, y + 25, {"1": f"{k}_DCO", "2": f"{k}_AGND", "3": f"{k}_DCO", "5": f"{k}_HLDO", "6": f"{k}_INP", "7": f"{k}_AGND", "8": f"{k}_AGND", "9": "GND", "10": f"{lv}_ON",
           "11": f"{lv}_OP", "12": "+5V", "13": f"{lv}_LDO", "14": None, "15": "GND", "16": f"{lv}_LDO"}, SOIC16W, fields="above")
    h.w((43, y + 27), (55, y + 27)); h.tag(f"{k}_INP", 48, y + 27)
    h.w((45, y + 30), (55, y + 30)); h.w((54, y + 30), (54, y + 33), (60, y + 33), (60, y + 32)); h.tag(f"{k}_AGND", 48, y + 30, 0, 1)
    h.w((55, y + 20), (39, y + 20)); h.w((53, y + 20), (53, y + 24), (55, y + 24)); h.tag(f"{k}_DCO", 53, y + 20)
    h.w((55, y + 22), (51, y + 22), (51, y + 30)); h.w((39, y + 23), (51, y + 23))
    h.c(f"C{n + 1}", "1uF", 39, y + 21.5, f"{k}_DCO", f"{k}_AGND"); h.c(f"C{n + 2}", "100nF", 43, y + 21.5, f"{k}_DCO", f"{k}_AGND"); h.c(f"C{n + 3}", "1nF C0G", 47, y + 21.5, f"{k}_DCO", f"{k}_AGND")
    h.w((55, y + 25), (54, y + 25)); h.lab(f"{k}_HLDO", 54, y + 25, "left")
    h.c(f"C{n + 4}", "100nF", 42, y + 37.5, f"{k}_HLDO", f"{k}_AGND"); h.c(f"C{n + 5}", "1nF C0G", 46, y + 37.5, f"{k}_HLDO", f"{k}_AGND")
    h.w((40, y + 36), (46, y + 36)); h.lab(f"{k}_HLDO", 40, y + 36, "left"); h.w((40, y + 39), (46, y + 39)); h.lab(f"{k}_AGND", 40, y + 39, "left")
    h.w((64, y + 18), (64, y + 16), (74, y + 16)); h.w((67, y + 16), (67, y + 15)); h.pw("+5V", 67, y + 15)
    h.c(f"C{n + 6}", "1nF C0G", 69, y + 17.5, "+5V", "GND"); h.c(f"C{n + 7}", "1uF", 74, y + 17.5, "+5V", "GND"); h.w((69, y + 19), (74, y + 19)); h.pw("GND", 74, y + 19)
    h.w((69, y + 20), (71, y + 20), (71, y + 21)); h.w((69, y + 21), (81, y + 21)); h.c(f"C{n + 8}", "100nF", 81, y + 22.5, f"{lv}_LDO", "GND")
    h.w((69, y + 23), (74, y + 23), (74, y + 24), (81, y + 24)); h.pw("GND", 81, y + 24); h.tag(f"{lv}_LDO", 79, y + 21)
    h.w((64, y + 32), (64, y + 34)); h.pw("GND", 64, y + 34)
    h.w((69, y + 27), (88, y + 27)); h.w((69, y + 30), (88, y + 30)); h.tag(f"{lv}_OP", 85, y + 27); h.tag(f"{lv}_ON", 85, y + 30, 0, 1)
    a = {1: lambda p, m, o: {"3": p, "2": m, "1": o}, 2: lambda p, m, o: {"5": p, "6": m, "7": o}}[unit]
    diffamp(h, 88, y + 27, unit, "U7", *tl, f"{lv}_OP", f"{lv}_ON", f"{lv}_A", out, "GND", "22.1k 0.1%", pins=a)


h = Sheet(d, "measure.kicad_sch", "Isolated measurement of both voltages")
h.group("pack")
h.frame(6, 6, 118, 50, "PACK SIDE: before the isolation relays. 1 V at the amplifier's input = 133.8 V")
h.part(CON + "04", "J5", "PACK", 12, 16, {"1": "P_BATP", "2": None, "3": None, "4": "P_BATN"}, mini(4), mirror="y", fields="above")
h.w((14, 15), (20, 15)); h.tag("P_BATP", 17, 15)
h.part("Device:Fuse", "F1", "PV 4A 1000V DC", 21.5, 15, {"1": "P_BATP", "2": "P_HV"}, FUSE, rot=90)
h.w((23, 15), (34, 15)); h.tag("P_HV", 29, 15); h.tp("TP6", "P_HV", 26, 15)
h.w((14, 18), (17, 18), (17, 30), (20, 30)); h.tag("P_BATN", 17, 24, 1, 0)
h.part("Device:Fuse", "F2", "PV 1A 1000V DC", 21.5, 30, {"1": "P_BATN", "2": "P_M"}, FUSE, rot=90)
h.w((23, 30), (34, 30)); h.w((28, 30), (28, 32)); h.pw("P_M", 28, 32); h.tp("TP7", "P_M", 26, 30); h.fl("P_M", 24, 30, 180)
channel(h, 15, "P", "U5", 10, "P_HV", "P_M", "PK", "PACK_V", 1, ("R20", "R21", "R22", "R23", "C20", "C21"))
h.group("veh")
h.frame(6, 53, 118, 98, "VEHICLE SIDE: after the isolation relays, up to 120 V from the turning motor. Same scale")
VEH = ["V_BUSP", "V_BUSN", "V_DISR", "V_DISN", "V_LEDP", "V_LEDN"]
h.part(CON + "06", "J6", "VEHICLE", 12, 64, {str(i + 1): n for i, n in enumerate(VEH)}, mini(6), mirror="y", fields="above")
h.w((14, 62), (20, 62)); h.tag("V_BUSP", 17, 62)
h.part("Device:Fuse", "F3", "PV 6A 1000V DC", 21.5, 62, {"1": "V_BUSP", "2": "V_HV"}, FUSE, rot=90)
h.w((23, 62), (34, 62)); h.tag("V_HV", 29, 62); h.tp("TP8", "V_HV", 26, 62)
h.w((14, 63), (18, 63), (18, 77), (20, 77)); h.tag("V_BUSN", 18, 74, 1, 0)
h.part("Device:Fuse", "F4", "PV 1A 1000V DC", 21.5, 77, {"1": "V_BUSN", "2": "V_M"}, FUSE, rot=90)
h.w((23, 77), (34, 77)); h.w((28, 77), (28, 79)); h.pw("V_M", 28, 79); h.tp("TP9", "V_M", 26, 77); h.fl("V_M", 24, 77, 180)
for i in range(2, 6):
    h.w((14, 62 + i), (16, 62 + i)); h.lab(VEH[i], 16, 62 + i)
channel(h, 62, "V", "U6", 30, "V_HV", "V_M", "VH", "VEH_V", 2, ("R40", "R41", "R42", "R43", "C40", "C41"))
h.group("tele")
h.frame(121, 6, 160, 98, "To the vehicle controller: 0-4.5 V = 0-136 V")
for y, u, a, o, r, c, dd, pins in ((18, 3, "PACK_V", "PACK_OUT", "R24", "C22", "D7", ("10", "9", "8")), (40, 4, "VEH_V", "VEH_OUT", "R44", "C42", "D8", ("12", "13", "14"))):
    b = a[:-2] + "_B"
    h.part("Amplifier_Operational:TLV9064", "U7", "TLV9064", 134, y, {pins[0]: a, pins[1]: b, pins[2]: b}, SOIC14, unit=u, fields="above")
    h.w((129, y - 1), (131, y - 1)); h.lab(a, 129, y - 1, "left")
    h.w((131, y + 1), (130, y + 1), (130, y + 4), (138, y + 4), (138, y)); h.w((137, y), (140, y)); h.tag(b, 138, y + 3, 1, 0)
    h.r(r, "1k", 141.5, y, b, o, rot=90); h.w((143, y), (152, y)); h.lab(o, 152, y); h.c(c, "10nF C0G", 146, y + 1.5, o, "GND"); h.pw("GND", 146, y + 3)
    h.part("tract:BAV99", dd, "BAV99", 144, y + 9, {"3": o, "2": "+5V", "1": "GND"}, SOT23, fields="above")
    h.w((140.5, y + 9), (138, y + 9)); h.lab(o, 138, y + 9, "left")
    h.w((147.5, y + 9), (150, y + 9), (150, y + 8)); h.pw("+5V", 150, y + 8); h.w((147.5, y + 10), (150, y + 10), (150, y + 11)); h.pw("GND", 150, y + 11)
h.part("Amplifier_Operational:TLV9064", "U7", "TLV9064", 134, 70, {"4": "+5V", "11": "GND"}, SOIC14, unit=5)
h.w((133, 67), (133, 65), (140, 65)); h.pw("+5V", 133, 65); h.w((133, 73), (133, 75)); h.pw("GND", 133, 75); h.c("C23", "100nF", 140, 66.5, "+5V", "GND"); h.pw("GND", 140, 68)
h.tp("TP10", "PACK_V", 128, 82); h.tp("TP11", "VEH_V", 140, 82)

# ================================================================== 3 logic
h = Sheet(d, "logic.kicad_sch", "Precharge logic, no programmable part")
LM, HC14, HC00, HC74 = ("Comparator:LM2901", "74xx:74HC14", "74xx:74HC00", "74xx:74HC74")


def cmp_(ref, unit, x, y, plus, minus, out):
    p = {1: ("5", "4", "2"), 2: ("7", "6", "1"), 3: ("11", "10", "13"), 4: ("9", "8", "14")}[unit]
    h.part(LM, ref, "LM2901B", x, y, {p[0]: plus, p[1]: minus, p[2]: out}, "Package_SO:TSSOP-14_4.4x5mm_P0.65mm", unit=unit, fields="above")


def inv(ref, unit, x, y, a, b):
    p = {1: ("1", "2"), 2: ("3", "4"), 3: ("5", "6"), 4: ("9", "8"), 5: ("11", "10"), 6: ("13", "12")}[unit]
    h.part(HC14, ref, "74HC14", x, y, {p[0]: a, p[1]: b}, SOIC14, unit=unit, fields="above")


def gate(lib, ref, val, unit, x, y, a, b, o):
    p = {1: ("1", "2", "3"), 2: ("4", "5", "6"), 3: ("9", "10", "8"), 4: ("12", "13", "11")}[unit]
    h.part(lib, ref, val, x, y, {p[0]: a, p[1]: b, p[2]: o}, SOIC14, unit=unit, fields="above")


def rc4060(ref, x, y, vdd, k, rst, out, rt, ct, r_rt, r_r2, c_ct):
    """The counter with its RC oscillator (74HC4060 sheet, figure 10: 9 = CTC, 10 = RTC, 11 = RS)."""
    q = {p: None for p in ("1", "2", "4", "5", "6", "7", "13", "14", "15")}
    h.part("74xx:74HC4060", ref, "74HC4060", x, y, q | {"9": f"{k}_CTC", "10": f"{k}_RTC", "11": f"{k}_RS", "12": rst, "3": out, "16": vdd, "8": "GND"}, SOIC16)
    h.w((x - 5, y - 5), (x - 6, y - 5), (x - 6, y - 13), (x - 11, y - 13)); h.c(c_ct, ct, x - 12.5, y - 13, f"{k}_X", f"{k}_CTC", rot=90); h.tag(f"{k}_CTC", x - 8, y - 13)
    h.w((x - 5, y - 4), (x - 7, y - 4), (x - 7, y - 8), (x - 11, y - 8)); h.r(r_rt, rt, x - 12.5, y - 8, f"{k}_X", f"{k}_RTC", rot=90); h.tag(f"{k}_RTC", x - 9, y - 8)
    h.w((x - 5, y - 3), (x - 11, y - 3)); h.r(r_r2, "49.9k", x - 12.5, y - 3, f"{k}_X", f"{k}_RS", rot=90); h.tag(f"{k}_RS", x - 9, y - 3)
    h.w((x - 14, y - 13), (x - 16, y - 13), (x - 16, y - 3), (x - 14, y - 3)); h.w((x - 16, y - 8), (x - 14, y - 8)); h.tag(f"{k}_X", x - 16, y - 10, -1, 0)
    h.pw("GND", x, y + 8); h.pw(vdd, x, y - 8)


h.group("compare")
h.frame(6, 6, 158, 52, "Is the vehicle side charged? Closes at 94 % (90 to 98 % with every tolerance), lets go at 92 %; not if it reads over 115 % (a broken divider) or if the pack reads under 57 V (a blown sense fuse)")
h.w((14, 12), (14, 11)); h.lab("PACK_V", 14, 11, "up")
h.r("R50", "4.02k 0.1%", 14, 13.5, "PACK_V", "PK_HIGH"); h.r("R51", "8.66k 0.1%", 14, 16.5, "PK_HIGH", "PK_LOW"); h.r("R52", "37.4k 0.1%", 14, 19.5, "PK_LOW", "GND"); h.pw("GND", 14, 21)
h.w((14, 15), (22, 15)); h.lab("PK_HIGH", 22, 15); h.w((14, 18), (28, 18), (28, 21), (47, 21)); h.tag("PK_LOW", 34, 21, 0, 1)
h.w((14, 29), (14, 28)); h.lab("VEH_V", 14, 28, "up")
h.r("R53", "10k 0.1%", 14, 30.5, "VEH_V", "VH_CMP"); h.r("R54", "40.2k 0.1%", 14, 33.5, "VH_CMP", "GND"); h.pw("GND", 14, 35); h.w((14, 32), (22, 32)); h.lab("VH_CMP", 22, 32)
h.pw("+5VS", 14, 42); h.r("R55", "2.2k", 14, 43.5, "+5VS", "VREF"); h.w((14, 45), (22, 45)); h.tag("VREF", 18, 45)
h.part("Reference_Voltage:LM4040DBZ-2.5", "U8", "LM4040-2.5", 14, 46.5, {"1": "VREF", "2": "GND", "3": None}, SOT23, rot=90, fields="right"); h.pw("GND", 14, 48)
h.r("R56", "10k", 23.5, 45, "VREF", "VMIN", rot=90); h.w((25, 45), (32, 45)); h.lab("VMIN", 32, 45); h.r("R57", "22.6k", 28, 46.5, "VMIN", "GND"); h.pw("GND", 28, 48)
cmp_("U9", 1, 50, 20, "VH_HYS", "PK_LOW", "OK_RAW")
h.w((33, 19), (35, 19)); h.lab("VH_CMP", 33, 19, "left"); h.r("R58", "10k", 36.5, 19, "VH_CMP", "VH_HYS", rot=90); h.w((38, 19), (47, 19)); h.tag("VH_HYS", 44, 19)
h.w((41, 19), (41, 14), (48.5, 14)); h.r("R59", "2.2M", 50, 14, "VH_HYS", "OK_RAW", rot=90); h.w((51.5, 14), (56, 14), (56, 20)); h.w((53, 20), (68, 20))
cmp_("U9", 2, 50, 30, "PK_HIGH", "VH_CMP", "OK_RAW"); cmp_("U9", 3, 50, 39, "PK_HIGH", "VMIN", "OK_RAW"); cmp_("U9", 4, 50, 48, "GND", "VMIN", None)
for y, a, b in ((30, "PK_HIGH", "VH_CMP"), (39, "PK_HIGH", "VMIN"), (48, "GND", "VMIN")):
    h.w((45, y - 1), (47, y - 1)); h.lab(a, 45, y - 1, "left"); h.w((45, y + 1), (47, y + 1)); h.lab(b, 45, y + 1, "left")
h.w((53, 30), (58, 30)); h.w((53, 39), (58, 39), (58, 20)); h.note("spare", 55, 48)
h.r("R60", "10k", 63, 18.5, "+5VS", "OK_RAW"); h.pw("+5VS", 63, 17); h.tag("OK_RAW", 60, 20)
h.r("R61", "100k", 69.5, 20, "OK_RAW", "OK_F", rot=90); h.w((71, 20), (82, 20)); h.c("C50", "1uF", 75, 21.5, "OK_F", "GND"); h.pw("GND", 75, 23); h.tag("OK_F", 78, 20)
inv("U10", 1, 85, 20, "OK_F", "nOKF"); h.w((88, 20), (96, 20)); h.tag("nOKF", 92, 20); inv("U10", 2, 99, 20, "nOKF", "OKF"); h.w((102, 20), (106, 20)); h.lab("OKF", 106, 20)
h.part(LM, "U9", "LM2901B", 124, 22, {"3": "+5VS", "12": "GND"}, "Package_SO:TSSOP-14_4.4x5mm_P0.65mm", unit=5)
h.w((123, 19), (123, 17), (130, 17)); h.pw("+5VS", 123, 17); h.w((123, 25), (123, 27)); h.pw("GND", 123, 27); h.c("C51", "100nF", 130, 18.5, "+5VS", "GND"); h.pw("GND", 130, 20)
h.note("PACK_V and VEH_V come from the 5 V of the car, the comparators run on the 5 V of the shutdown circuit.\n"
       "The LM2901B takes inputs above its own supply, so nothing feeds back while the shutdown circuit is open.\n"
       "R61 C50: a dip shorter than about 60 ms is ignored, a longer one opens the relays.", 66, 36)

h.group("sequence")
h.frame(6, 55, 158, 100, "Sequence: RUN (minus relay on, precharge relay on, discharge relay open) 0.3 s after the shutdown circuit; PLUS when charged (precharge relay off); any fault clears RUN, and only a new cycle of the shutdown circuit sets it")
h.pw("VSDC", 14, 60); h.r("R62", "100k", 14, 61.5, "VSDC", "SDC_S"); h.r("R63", "6.2k", 14, 64.5, "SDC_S", "GND"); h.pw("GND", 14, 66)
h.w((14, 63), (24, 63), (24, 64), (26, 64)); h.c("C52", "1nF C0G", 19, 64.5, "SDC_S", "GND"); h.pw("GND", 19, 66); h.tag("SDC_S", 22, 63)
h.part("Power_Supervisor:TPS3808DBV", "U11", "TPS3808G01", 30, 65, {"5": "SDC_S", "3": None, "4": "POR_CT", "6": "+5VS", "2": "GND", "1": "POR"}, "Package_TO_SOT_SMD:SOT-23-6", fields="below")
h.pw("+5VS", 30, 62); h.pw("GND", 30, 68)
h.w((26, 66), (25, 66), (25, 71)); h.r("R64", "100k", 25, 72.5, "POR_CT", "+5VS"); h.pw("+5VS", 25, 74, rot=180); h.tag("POR_CT", 25, 69, -1, 0)
h.w((34, 65), (46, 65)); h.r("R65", "10k", 38, 63.5, "+5VS", "POR"); h.pw("+5VS", 38, 62); h.tag("POR", 42, 65)
h.r("R66", "100k", 47.5, 65, "POR", "POR_D", rot=90); h.w((49, 65), (56, 65)); h.c("C53", "100nF", 52, 66.5, "POR_D", "GND"); h.pw("GND", 52, 68); h.tag("POR_D", 53, 65)
inv("U10", 5, 59, 65, "POR_D", "nCLK"); h.w((62, 65), (65, 65)); inv("U10", 6, 68, 65, "nCLK", "CLK"); h.w((71, 65), (74, 65), (74, 66), (79, 66)); h.tag("nCLK", 63, 65, 0, 1); h.tag("CLK", 74, 66, 0, 1)
h.part(HC74, "U12", "74HC74", 82, 66, {"1": "nCLR", "2": "AUX_OK", "3": "CLK", "4": "+5VS", "5": "RUN", "6": "nRUN"}, SOIC14, unit=1)
h.w((79, 65), (77, 65), (77, 62)); h.lab("AUX_OK", 77, 62, "up"); h.pw("+5VS", 82, 63); h.w((82, 69), (82, 71), (80, 71)); h.lab("nCLR", 80, 71, "left")
h.w((85, 65), (90, 65)); h.lab("RUN", 90, 65); h.w((85, 67), (90, 67)); h.lab("nRUN", 90, 67)
gate(HC00, "U13", "74HC00", 1, 106, 62, "RUN", "OKF", "nSET"); h.w((101, 61), (103, 61)); h.lab("RUN", 101, 61, "left"); h.w((101, 63), (103, 63)); h.lab("OKF", 101, 63, "left")
h.part(HC74, "U12", "74HC74", 118, 67, {"13": "RUN", "12": "GND", "11": "GND", "10": "nSET", "9": "PLUS", "8": "nPLUS"}, SOIC14, unit=2)
h.w((109, 62), (118, 62), (118, 64)); h.tag("nSET", 113, 62); h.w((115, 66), (113, 66), (113, 69)); h.w((115, 67), (113, 67)); h.pw("GND", 113, 69)
h.w((118, 70), (118, 72), (116, 72)); h.lab("RUN", 116, 72, "left"); h.w((121, 66), (126, 66)); h.lab("PLUS", 126, 66); h.w((121, 68), (126, 68)); h.lab("nPLUS", 126, 68)
gate(HC00, "U13", "74HC00", 2, 20, 81, "PLUS", "nOKF", "nTRIP"); gate(HC00, "U13", "74HC00", 3, 20, 90, "RUN", "nPLUS", "TMR_MR")
for y, a, b in ((81, "PLUS", "nOKF"), (90, "RUN", "nPLUS")):
    h.w((15, y - 1), (17, y - 1)); h.lab(a, 15, y - 1, "left"); h.w((15, y + 1), (17, y + 1)); h.lab(b, 15, y + 1, "left")
h.w((23, 81), (26, 81)); h.lab("nTRIP", 26, 81)
rc4060("U14", 50, 88, "+5VS", "TM", "TMR_MR", "TOUT", "26.7k", "10nF C0G", "R67", "R68", "C54")
h.w((23, 90), (34, 90), (34, 87), (45, 87)); h.tag("TMR_MR", 28, 90)
h.w((55, 93), (60, 93)); h.tag("TOUT", 58, 93); inv("U10", 3, 63, 93, "TOUT", "nTOUT"); h.w((66, 93), (72, 93), (72, 90), (75, 90)); h.tag("nTOUT", 70, 93, 0, 1)
gate(HC00, "U13", "74HC00", 4, 78, 89, "nTRIP", "nTOUT", "STOP"); h.w((73, 88), (75, 88)); h.lab("nTRIP", 73, 88, "left")
h.w((81, 89), (85, 89)); h.tag("STOP", 83, 89); inv("U10", 4, 88, 89, "STOP", "nSTOP"); h.w((91, 89), (95, 89)); h.tag("nSTOP", 93, 89); h.r("R69", "10k", 96.5, 89, "nSTOP", "nCLR", rot=90); h.w((98, 89), (106, 89)); h.lab("nCLR", 106, 89)
h.part("Diode:BAT54W", "D9", "BAT54", 102, 87.5, {"1": "nCLR", "2": None, "3": "POR"}, SOT23, rot=270, fields="right"); h.w((102, 86), (102, 85)); h.lab("POR", 102, 85, "up")
for x, n, r, dd, col, net in ((134, "RUN", "R70", "D10", "green", "LED_RUN"), (142, "PLUS", "R71", "D11", "green", "LED_PLUS"), (150, "nRUN", "R72", "D12", "red 0603", "LED_STOP")):
    h.w((x, 62), (x, 61)); h.lab(n, x, 61, "up"); h.r(r, "2.2k", x, 63.5, n, net); h.w((x, 65), (x, 67)); h.tag(net, x, 66, 1, 0); h.d2(dd, col, x, 68.5, "GND", net, LED0603, "Device:LED", rot=90); h.pw("GND", x, 70)
for x, ref, lib, val, u, c in ((118, "U10", HC14, "74HC14", 7, "C55"), (130, "U12", HC74, "74HC74", 3, "C56"), (142, "U13", HC00, "74HC00", 5, "C57")):
    k = 4 if u == 3 else 5
    h.part(lib, ref, val, x, 86, {"14": "+5VS", "7": "GND"}, SOIC14, unit=u)
    h.w((x, 86 - k), (x, 80), (x + 6, 80)); h.pw("+5VS", x, 80); h.w((x, 86 + k), (x, 92)); h.pw("GND", x, 92); h.c(c, "100nF", x + 6, 81.5, "+5VS", "GND"); h.pw("GND", x + 6, 83)
h.c("C58", "100nF", 154, 81.5, "+5VS", "GND"); h.w((154, 80), (148, 80)); h.pw("GND", 154, 83)

# ================================================================== 4 relays
h = Sheet(d, "relays.kicad_sch", "Relay coils and the three relays of this board")


def switch(ref, x, y, vs, vin, inn, out, rin, rcl, cl, clv, cvs, lim):
    h.part("tract:TPS1H100A", ref, "TPS1H100A", x, y, {"8": vs, "9": vs, "10": vs, "3": inn, "12": "GND", "5": out, "6": out, "7": out, "13": lim, "2": "GND", "15": "GND"}, HTSSOP, fields="above")
    h.w((x - 5.5, y - 2), (x - 12, y - 2)); h.w((x - 5.5, y - 1), (x - 7, y - 1), (x - 7, y - 2)); h.w((x - 5.5, y), (x - 7, y), (x - 7, y - 1)); h.w((x - 9, y - 2), (x - 9, y - 3)); h.pw(vs, x - 9, y - 3)
    h.c(cvs, "100nF", x - 12, y - 0.5, vs, "GND"); h.pw("GND", x - 12, y + 1)
    h.w((x - 5.5, y + 1), (x - 8, y + 1), (x - 8, y + 7), (x - 12, y + 7)); h.r(rin, "1k", x - 13.5, y + 7, vin, inn, rot=90); h.w((x - 17, y + 7), (x - 15, y + 7)); h.lab(vin, x - 17, y + 7, "left"); h.tag(inn, x - 10, y + 7)
    h.w((x - 5.5, y + 2), (x - 6.5, y + 2), (x - 6.5, y + 4)); h.pw("GND", x - 6.5, y + 4)
    h.w((x + 5.5, y - 2), (x + 13, y - 2)); h.w((x + 5.5, y - 1), (x + 7, y - 1), (x + 7, y - 2)); h.w((x + 5.5, y), (x + 7, y), (x + 7, y - 1)); h.lab(out, x + 13, y - 2)
    h.w((x + 5.5, y + 1), (x + 11, y + 1)); h.tag(lim, x + 9, y + 1); h.r(rcl, clv, x + 11, y + 2.5, lim, "GND"); h.pw("GND", x + 11, y + 4)
    h.w((x + 5.5, y + 2), (x + 7, y + 2), (x + 7, y + 4)); h.w((x + 5.5, y + 3), (x + 7, y + 3)); h.pw("GND", x + 7, y + 4)


h.group("coils")
h.frame(6, 6, 158, 52, "Coils of the two isolation relays (GV200MA: 3.6 A for 75 ms, then 0.13 A). Limited to 5 A. No diode across them: the maker forbids it, the coil has its own suppression")
switch("U15", 32, 20, "VSDC", "RUN", "IN_MINUS", "COIL_M", "R80", "R81", None, "499", "C60", "LIM_M")
switch("U16", 32, 40, "VSDC", "PLUS", "IN_PLUS", "COIL_P", "R82", "R83", None, "499", "C61", "LIM_P")
REL = ["COIL_M", "GND", "COIL_P", "GND", "AUX_A", "AUX_B"]
h.part(CON + "06", "J2", "RELAYS", 70, 30, {str(i + 1): n for i, n in enumerate(REL)}, micro(6), fields="above"); h.names(REL, 68, 28, -1)
h.pw("VSDC", 90, 16); h.r("R84", "4.7k", 90, 17.5, "VSDC", "AUX_A"); h.w((90, 19), (94, 19)); h.w((86, 19), (90, 19)); h.lab("AUX_A", 86, 19, "left")
h.part("Jumper:SolderJumper_2_Open", "JP1", "NO AUX", 96, 19, {"1": "AUX_A", "2": "AUX_B"}, JP_OPEN, fields="above")
h.w((98, 19), (114, 19)); h.tag("AUX_B", 101, 19); h.r("R85", "4.7k", 104, 20.5, "AUX_B", "GND"); h.pw("GND", 104, 22); h.d2("D13", "BZT52C5V1", 109, 20.5, "AUX_B", "GND", sym="Device:D_Zener", rot=270); h.pw("GND", 109, 22)
h.r("R86", "10k", 115.5, 19, "AUX_B", "AUX_OK", rot=90); h.w((117, 19), (126, 19)); h.c("C62", "100nF", 121, 20.5, "AUX_OK", "GND"); h.pw("GND", 121, 22); h.lab("AUX_OK", 126, 19)
h.note("Weld check: the normally closed auxiliary contacts of both isolation relays in series between AUX_A and AUX_B.\n"
       "They must be closed (both relays open) 0.3 s after the shutdown circuit arrives, otherwise nothing starts.\n"
       "Relays without auxiliary contacts (GV200MA-1): close JP1. A welded plus relay is then NOT found.\n"
       "1.3 mA at 12 V through the contacts (GV200: at least 1 mA, 5 V).", 84, 30)


def coil(x, y, a2, g, q, dz, dd, rg, mid, ref):
    """Coil between VSDC and the transistor, with diode + 24 V zener so that the relay lets go fast; x, y = relay symbol."""
    h.w((x - 9, y - 3), (x - 4, y - 3)); h.w((x - 4, y - 3), (x - 4, y - 5)); h.pw("VSDC", x - 4, y - 5)
    h.d2(dz, "BZT52C24", x - 9, y - 1.5, mid, "VSDC", sym="Device:D_Zener", rot=90, fields="left"); h.d2(dd, "1N4148W", x - 9, y + 1.5, mid, a2, rot=270, fields="left"); h.w((x - 9, y + 3), (x - 4, y + 3)); h.tag(mid, x - 9, y, 1, 0)
    h.w((x - 4, y + 3), (x - 4, y + 5)); h.tag(a2, x - 4, y + 4, 1, 0)


h.group("k1")
h.frame(6, 55, 158, 100, "Precharge K1, discharge K2 (normally closed, no fuse), Sevcon key K3. Two poles in series each: DC breaking proven, 5 A at 110 V (G2RG)")
h.part("Relay:G2RL-2A", "K1", "G2RG-2A4 DC12", 32, 68, {"A1": "VSDC", "A2": "K1_A2", "24": "P_HV", "13": "X_MID", "23": "X_MID", "14": "V_PRE"}, G2RG)
coil(32, 68, "K1_A2", None, None, "D14", "D15", None, "K1_Z", "K1")
h.w((33, 65), (33, 63)); h.lab("V_PRE", 33, 63, "up"); h.w((37, 65), (37, 63)); h.lab("P_HV", 37, 63, "up"); h.w((32, 71), (32, 73), (36, 73), (36, 71)); h.tag("X_MID", 34, 73, 0, 1)
h.part("Transistor_FET:BSS123", "Q3", "BSS123", 27, 75, {"G": "RUN", "S": "K1_S", "D": "K1_A2"}, SOT23); h.w((25, 75), (14, 75)); h.lab("RUN", 14, 75, "left"); h.r("R87", "100k", 19, 76.5, "RUN", "GND"); h.pw("GND", 19, 78)
h.w((28, 77), (28, 81)); h.tag("K1_S", 28, 79, 1, 0); h.part("Transistor_FET:BSS123", "Q7", "BSS123", 27, 83, {"G": "nPLUS", "S": "GND", "D": "K1_S"}, SOT23); h.pw("GND", 28, 85); h.w((25, 83), (14, 83)); h.lab("nPLUS", 14, 83, "left")
h.group("k2")
h.part("Relay:G2RL-2", "K2", "G2RL-2 DC12", 76, 68, {"A1": "VSDC", "A2": "K2_A2", "12": "V_DISR", "11": "V_DISM", "21": "V_DISM", "22": "V_DISN", "14": None, "24": None}, G2RL)
coil(76, 68, "K2_A2", None, None, "D16", "D17", None, "K2_Z", "K2")
h.w((75, 65), (75, 63)); h.lab("V_DISR", 75, 63, "up"); h.w((79, 65), (79, 63)); h.lab("V_DISN", 79, 63, "up"); h.w((76, 71), (76, 73), (80, 73), (80, 71)); h.tag("V_DISM", 78, 73, 0, 1)
h.part("Transistor_FET:BSS123", "Q4", "BSS123", 71, 75, {"G": "RUN", "S": "GND", "D": "K2_A2"}, SOT23); h.pw("GND", 72, 77); h.w((69, 75), (58, 75)); h.lab("RUN", 58, 75, "left"); h.r("R88", "100k", 63, 76.5, "RUN", "GND"); h.pw("GND", 63, 78)
h.group("k3")
h.part("Relay:G2RL-2A", "K3", "G2RG-2A4 DC12", 120, 68, {"A1": "VSDC", "A2": "K3_A2", "14": "V_HV", "13": "V_KEYM", "23": "V_KEYM", "24": "V_KEY"}, G2RG)
coil(120, 68, "K3_A2", None, None, "D18", "D19", None, "K3_Z", "K3")
h.w((121, 65), (121, 63)); h.lab("V_HV", 121, 63, "up"); h.w((125, 65), (125, 63)); h.lab("V_KEY", 125, 63, "up"); h.w((120, 71), (120, 73), (124, 73), (124, 71)); h.tag("V_KEYM", 122, 73, 0, 1)
h.part("Transistor_FET:BSS123", "Q5", "BSS123", 115, 75, {"G": "PLUS", "S": "K3_S", "D": "K3_A2"}, SOT23); h.w((113, 75), (104, 75)); h.lab("PLUS", 104, 75, "left"); h.r("R89", "100k", 108, 76.5, "PLUS", "GND"); h.pw("GND", 108, 78)
h.w((116, 77), (116, 81)); h.tag("K3_S", 116, 79, 1, 0)
h.part("Transistor_FET:BSS123", "Q6", "BSS123", 115, 83, {"G": "KEY_G", "S": "GND", "D": "K3_S"}, SOT23); h.pw("GND", 116, 85)
h.w((86, 90), (88, 90)); h.lab("KEY_EN", 86, 90, "left"); h.r("R90", "10k", 89.5, 90, "KEY_EN", "KEY_G", rot=90); h.w((91, 90), (110, 90), (110, 83), (113, 83)); h.r("R91", "100k", 95, 91.5, "KEY_G", "GND"); h.pw("GND", 95, 93); h.tag("KEY_G", 106, 90)
h.part("Jumper:SolderJumper_2_Open", "JP2", "KEY ALWAYS", 101, 88, {"1": "KEY_G", "2": "+5VS"}, JP_OPEN, rot=90, fields="right"); h.pw("+5VS", 101, 86)
h.group("k1")
h.part(CON + "02", "J7", "PRECHARGE R", 46, 86, {"1": "V_PRE", "2": "V_HV"}, mini(2), fields="above"); h.names(["V_PRE", "V_HV"], 44, 86, -1)
h.note("J7: precharge resistor outside the board, 47 ohm 100 W for 20 mF, 100 ohm for 5 mF.\nDischarge resistor: from the vehicle plus stud to J6 pin 3, 330 ohm 100 W for 20 mF, 470 ohm for 5 mF.\nK1 opens as soon as the plus relay is ordered: it is cold while driving, and a plus relay that does not follow shows at once.", 10, 94)

# ================================================================== 5 lights
h = Sheet(d, "lights.kicad_sch", "Voltage indicator, Ready to Move light")


def detector(y, k, n):
    """On at 57.3 V (55.7 to 58.8), off at 52.8 V (50.9 to 54.7); lives on the voltage it watches."""
    z, vr, dv, o = f"V_Z{k}", f"V_REF{k}", f"V_DIV{k}", f"V_ON{k}"
    h.w((10, y), (40, y)); h.lab("V_HV", 10, y, "left")
    h.r(f"R{n}", "47k 1206", 16, y + 1.5, "V_HV", f"V_ZF{k}"); h.r(f"R{n + 1}", "47k 1206", 16, y + 4.5, f"V_ZF{k}", z); h.tag(f"V_ZF{k}", 16, y + 3, 1, 0)
    h.w((16, y + 6), (32, y + 6)); h.tag(z, 27, y + 6); h.fl(z, 29, y + 6)
    h.d2(f"D{n}", "BZT52C12", 20, y + 7.5, z, "V_M", sym="Device:D_Zener", rot=270); h.c(f"C{n}", "100nF", 25, y + 7.5, z, "V_M"); h.pw("V_M", 20, y + 9); h.pw("V_M", 25, y + 9)
    h.r(f"R{n + 2}", "75k", 32, y + 7.5, z, vr); h.part("Reference_Voltage:LM4040DBZ-2.5", f"U{n}", "LM4040-2.5", 32, y + 10.5, {"1": vr, "2": "V_M", "3": None}, SOT23, rot=90, fields="right"); h.pw("V_M", 32, y + 12); h.tag(vr, 32, y + 9, 1, 0)
    h.r(f"R{n + 3}", "100k 0.1% 1206", 40, y + 1.5, "V_HV", f"V_DH{k}"); h.r(f"R{n + 4}", "100k 0.1% 1206", 40, y + 4.5, f"V_DH{k}", dv); h.tag(f"V_DH{k}", 40, y + 3, 1, 0)
    h.w((40, y + 6), (40, y + 9)); h.r(f"R{n + 5}", "9.31k", 40, y + 10.5, dv, "V_M"); h.pw("V_M", 40, y + 12); h.w((40, y + 7), (53, y + 7)); h.tag(dv, 46, y + 7, 0, 1)
    h.part("Comparator:LMV331", f"U{n + 1}", "TLV1701", 56, y + 8, {"1": dv, "3": vr, "4": o, "5": z, "2": "V_M"}, "Package_TO_SOT_SMD:SOT-23-5", fields="below")
    h.w((51, y + 9), (53, y + 9)); h.lab(vr, 51, y + 9, "left"); h.pw("V_M", 55, y + 11); h.w((55, y + 5), (55, y + 4)); h.lab(z, 55, y + 4, "up")
    h.w((49, y + 7), (49, y - 1), (54.5, y - 1)); h.r(f"R{n + 6}", "470k", 56, y - 1, dv, o, rot=90); h.w((57.5, y - 1), (62, y - 1), (62, y + 8))
    h.w((59, y + 8), (70, y + 8)); h.r(f"R{n + 7}", "100k", 66, y + 6.5, z, o); h.w((66, y + 5), (66, y + 4)); h.lab(z, 66, y + 4, "up"); h.tag(o, 69, y + 8)
    h.c(f"C{n + 1}", "100nF", 65, y + 12.5, z, "V_M"); h.w((65, y + 11), (67, y + 11)); h.lab(z, 67, y + 11); h.pw("V_M", 65, y + 14)


h.group("ind")
h.frame(6, 6, 158, 34, "HIGH VOLTAGE PRESENT: powered and switched by the vehicle side alone, nothing else needs to be connected. 6 mA constant from 55 to 135 V")
detector(14, 1, 100)
h.r("R108", "1M", 71.5, 22, "V_ON1", "V_GI", rot=90); h.w((73, 22), (83, 22)); h.tag("V_GI", 76, 22)
h.part("Transistor_FET:BSP89", "Q100", "BSP89", 85, 22, {"G": "V_GI", "D": "V_LEDN", "S": "V_SI"}, "Package_TO_SOT_SMD:SOT-223-3_TabPin2", fields="right")
h.part("Transistor_BJT:MMBT3904", "Q101", "MMBT3904", 81, 26, {"B": "V_SI", "C": "V_GI", "E": "V_M"}, SOT23, mirror="y", fields="below"); h.w((80, 24), (80, 22)); h.w((86, 24), (86, 26), (83, 26)); h.tag("V_SI", 86, 25, 1, 0)
h.r("R109", "100", 86, 27.5, "V_SI", "V_M"); h.w((80, 28), (80, 29), (86, 29)); h.pw("V_M", 83, 29)
h.w((86, 20), (86, 17), (92, 17)); h.tag("V_LEDN", 89, 17); h.d2("D101", "SMAJ24A", 93.5, 17, "V_LEDP", "V_LEDN", SMA, "Device:D_Zener", rot=180); h.w((95, 17), (100, 17)); h.tag("V_LEDP", 97, 17)
for i, (a, b) in enumerate((("V_LEDP", "V_L1"), ("V_L1", "V_L2"), ("V_L2", "V_L3"))):
    h.d2(f"D{102 + i}", "red", 101.5 + 5 * i, 17, a, b, LED0805, "Device:LED")
    h.w((103 + 5 * i, 17), (105 + 5 * i, 17)); h.tag(b, 104 + 5 * i, 17, 0, 1)
h.r("R110", "1.6k 1206", 116.5, 17, "V_L3", "V_L4", rot=90); h.w((118, 17), (121, 17)); h.tag("V_L4", 119, 17, 0, 1); h.r("R111", "1.6k 1206", 122.5, 17, "V_L4", "V_HV", rot=90); h.w((124, 17), (128, 17)); h.lab("V_HV", 128, 17); h.w((115, 17), (115, 17))
h.note("Lamp on the outside of the container at J6 pins 5 and 6:\nup to eight bright red 5 mm LEDs in series.\nD101 carries the current if the lamp is not connected,\nso the three LEDs on the board still light.", 100, 23)
h.group("rtm_hv")
h.frame(6, 37, 158, 66, "READY TO MOVE, high voltage half: its own detector, its own parts; it does no other job")
detector(46, 2, 120)
h.w((70, 54), (83, 54)); h.part("Transistor_FET:BSS123", "Q120", "BSS131", 85, 54, {"G": "V_ON2", "S": "V_M", "D": "V_OK2"}, SOT23); h.pw("V_M", 86, 56)
h.w((86, 52), (86, 49), (101, 49)); h.tag("V_OK2", 90, 49, 0, 1)
h.part("Isolator:LTV-817S", "U122", "LTV-817S-C", 104, 48, {"1": "V_OA2", "2": "V_OK2", "3": "GND", "4": "nHV60"}, "Package_DIP:SMDIP-4_W9.53mm_Clearance8mm", fields="below")
h.w((101, 47), (99, 47), (99, 43), (96, 43)); h.tag("V_OA2", 99, 45, 1, 0)
h.r("R130", "33k 1206", 88.5, 43, "V_HV", "V_O1", rot=90); h.r("R131", "33k 1206", 94.5, 43, "V_O1", "V_OA2", rot=90)
h.w((90, 43), (93, 43)); h.tag("V_O1", 91.5, 43, 0, 1); h.w((84, 43), (87, 43)); h.lab("V_HV", 84, 43, "left")
h.w((107, 49), (110, 49)); h.pw("GND", 110, 49); h.w((107, 47), (124, 47)); h.r("R133", "47k", 113, 45.5, "+5V", "nHV60"); h.pw("+5V", 113, 44); h.c("C133", "10nF C0G", 118, 48.5, "nHV60", "GND"); h.pw("GND", 118, 50); h.lab("nHV60", 124, 47)

h.group("rtm")
h.frame(6, 69, 84, 111, "READY TO MOVE, 12 V half: 1.0 Hz, 50 % duty; steady during the lamp check")
rc4060("U130", 40, 91, "+5V", "RM", "nHV60", "RTM_Q", "24.3k", "1nF C0G", "R134", "R135", "C134")
h.w((35, 90), (22, 90)); h.lab("nHV60", 22, 90, "left"); h.c("C135", "100nF", 14, 78.5, "+5V", "GND"); h.pw("+5V", 14, 77); h.pw("GND", 14, 80)
h.w((45, 96), (50, 96)); h.tag("RTM_Q", 47, 96)
h.part("Diode:BAT54C", "D130", "BAT54C", 53, 96, {"1": "RTM_Q", "2": "LCHK", "3": "LAMP_ON"}, SOT23, fields="above")
h.w((56, 96), (68, 96)); h.r("R136", "10k", 60, 97.5, "LCHK", "GND"); h.pw("GND", 60, 99); h.d2("D131", "BZT52C5V1", 65, 97.5, "LCHK", "GND", sym="Device:D_Zener", rot=270); h.pw("GND", 65, 99); h.tag("LCHK", 62, 96)
h.r("R137", "22k", 69.5, 96, "LCHK", "LAMP_CHK", rot=90); h.w((71, 96), (74, 96)); h.lab("LAMP_CHK", 74, 96)
h.w((53, 98), (53, 104), (58, 104)); h.r("R138", "100k", 53, 105.5, "LAMP_ON", "GND"); h.pw("GND", 53, 107); h.lab("LAMP_ON", 58, 104)
h.frame(86, 69, 161, 98, "One protected switch and one connector per lamp: a shorted lamp does not take the other one down")
switch("U131", 104, 79, "+12V", "LAMP_ON", "IN_L1", "LAMP1", "R139", "R140", None, "1.65k", "C136", "LIM_L1")
switch("U132", 141, 79, "+12V", "LAMP_ON", "IN_L2", "LAMP2", "R141", "R142", None, "1.65k", "C137", "LIM_L2")
h.part(CON + "02", "J4", "LAMP", 112, 92, {"1": "LAMP1", "2": "GND"}, micro(2), fields="above"); h.names(["LAMP1", "GND"], 110, 92, -1)
h.part(CON + "02", "J9", "LAMP", 149, 92, {"1": "LAMP2", "2": "GND"}, micro(2), fields="above"); h.names(["LAMP2", "GND"], 147, 92, -1)

# ================================================================== 6 Sevcon
h = Sheet(d, "sevcon.kicad_sch", "Isolated CAN and throttle for the motor controller")
h.group("can")
h.frame(6, 6, 158, 56, "CAN repeater, 250 kbit/s, not faster: the vehicle controller's bus on the left, the Sevcon's bus, at battery minus, on the right")


def bus(x, sx, y, hi, lo, a, r, jp, dd, gnd, xj):
    """Terminator with a cut-to-open jumper, and the ESD part. sx = 1: to the right of x."""
    j = lambda v: x + sx * v
    h.w((j(0), y), (j(0), y + 6), (j(1), y + 6)); h.part("Jumper:SolderJumper_2_Bridged", jp, "120", j(3), y + 6, {("1" if sx > 0 else "2"): hi, ("2" if sx > 0 else "1"): a}, JP_CUT, fields="under")
    h.w((j(5), y + 6), (j(6), y + 6)); h.r(r, "120 1206", j(7.5), y + 6, *((a, lo) if sx > 0 else (lo, a)), rot=90); h.w((j(9), y + 6), (j(10), y + 6), (j(10), y + 2)); h.tag(a, j(5.5), y + 6, 0, 1)


h.w((12, 23), (31, 23)); h.lab("CANH", 12, 23, "left"); h.w((12, 25), (31, 25)); h.lab("CANL", 12, 25, "left")
bus(13, 1, 23, "CANH", "CANL", "CAN_T", "R150", "JP3", None, "GND", 0)
h.part("Power_Protection:NUP2105L", "D150", "ESDCAN24", 27, 34, {"1": "CANH", "2": "CANL", "3": "GND"}, SOT23, fields="right"); h.w((26, 32), (26, 23)); h.w((28, 32), (28, 25)); h.pw("GND", 27, 36)
h.part("Interface_CAN_LIN:TJA1051T-3", "U150", "TJA1051T/3", 36, 24, {"1": "TXA", "4": "RXA", "5": "+5V", "8": "GND", "2": "GND", "3": "+5V", "6": "CANL", "7": "CANH"}, "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", mirror="y", fields="below")
h.w((36, 28), (31, 28), (31, 29)); h.pw("GND", 31, 29); h.w((36, 20), (36, 18), (40, 18)); h.pw("+5V", 36, 18); h.w((41, 25), (43, 25), (43, 24)); h.pw("+5V", 43, 24); h.w((41, 26), (43, 26), (43, 27)); h.pw("GND", 43, 27)
h.w((40, 18), (40, 16)); h.c("C150", "100nF", 40, 14.5, "GND", "+5V"); h.pw("GND", 40, 13, rot=180)
h.w((41, 22), (48, 22)); h.lab("TXA", 48, 22); h.w((41, 23), (46, 23), (46, 25), (48, 25)); h.lab("RXA", 48, 25)


def path(y, rx, inh_in, tx, orunit, node, inh_out, r, dd, c, iu, rd, cd):
    gate("74xx:74LS32", "U151", "74HC32", orunit, 64, y, f"{rx}_D", inh_in, tx); h.w((52, y - 1), (53, y - 1)); h.lab(rx, 52, y - 1, "left"); h.r(rd, "1k", 54.5, y - 1, rx, f"{rx}_D", rot=90, fields="under"); h.w((56, y - 1), (61, y - 1)); h.c(cd, "100pF C0G", 58, y - 2.5, "GND", f"{rx}_D", fields="left"); h.pw("GND", 58, y - 4, rot=180); h.tag(f"{rx}_D", 60, y - 1); h.w((59, y + 1), (61, y + 1)); h.lab(inh_in, 59, y + 1, "left")
    h.w((67, y), (75, y)); h.tag(tx, 70, y); h.r(r, "3.9k", 76.5, y, tx, node, rot=90); h.w((78, y), (88, y)); h.tag(node, 85, y)
    h.w((73, y), (73, y - 4), (75, y - 4)); h.part("Diode:BAT54W", dd, "BAT54", 76.5, y - 4, {"3": tx, "1": node, "2": None}, SOT23, fields="above"); h.w((78, y - 4), (80, y - 4), (80, y))
    h.c(c, "270pF C0G", 83, y + 1.5, node, "GND"); h.pw("GND", 83, y + 3)
    inv("U152", iu, 91, y, node, inh_out); h.w((94, y), (97, y)); h.lab(inh_out, 97, y)


path(20, "RXA", "INH_B", "TXB", 1, "HOLD_A", "INH_A", "R151", "D151", "C151", 1, "R176", "C173")
path(36, "RXB", "INH_A", "TXA", 2, "HOLD_B", "INH_B", "R152", "D152", "C152", 2, "R177", "C174")
h.note("What one side sends is not sent back: while TXB is low, and for 0.5 to 1.4 us after it,\nINH_A keeps TXA high, so the echo of side B cannot hold side A. The same the other way.\nR176 C173, R177 C174: the echo arrives after the block is up, even with the fastest transceiver.", 50, 46)
h.part("tract:ISO1042DW", "U153", "ISO1042", 118, 22, {"1": "+5V", "3": "TXB", "5": "RXB", "2": "GND", "8": "GND", "16": "V_5", "11": "V_5", "13": "V_CANH", "12": "V_CANL", "15": "V_SGND", "10": "V_SGND", "9": "V_SGND"}, SOIC16W, fields="above")
h.w((112.5, 19), (110, 19), (110, 18)); h.pw("+5V", 110, 18); h.w((112.5, 20), (108, 20)); h.lab("TXB", 108, 20, "left"); h.w((112.5, 21), (108, 21), (108, 23), (106, 23)); h.lab("RXB", 106, 23, "left")
h.w((112.5, 22), (111, 22), (111, 25)); h.w((112.5, 23), (111, 23)); h.pw("GND", 111, 25)
h.w((123.5, 19), (125, 19), (125, 18)); h.w((123.5, 20), (125, 20), (125, 19)); h.pw("V_5", 125, 18)
h.w((123.5, 23), (125, 23), (125, 26)); h.w((123.5, 24), (125, 24)); h.w((123.5, 25), (125, 25)); h.pw("V_SGND", 125, 26)
h.w((123.5, 21), (130, 21), (130, 20), (150, 20)); h.w((123.5, 22), (150, 22)); h.lab("V_CANH", 150, 20); h.lab("V_CANL", 150, 22)
bus(132, 1, 20, "V_CANH", "V_CANL", "V_CAN_T", "R153", "JP4", None, "V_SGND", 0)
h.part("Power_Protection:NUP2105L", "D153", "ESDCAN24", 147, 31, {"1": "V_CANH", "2": "V_CANL", "3": "V_SGND"}, SOT23, fields="right"); h.w((146, 29), (146, 20)); h.w((148, 29), (148, 22)); h.pw("V_SGND", 147, 33)
for x, c, a, b in ((104, "C153", "+5V", "GND"), (112, "C154", "V_5", "V_SGND"), (120, "C155", "V_5", "V_SGND")):
    h.c(c, "100nF", x, 43.5, a, b); h.pw(a, x, 42); h.pw(b, x, 45)
h.note("C153, C154, C155: U153 pins 1, 16, 11", 102, 52)
h.group("iso5")
h.frame(6, 59, 76, 82, "5 V for the Sevcon side: 82 mA needed at most, 100 mA available")
h.part("tract:UCC12040", "U154", "UCC12040", 40, 69, {"3": "+5V", "1": "+5V", "4": "GND", "5": None, "2": "GND", "6": "GND", "7": "GND", "8": "GND", "14": "V_5", "13": "V_5", "15": "V_SGND", "16": "V_SGND", "9": "V_SGND", "10": "V_SGND", "11": "V_SGND", "12": "V_SGND"}, SOIC16W, fields="above")
h.w((34.5, 66), (18, 66)); h.w((34.5, 67), (33, 67), (33, 66)); h.pw("+5V", 18, 66)
h.w((34.5, 68), (32, 68), (32, 75)); h.pw("GND", 32, 75)
for i in range(4):
    h.w((34.5, 70 + i), (32, 70 + i))
h.c("C156", "10uF", 22, 67.5, "+5V", "GND"); h.c("C157", "100nF", 27, 67.5, "+5V", "GND"); h.pw("GND", 22, 69); h.pw("GND", 27, 69)
h.w((45.5, 66), (66, 66)); h.w((45.5, 67), (47, 67), (47, 66)); h.pw("V_5", 66, 66); h.w((45.5, 68), (48, 68), (48, 75)); h.pw("V_SGND", 48, 75)
for i in range(5):
    h.w((45.5, 69 + i), (48, 69 + i))
h.c("C158", "10uF", 54, 67.5, "V_5", "V_SGND"); h.c("C159", "100nF", 60, 67.5, "V_5", "V_SGND"); h.pw("V_SGND", 54, 69); h.pw("V_SGND", 60, 69); h.tp("TP12", "V_5", 63, 66)
h.r("R154", "47k 1206", 70, 75.5, "V_SGND", "V_M"); h.w((70, 74), (70, 73), (66, 73)); h.lab("V_SGND", 66, 73, "left"); h.pw("V_M", 70, 77); h.tp("TP13", "V_SGND", 70, 73); h.fl("V_SGND", 68, 73)
h.group("sevcon")
h.frame(79, 59, 158, 82, "To the motor controller (AMPSEAL 35): key 1, CAN 16/27 or 13/24, throttle 22, minus")
SEV = ["V_KEY", "V_KEY", "V_SGND", "V_SGND", "V_CANH", "V_CANL", "V_THR", "V_SGND"]
h.part(CON + "08", "J8", "SEVCON", 100, 70, {str(i + 1): n for i, n in enumerate(SEV)}, mini(8), fields="above"); h.names(SEV, 98, 67, -1)
h.note("Every one of these wires is high voltage: orange, inside conduit.\nMinus (pins 3, 4, 8) comes from the controller's own B- pin and is joined to\nthe container's minus only through R154, so no motor current can use it.\nThe key contact opens with the relays; no motor torque after a shutdown.", 106, 66)
h.group("throttle")
h.frame(6, 85, 118, 111, "Throttle, only for a kit without torque control over CAN: 0-5 V in, 0-5 V out at battery minus. No input, no 5 V or a broken wire: 0 V, which the Sevcon reads as a wire fault")
h.w((10, 98), (14, 98)); h.lab("THR_IN", 10, 98, "left"); h.r("R155", "15k", 15.5, 98, "THR_IN", "THR_S", rot=90); h.w((17, 98), (31, 98)); h.r("R156", "10k", 20, 99.5, "THR_S", "GND"); h.c("C160", "10nF C0G", 25, 99.5, "THR_S", "GND"); h.pw("GND", 20, 101); h.pw("GND", 25, 101); h.tag("THR_S", 28, 98)
h.part("tract:AMC1311", "U155", "AMC1311B", 36, 98, {"1": "+5V", "2": "THR_S", "3": "GND", "4": "GND", "8": "V_5", "7": "V_TP", "6": "V_TN", "5": "V_SGND"}, SOIC8W, fields="above")
h.w((31, 97), (29, 97), (29, 94), (22, 94)); h.pw("+5V", 29, 94); h.c("C161", "100nF", 22, 92.5, "GND", "+5V"); h.pw("GND", 22, 91, rot=180)
h.w((31, 99), (30, 99), (30, 102)); h.w((31, 100), (30, 100)); h.pw("GND", 30, 102)
h.w((41, 97), (43, 97), (43, 94), (47, 94)); h.pw("V_5", 43, 94); h.c("C162", "100nF", 47, 92.5, "V_SGND", "V_5"); h.pw("V_SGND", 47, 91, rot=180); h.w((41, 100), (43, 100), (43, 102)); h.pw("V_SGND", 43, 102)
h.w((41, 98), (52, 98)); h.tag("V_TP", 48, 98); h.w((41, 99), (46, 99), (46, 101), (52, 101)); h.tag("V_TN", 48, 101, 0, 1)
diffamp(h, 52, 98, 1, "U156", "R157", "R158", "R159", "R160", "C163", "C164", "V_TP", "V_TN", "V_A", "V_THO", "V_SGND", "24.9k", sym="Amplifier_Operational:TLV9062", val="TLV9062", fp="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", pins=lambda p, m, o: {"3": p, "2": m, "1": o})
h.r("R161", "100", 93.5, 99, "V_THO", "V_THR", rot=90); h.w((88, 99), (92, 99)); h.w((95, 99), (106, 99)); h.c("C165", "10nF C0G", 98, 100.5, "V_THR", "V_SGND"); h.pw("V_SGND", 98, 102); h.lab("V_THR", 106, 99)
h.part("tract:BAV99", "D154", "BAV99", 102, 106, {"3": "V_THR", "2": "V_5", "1": "V_SGND"}, SOT23, fields="above"); h.w((98.5, 106), (96, 106)); h.lab("V_THR", 96, 106, "left"); h.w((105.5, 106), (108, 106), (108, 105)); h.pw("V_5", 108, 105); h.w((105.5, 107), (108, 107), (108, 108)); h.pw("V_SGND", 108, 108)

# ================================================================== 7 status, shared chips
h = Sheet(d, "status.kicad_sch", "Status, supplies, spare gates")
h.group("status")
h.frame(6, 6, 158, 34, "Status, buffered twice: a short on these wires cannot reach the logic")
for y, a, o, u1, u2, r1, r2, r3 in ((14, "RUN", "ST_RUN", 3, 4, "R170", "R171", "R172"), (26, "PLUS", "ST_PLUS", 5, 6, "R173", "R174", "R175")):
    m, n, q = f"{o}_A", f"{o}_B", f"{o}_C"
    h.w((14, y), (17, y)); h.lab(a, 14, y, "left"); h.r(r1, "10k", 18.5, y, a, m, rot=90); h.w((20, y), (37, y)); h.tag(m, 32, y); h.r(r2, "100k", 25, y + 1.5, m, "GND"); h.pw("GND", 25, y + 3)
    inv("U152", u1, 40, y, m, n); h.w((43, y), (57, y)); h.tag(n, 50, y); inv("U152", u2, 60, y, n, q); h.w((63, y), (74, y)); h.tag(q, 68, y); h.r(r3, "1k", 75.5, y, q, o, rot=90); h.w((77, y), (84, y)); h.lab(o, 84, y)
h.group("test")
h.frame(100, 78, 158, 98, "Test points of the logic, fiducials")
for i, n in enumerate(("RUN", "PLUS", "OK_F", "nHV60", "LAMP_ON", "POR")):
    h.w((106 + 7 * i, 85), (106 + 7 * i, 87)); h.lab(n, 106 + 7 * i, 87, "down"); h.tp(f"TP{14 + i}", n, 106 + 7 * i, 85)
for i in range(4):
    h.part("Mechanical:Fiducial", f"FID{i + 1}", "FID", 148 + 3 * i, 96, {}, "Fiducial:Fiducial_1mm_Mask2mm", fields="above")
h.group("can")
h.frame(6, 38, 158, 76, "Supplies and unused gates")
h.part(HC14, "U152", "74HC14", 20, 56, {"14": "+5V", "7": "GND"}, SOIC14, unit=7); h.w((20, 51), (20, 49), (26, 49)); h.pw("+5V", 20, 49); h.pw("GND", 20, 61); h.c("C170", "100nF", 26, 50.5, "+5V", "GND"); h.pw("GND", 26, 52)
h.part("74xx:74LS32", "U151", "74HC32", 40, 56, {"14": "+5V", "7": "GND"}, SOIC14, unit=5); h.w((40, 51), (40, 49), (46, 49)); h.pw("+5V", 40, 49); h.pw("GND", 40, 61); h.c("C171", "100nF", 46, 50.5, "+5V", "GND"); h.pw("GND", 46, 52)
for y, u in ((50, 3), (60, 4)):
    gate("74xx:74LS32", "U151", "74HC32", u, 64, y, "GND", "GND", None); h.w((61, y - 1), (59, y - 1), (59, y + 3)); h.w((61, y + 1), (59, y + 1)); h.pw("GND", 59, y + 3)
h.group("throttle")
h.part("Amplifier_Operational:TLV9062", "U156", "TLV9062", 90, 56, {"8": "V_5", "4": "V_SGND"}, "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", unit=3); h.w((89, 53), (89, 50), (96, 50)); h.pw("V_5", 89, 50); h.w((89, 59), (89, 61)); h.pw("V_SGND", 89, 61); h.c("C172", "100nF", 96, 51.5, "V_5", "V_SGND"); h.pw("V_SGND", 96, 53)
h.part("Amplifier_Operational:TLV9062", "U156", "TLV9062", 118, 56, {"5": "V_SGND", "6": "V_SPARE", "7": "V_SPARE"}, "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", unit=2, fields="above"); h.w((115, 55), (112, 55), (112, 58)); h.pw("V_SGND", 112, 58)
h.w((115, 57), (114, 57), (114, 60), (122, 60), (122, 56), (121, 56)); h.tag("V_SPARE", 118, 60, 0, 1)

for h in SHEETS:
    h.flush()
d.write()
single = {n: c for n, c in d.nets().items() if len([x for x in c if not x[0].startswith("#")]) < 2}
if single:
    raise SystemExit(f"nets with a single connection: {single}")
print(f"{OUT}: {len(d.nets())} nets, {len(d.hints)} parts")
