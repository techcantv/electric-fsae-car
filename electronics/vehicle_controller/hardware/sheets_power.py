# Sheets 1 to 3 and 7: supplies, high-side switches. Run by gen_sch.py.
STUD = "TerminalBlock_Wuerth:Wuerth_REDCUBE-THR_WP-THRSH_74651194_THR"
h = Sheet(d, "power_in.kicad_sch", "12 V in: reverse polarity, surge, one fuse for each branch")
h.block("12 V input, reverse polarity and surge protection", 10, 10, 100, 50,
        "Bidirectional TVS: a reversed battery only blocks. No alternator in the car, so no true load dump: 18 V TVS keeps the high-side switches below 35 V.")
h.part("Connector:Screw_Terminal_01x01", "J", "+12V IN", 15, 30, {"1": "VIN"}, STUD, ref="J1", mirror="y", fields="above")
h.w((17, 30), (42, 30)); h.tag("VIN", 21, 30)
h.part("Device:D_TVS", "D", "SMDJ18CA", 27, 31.5, {"1": "GND", "2": "VIN"}, "Diode_SMD:D_SMC", ref="D1", rot=90)
c(h, "100nF", 34, 30, "VIN")
h.part("Transistor_FET:BSC028N06LS3", "Q", "BSC014N06NS", 44, 29, {"1": "VIN", "2": "VIN", "3": "VIN", "4": "VGATE", "5": "+12V"},
       "Package_TO_SOT_SMD:TDSON-8-1", ref="Q1", rot=270, fields="under")
h.part("Power_Management:LM74700", "U", "LM74700-Q1", 44, 21, {"ANODE": "VIN", "EN": "VIN", "VCAP": "VCAP", "GND": "GND", "GATE": "VGATE", "CATHODE": "+12V"},
       SOT236, ref="U2", mirror="x")
h.w((44, 25), (44, 27)); h.tag("VGATE", 44, 26, 1, 0)
h.w((41, 25), (41, 30)); h.w((47, 25), (47, 30))
h.w((39, 19), (36, 19), (36, 27), (41, 27))                               # EN to the anode
c(h, "220nF", 32, 20, "VCAP", "VIN"); h.w((39, 20), (32, 20)); h.w((32, 23), (32, 27), (36, 27)); h.tag("VCAP", 32, 20, -1, 0)
h.w((46, 30), (81, 30)); h.power("+12V", 52, 30)
for x in (57, 65):
    h.two("Device:C_Polarized", "C", "220uF 35V", x, 30, "+12V", "GND", "Capacitor_SMD:CP_Elec_8x10.5")
c(h, "10uF 50V", 73, 30, "+12V")
r(h, "100k", 81, 30, "+12V", "V12_AD")
h.w((81, 33), (93, 33)); h.right("V12_AD", 93, 33)
r(h, "22k", 81, 33, "V12_AD", "GND"); c(h, "100nF", 88, 33, "V12_AD")
h.part("Connector:Screw_Terminal_01x01", "J", "0V IN", 15, 42, {"1": "GND"}, STUD, ref="J2", mirror="y", fields="above")
h.w((17, 42), (30, 42), (30, 43)); h.power("GND", 30, 43); tp(h, "GND", 25, 42)
h.w((46, 42), (52, 42)); h.power("+12V", 46, 42); tp(h, "+12V", 52, 42)
h.block("One mini blade fuse for each branch, all in holders on the board", 10, 53, 100, 84,
        "1000 A breaking capacity at 32 V DC. Upstream: 30 A fuse at the battery, 12 AWG wire to J1 and J2.")
h.w((18, 60), (18, 78)); h.power("+12V", 18, 60)
for i, (ref, value, net) in enumerate((("F1", "FUSE 10A", "+12V_PUMP"), ("F2", "FUSE 10A", "+12V_FAN"), ("F3", "FUSE 7.5A", "+12V_OUT"), ("F4", "FUSE 3A", "+12V_LOG"))):
    y = 60 + 6 * i
    h.w((18, y), (26, y))
    h.two("Device:Fuse", "F", value, 26, y, "+12V", net, FUSE, True, ref=ref)
    h.w((29, y), (60 if i == 3 else 46, y))
    if i < 3:
        h.right(net, 46, y)
h.tag("+12V_LOG", 38, 78)
ptc(h, "PTC 0.5A", 60, 78, "+12V_LOG", "+12V_AUX", "F8"); h.w((63, 78), (72, 78)); h.right("+12V_AUX", 72, 78)
h.s.text("for the lamp in the start button", 64 * 2.54, 80.5 * 2.54, size=1.5)
h.block("Mounting, M4, not connected", 104, 10, 140, 24)
for i in range(4):
    h.part("Mechanical:MountingHole", "H", "M4", 110 + 8 * i, 18, {}, "MountingHole:MountingHole_4.3mm_M4", ref=f"H{i + 1}")

h = Sheet(d, "supplies.kicad_sch", "5 V and 3.3 V, separate 5 V for each sensor group")
h.block("5 V, 2.5 A step-down at 500 kHz", 10, 10, 150, 34)
h.part("vcu:LMR14030", "U", "LMR14030-Q1", 50, 22, {"VIN": "+12V_LOG", "EN": None, "RT": "BK_RT", "SS": "BK_SS", "BOOT": "BK_BOOT", "SW": "BK_SW", "FB": "BK_FB", "GND": "GND", "EP": "GND"},
       "Package_SO:SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm", ref="U3", fields="above")
h.w((18, 20), (45, 20)); h.left("+12V_LOG", 18, 20)
c(h, "10uF 50V", 22, 20, "+12V_LOG"); c(h, "10uF 50V", 29, 20, "+12V_LOG"); c(h, "100nF", 36, 20, "+12V_LOG")
h.w((45, 23), (41, 23), (41, 27)); h.tag("BK_RT", 41, 25, -1, 0); r(h, "49.9k", 41, 27, "BK_RT", "GND")
h.w((45, 24), (45, 28)); h.tag("BK_SS", 45, 27, 1, 0); c(h, "22nF", 45, 28, "BK_SS")
h.w((55, 20), (60, 20), (60, 16), (66, 16)); h.tag("BK_BOOT", 63, 16)
h.part("Device:C", "C", "100nF", 66, 17.5, {"1": "BK_BOOT", "2": "BK_SW"}, C0603); h.w((66, 19), (66, 21))
h.w((55, 21), (78, 21)); h.tag("BK_SW", 74, 21)
h.part("Device:D_Schottky", "D", "SS54", 71, 22.5, {"1": "BK_SW", "2": "GND"}, "Diode_SMD:D_SMA", ref="D2", rot=270)
h.two("Device:L", "L", "10uH 8A", 78, 21, "BK_SW", "+5V", "Inductor_SMD:L_Sunlord_MWSA1004S", True, ref="L1")
h.w((81, 21), (124, 21)); h.power("+5V", 124, 21)
r(h, "100k", 87, 21, "+5V", "BK_FB"); r(h, "17.4k", 87, 27, "BK_FB", "GND")
h.w((87, 24), (87, 27)); h.w((55, 23), (62, 23), (62, 26), (87, 26)); h.tag("BK_FB", 78, 26)
h.w((55, 24), (57, 24), (57, 29)); h.w((55, 25), (57, 25)); h.power("GND", 57, 29)
for x in (95, 103, 111):
    c(h, "22uF 25V", x, 21, "+5V")
tp(h, "+5V", 119, 21)
h.block("3.3 V, from the car or from USB on the bench", 10, 36, 150, 54)
h.power("+5V", 16, 46); h.w((16, 46), (20, 46))
h.part("Device:D_Schottky", "D", "B5819W", 21.5, 46, {"1": "V33_IN", "2": "+5V"}, SOD123, rot=180, fields="under")
h.w((16, 52), (20, 52)); h.left("VBUS", 16, 52)
h.part("Device:D_Schottky", "D", "B5819W", 21.5, 52, {"1": "V33_IN", "2": "VBUS"}, SOD123, rot=180, fields="under")
h.w((23, 46), (42, 46)); h.w((23, 52), (28, 52), (28, 46)); h.tag("V33_IN", 32, 46); c(h, "10uF", 36, 46, "V33_IN")
h.part("Regulator_Linear:AP7361C-33E", "U", "AP7361C-33E", 45, 46, {"VI": "V33_IN", "GND": "GND", "VO": "+3V3"}, "Package_TO_SOT_SMD:SOT-223-3_TabPin2", ref="U4", fields="above")
h.w((48, 46), (80, 46)); h.power("+3V3", 74, 46)
c(h, "10uF", 52, 46, "+3V3"); c(h, "10uF", 61, 46, "+3V3"); tp(h, "+3V3", 68, 46)
r(h, "1k", 80, 46, "+3V3", "LED_PWR", True); h.w((83, 46), (90, 46)); h.tag("LED_PWR", 86, 46)
h.part("Device:LED", "D", "green", 90, 47.5, {"1": "GND", "2": "LED_PWR"}, LEDFP, rot=90)
for i, (ref, f, out, net, title) in enumerate((("U5", "F5", "5V_A1", "APPS1_5V", "Accelerator sensor 1 only"), ("U6", "F6", "5V_A2", "APPS2_5V", "Accelerator sensor 2 only"),
                                               ("U7", "F7", "5V_WS", "WS_5V", "Wheel speed sensors only"), ("U8", None, "5V_BL", None, "Brake light hardware only"))):
    x, y = 10 + 71 * (i % 2), 56 + 17 * (i // 2)
    h.block(f"5 V, {title}", x, y, x + 69, y + 15.5)
    y += 6
    h.w((x + 8, y), (x + 17, y)); h.left("+12V_LOG", x + 8, y)
    c(h, "1uF", x + 12, y, "+12V_LOG")
    h.part("vcu:TPS7B6950DBV", "U", "TPS7B6950-Q1", x + 21.5, y + 1, {"IN": "+12V_LOG", "GND": "GND", "OUT": out, "2": None}, SOT235, ref=ref, fields="above")
    if f:
        h.w((x + 26, y), (x + 44, y)); h.tag(out, x + 28, y)
        c(h, "4.7uF", x + 32, y, out); tvs5(h, x + 39, y, out)
        ptc(h, "PTC 0.1A", x + 44, y, out, net, f)
        h.w((x + 47, y), (x + 59, y)); h.right(net, x + 59, y)
        c(h, "100nF", x + 51, y, net); tp(h, net, x + 56, y)
    else:
        h.w((x + 26, y), (x + 44, y)); h.right(out, x + 44, y); c(h, "4.7uF", x + 32, y, out); tp(h, out, x + 39, y)

h = Sheet(d, "outputs_motors.kicad_sch", "High-side switches: pump and fan")
for i, (ref, name, j) in enumerate((("U9", "PUMP", "J11"), ("U10", "FAN", "J12"))):
    y = 10 + 40 * i
    h.block(f"{name.title()}, 10 A, short-circuit proof, current measured", 10, y, 140, y + 38)
    vs, gp, en, is_ = f"+12V_{name}", f"PG_{name}", f"{name}_EN", f"IS_{name}"
    ux, uy = 60, y + 18
    h.part("Power_Management:BTS7004-1EPP", "U", "BTS7004-1EPP", ux, uy, {"GND": gp, "IN": f"{name}_IN", "DEN": f"{name}_DEN", "IS": is_, "VS": vs} |
           {str(n): f"{name}_OUT" for n in (8, 9, 10, 12, 13, 14)}, TSDSO, ref=ref, fields="right")
    h.w((40, uy - 7), (86, uy - 7)); h.left(vs, 40, uy - 7); h.w((ux, uy - 7), (ux, uy - 3))
    c(h, "47nF", 75, uy - 7, vs, gp); c(h, "100nF", 86, uy - 7, vs)
    h.w((75, uy - 4), (78, uy - 4), (78, uy + 9), (ux, uy + 9)); h.w((ux, uy + 3), (ux, uy + 9))
    r(h, "47", ux, uy + 9, gp, "GND"); h.tag(gp, 70, uy + 9)
    h.w((18, uy - 1), (28, uy - 1)); h.left(en, 18, uy - 1); r(h, "100k", 23, uy - 1, en, "GND")
    r(h, "4.7k", 28, uy - 1, en, f"{name}_IN", True); h.w((31, uy - 1), (57, uy - 1)); h.tag(f"{name}_IN", 50, uy - 1)
    h.w((36, uy + 2), (40, uy + 2)); h.left("SNS_EN", 36, uy + 2)
    r(h, "4.7k", 40, uy + 2, "SNS_EN", f"{name}_DEN", True); h.w((43, uy + 2), (55, uy + 2), (55, uy), (57, uy)); h.tag(f"{name}_DEN", 49, uy + 2)
    h.w((57, uy + 1), (57, uy + 5), (46, uy + 5)); h.tag(is_, 52, uy + 5)
    r(h, "1k", 46, uy + 5, is_, "GND"); h.w((46, uy + 5), (41, uy + 5))
    h.part("Device:R", "R", "4.7k", 39.5, uy + 5, {"1": f"{is_}_AD", "2": is_}, R0603, rot=90)
    h.w((38, uy + 5), (16, uy + 5)); h.left(f"{is_}_AD", 16, uy + 5); c(h, "10nF", 34, uy + 5, f"{is_}_AD"); clamp(h, 25, uy + 5, f"{is_}_AD")
    h.w((63, uy), (110, uy)); h.tag(f"{name}_OUT", 95, uy); c(h, "10nF", 90, uy, f"{name}_OUT")
    conn2(h, j, name, 113, uy, ["GND", "GND", f"{name}_OUT", f"{name}_OUT"], mirror="y")
    h.w((110, uy), (110, uy + 1)); h.w((115, uy), (118, uy), (118, uy + 4)); h.w((115, uy + 1), (118, uy + 1)); h.power("GND", 118, uy + 4)

h = Sheet(d, "outputs_lights.kicad_sch", "High-side switches: brake light, buzzer, two spares")
for i, (ref, g, a, b, ina, inb, title) in enumerate((("U11", "BB", "BRAKE_LIGHT", "BUZZER", "BRAKE_ON", "BUZZ_EN", "Brake light 1.5 A and buzzer 1 A"),
                                                     ("U12", "SP", "SPARE1", "SPARE2", "SP1_EN", "SP2_EN", "Two spare outputs, 2 A each"))):
    y = 10 + 42 * i
    h.block(title, 10, y, 108, y + 40.5)
    vs, gp, is_ = "+12V_OUT", f"PG_{g}", f"IS_{g}"
    ux, uy = 62, y + 19
    h.part("vcu:BTS7040-2EPA", "U", "BTS7040-2EPA", ux, uy, {"GND": gp, "IN0": f"{a}_IN", "IN1": f"{b}_IN", "DEN": f"{g}_DEN", "DSEL": f"{g}_DSEL", "IS": is_, "VS": vs, "OUT0": a, "OUT1": b,
           "7": None, "11": None}, TSDSO, ref=ref, fields="above")
    h.w((67, uy - 3), (69, uy - 3), (69, uy - 9), (95, uy - 9)); h.right(vs, 95, uy - 9)
    c(h, "100nF", 90, uy - 9, vs); c(h, "47nF", 80, uy - 9, vs, gp); h.down(gp, 80, uy - 5); h.w((80, uy - 6), (80, uy - 5))
    for net, sw, yy in ((ina, a, uy - 9), (inb, b, uy - 2)):
        h.w((18, yy), (34, yy)); h.left(net, 18, yy)
        if net != "BRAKE_ON":
            r(h, "100k", 22, yy, net, "GND")
        r(h, "4.7k", 34, yy, net, f"{sw}_IN", True)
        h.w((37, yy), (54, yy)) if yy == uy - 9 else h.w((37, yy), (57, yy))
        h.tag(f"{sw}_IN", 42, yy)
    h.w((54, uy - 9), (54, uy - 3), (57, uy - 3))
    for net, pin, yy, py in (("SNS_EN", f"{g}_DEN", uy + 3, uy), ("SNS_SEL", f"{g}_DSEL", uy + 6, uy + 1)):
        h.w((30, yy), (34, yy)); h.left(net, 30, yy); r(h, "4.7k", 34, yy, net, pin, True)
        xx = 52 if py == uy else 54
        h.w((37, yy), (xx, yy), (xx, py), (57, py)); h.tag(pin, 48 if py != uy else 43, yy, 0, 1 if py != uy else -1)
    h.w((57, uy + 2), (56, uy + 2), (56, uy + 11), (50, uy + 11)); h.tag(is_, 53, uy + 11, 0, 1)
    r(h, "1k", 50, uy + 11, is_, "GND"); h.w((50, uy + 11), (45, uy + 11))
    h.part("Device:R", "R", "4.7k", 43.5, uy + 11, {"1": f"{is_}_AD", "2": is_}, R0603, rot=90)
    h.w((42, uy + 11), (20, uy + 11)); h.left(f"{is_}_AD", 20, uy + 11); c(h, "10nF", 38, uy + 11, f"{is_}_AD"); clamp(h, 29, uy + 11, f"{is_}_AD")
    h.w((57, uy + 4), (57, uy + 11)); h.tag(gp, 57, uy + 9, 1, 0); r(h, "47", 57, uy + 11, gp, "GND")
    for net, yy in ((a, uy - 1), (b, uy + 1)):
        x1 = 74 if yy < uy else 82
        h.w((67, yy), (90, yy)); h.right(net, 90, yy)
        c(h, "10nF", x1, yy, net)
h.block("Lights and sound connector", 112, 10, 150, 32)
conn2(h, "J13", "LIGHTS", 131, 20, ["GND", "GND", "GND", "GND", "SPARE1", "SPARE2", "BRAKE_LIGHT", "BUZZER"], mirror="y")
for k, n in enumerate(("SPARE1", "SPARE2", "BRAKE_LIGHT", "BUZZER")):
    h.w((128, 19 + k), (126, 19 + k)); h.left(n, 126, 19 + k)
    h.w((133, 19 + k), (135, 19 + k))
h.w((135, 19), (135, 25)); h.power("GND", 135, 25)
h.block("Current sense selection, off at reset", 112, 36, 150, 50)
for x, n in ((124, "SNS_EN"), (142, "SNS_SEL")):
    h.left(n, x - 2, 42); h.w((x - 2, 42), (x, 42)); r(h, "100k", x, 42, n, "GND")
