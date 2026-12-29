# Pedals, shutdown status, wheels, cockpit, controller, networks. Run by gen_sch.py.
h = Sheet(d, "pedals.kicad_sch", "Accelerator sensors, brake pressure")
for i, up in ((1, False), (2, True)):
    y = 10 + 34 * (i - 1)
    h.block(f"Accelerator sensor {i}: " + ("signal falls with the pedal, an open wire reads 5 V = fault" if up else "signal rises with the pedal, an open wire reads 0 V = fault"),
            10, y, 92, y + 32, "Two rising sensors: on sensor 2 move the 4.7k from pull-up to pull-down and change fw/src/car_config.h." if up else None)
    v5, sig = f"APPS{i}_5V", f"APPS{i}_SIG"
    ya, yb = y + 8.5, y + 20.5
    conn1(h, f"J{2 + i}", f"APPS{i}", 16, yb, [v5, sig, "GND"], mirror="y")
    h.w((18, yb - 1), (20, yb - 1), (20, ya), (46, ya)); h.right(v5, 27, ya - 2); h.w((25, ya), (25, ya - 2), (27, ya - 2))
    h.w((18, yb), (46, yb)); h.tag(sig, 22, yb, 0, 1)
    h.w((18, yb + 1), (19, yb + 1), (19, yb + 4)); h.power("GND", 19, yb + 4)
    r(h, "4.7k 0.1%", 30, ya, v5, sig, dnp=not up); h.w((30, ya + 3), (30, yb))
    r(h, "4.7k 0.1%", 34, yb, sig, "GND", dnp=up)
    c(h, "1nF", 41, yb, sig)
    divider(h, 46, ya, v5, f"APPS{i}_VS"); divider(h, 46, yb, sig, f"APPS{i}_AD")
h.block("Brake pressure 0.5 to 4.5 V and its 5 V reference, buffered on the shutdown board", 95, 10, 158, 48,
        "250 k to ground: nothing on this board can disturb the shutdown board.")
conn1(h, "J5", "BRAKE PRESSURE", 101, 26, ["BP1", "BP2", "BP_REF", "GND"], mirror="y")
for k, (a, b) in enumerate((("BP1", "BP1_AD"), ("BP2", "BP2_AD"), ("BP_REF", "BPREF_AD"))):
    yy = 16 + 10 * k
    if k == 0:
        h.w((103, 25), (107, 25), (107, 16), (118, 16))
    elif k == 1:
        h.w((103, 26), (118, 26))
    else:
        h.w((103, 27), (107, 27), (107, 36), (118, 36))
    h.tag(a, 113, yy)
    divider(h, 118, yy, a, b)
h.w((103, 28), (104, 28), (104, 31)); h.power("GND", 104, 31)

h = Sheet(d, "brake_light.kicad_sch", "Brake light from the brake pressure, without software")
h.block("Light on above about 7 bar in either circuit; the controller can only add light, never remove it", 10, 10, 140, 66,
        "Own 5 V regulator and comparators: the light works with the controller dead. Threshold is a fraction of the shutdown board's 5 V reference, like the sensors.")
cx, y1 = 60, 26
y2, yt = y1 + 16, y1 + 8
A = {"3": "BL_TH", "2": "BL_P1", "1": "BRAKE_N", "5": "BL_TH", "6": "BL_P2", "7": "BRAKE_N", "8": "5V_BL", "4": "GND"}
h.part("Comparator:LM2903", "U", "LM2903B", cx, y1, A, SOIC8, ref="U15", unit=1, mirror="x", fields="above")
h.part("Comparator:LM2903", "U", "LM2903B", cx, y2, A, SOIC8, ref="U15", unit=2, fields="above")
for a, b, yy in (("BP1", "BL_P1", y1 - 1), ("BP2", "BL_P2", y2 + 1), ("BP_REF", "BL_TH", yt)):
    h.w((18, yy), (24, yy)); h.left(a, 18, yy); r(h, "100k", 24, yy, a, b, True)
    h.w((27, yy), (57 if yy != yt else 60, yy)); h.tag(b, 42, yy); c(h, "10nF", 34, yy, b)
h.w((55, y1 + 1), (55, y2 - 1)); h.w((55, y1 + 1), (57, y1 + 1)); h.w((55, y2 - 1), (57, y2 - 1))
r(h, "14.3k", 48, yt, "BL_TH", "GND")
r(h, "2.2M", 60, yt, "BL_TH", "BRAKE_N", True)
h.w((63, yt), (66, yt)); h.w((63, y1), (66, y1)); h.w((63, y2), (66, y2)); h.w((66, y1), (66, y2))
h.w((66, y1), (94, y1)); h.tag("BRAKE_N", 88, y1)
r(h, "10k", 72, y1 - 8, "5V_BL", "BRAKE_N"); h.w((72, y1 - 5), (72, y1)); h.w((72, y1 - 8), (78, y1 - 8)); h.right("5V_BL", 78, y1 - 8)
h.part("Transistor_FET:2N7002", "Q", "2N7002", 80, y1 + 8, {"G": "BRK_MCU", "S": "GND", "D": "BRAKE_N"}, SOT23, ref="Q2")
h.w((81, y1 + 6), (81, y1)); h.w((78, y1 + 8), (76, y1 + 8), (76, y1 + 12), (72, y1 + 12)); h.left("BRK_MCU", 72, y1 + 12); r(h, "100k", 76, y1 + 12, "BRK_MCU", "GND")
h.part("Transistor_FET:AO3401A", "Q", "AO3401A", 96, y1, {"G": "BRAKE_N", "S": "5V_BL", "D": "BRAKE_ON"}, SOT23, ref="Q3", mirror="x")
h.w((97, y1 - 2), (97, y1 - 5)); h.up("5V_BL", 97, y1 - 5)
h.w((97, y1 + 2), (97, y1 + 8), (120, y1 + 8)); h.right("BRAKE_ON", 120, y1 + 8)
r(h, "10k", 103, y1 + 8, "BRAKE_ON", "GND"); r(h, "10k", 112, y1 + 8, "BRAKE_ON", "BRK_SENSE"); h.w((112, y1 + 11), (120, y1 + 11)); h.right("BRK_SENSE", 120, y1 + 11)
h.part("Comparator:LM2903", "U", "LM2903B", 104, y1 + 26, A, SOIC8, ref="U15", unit=3, fields="right")
h.w((103, y1 + 23), (103, y1 + 21), (115, y1 + 21)); h.right("5V_BL", 115, y1 + 21); c(h, "100nF", 111, y1 + 21, "5V_BL")

h = Sheet(d, "inputs_shutdown.kicad_sch", "Shutdown board status")
h.block("Every line: 0 V or open wire = not ok, 3.3 to 14 V = ok. 133 k to ground, cannot feed the shutdown circuit", 10, 10, 158, 72)
J6 = ["BSPD_OK", "IMD_OK", "BMS_OK", "SDC1", "SDC2", "SDC3", "SDC4", "SDC5", "RESET_SW", "GND", "GND", None]
conn2(h, "J6", "SHUTDOWN BOARD", 26, 30, J6)
for k in range(6):
    h.w((24, 28 + k), (22, 28 + k)); h.left(J6[k], 22, 28 + k)
for k in range(3):
    h.w((29, 28 + k), (31, 28 + k)); h.right(J6[6 + k], 31, 28 + k)
h.w((29, 31), (31, 31), (31, 34)); h.w((29, 32), (31, 32)); h.power("GND", 31, 34)
for k, (a, b) in enumerate((("BSPD_OK", "BSPD_IN"), ("IMD_OK", "IMD_IN"), ("BMS_OK", "BMS_IN"), ("RESET_SW", "RESET_IN"), ("SDC1", "SDC1_IN"), ("SDC2", "SDC2_IN"), ("SDC3", "SDC3_IN"),
                            ("SDC4", "SDC4_IN"), ("SDC5", "SDC5_IN"))):
    x, y = (52, 16 + 11 * k) if k < 5 else (110, 16 + 11 * (k - 5))
    h.w((x, y), (x + 2, y)); h.left(a, x, y); divider(h, x + 2, y, a, b, "10nF", "100k", "33k")

h = Sheet(d, "inputs_sensors.kicad_sch", "Wheel speed, water temperature, start button, LED bar")
h.block("Wheel speed (Hall, open collector) and water temperature (NTC)", 10, 10, 158, 62)
J8 = ["WS_5V", "WS_5V", "WS_5V", "WS_5V", "GND", "GND", "NTC1", "NTC2", "WHEEL_FL", "WHEEL_FR", "WHEEL_RL", "WHEEL_RR", "GND", "GND", "GND", "GND"]
conn2(h, "J8", "WHEELS + WATER", 26, 30, J8)
h.w((24, 27), (22, 27)); h.w((24, 28), (22, 28)); h.w((24, 29), (22, 29)); h.w((24, 30), (22, 30)); h.w((22, 27), (22, 30)); h.w((22, 27), (20, 27)); h.left("WS_5V", 20, 27)
h.w((24, 31), (23, 31), (23, 32)); h.w((24, 32), (23, 32), (20, 32), (20, 33)); h.power("GND", 20, 33)
h.w((24, 33), (22, 33), (22, 37)); h.down("NTC1", 22, 37); h.w((24, 34), (24, 37)); h.down("NTC2", 24, 37)
for k in range(4):
    h.w((29, 27 + k), (31, 27 + k)); h.right(J8[8 + k], 31, 27 + k); h.w((29, 31 + k), (31, 31 + k))
h.w((31, 31), (31, 37)); h.power("GND", 31, 37)
for k, w in enumerate(("FL", "FR", "RL", "RR")):
    x, y = 58 + 50 * (k // 2), 21 + 13 * (k % 2)
    h.w((x, y), (x + 5, y)); h.left(f"WHEEL_{w}", x, y); r(h, "2.2k", x + 2, y - 3, "WS_5V", f"WHEEL_{w}")
    r(h, "10k", x + 5, y, f"WHEEL_{w}", f"WS_{w}", True); h.w((x + 8, y), (x + 28, y)); h.right(f"WS_{w}", x + 28, y)
    c(h, "1nF", x + 12, y, f"WS_{w}"); clamp(h, x + 20, y, f"WS_{w}")
for k in (1, 2):
    x, y = 58 + 50 * (k - 1), 50
    h.w((x, y), (x + 5, y)); h.left(f"NTC{k}", x, y); r(h, "1k", x + 2, y - 3, "+3V3A", f"NTC{k}")
    r(h, "10k", x + 5, y, f"NTC{k}", f"NTC{k}_AD", True); h.w((x + 8, y), (x + 28, y)); h.right(f"NTC{k}_AD", x + 28, y)
    c(h, "100nF", x + 12, y, f"NTC{k}_AD"); clamp(h, x + 20, y, f"NTC{k}_AD")
h.block("Cockpit: start button with lamp, shift and charge LED bar (optional)", 10, 65, 158, 92)
conn1(h, "J7", "COCKPIT", 20, 76, ["START_SW", "GND", "START_LAMP", "+12V_AUX", "LEDBAR_5V", "LEDBAR_OUT"], mirror="y")
h.w((22, 74), (37, 74)); h.tag("START_SW", 26, 74)
r(h, "4.7k", 34, 71, "+3V3", "START_SW")
r(h, "10k", 37, 74, "START_SW", "START_IN", True); h.w((40, 74), (60, 74)); h.right("START_IN", 60, 74); c(h, "100nF", 44, 74, "START_IN"); clamp(h, 52, 74, "START_IN")
h.w((22, 75), (25, 75)); h.right("GND", 25, 75)
h.w((22, 76), (25, 76)); h.right("START_LAMP", 25, 76); h.w((22, 77), (25, 77)); h.right("+12V_AUX", 25, 77)
h.w((22, 78), (25, 78)); h.right("LEDBAR_5V", 25, 78); h.w((22, 79), (25, 79)); h.right("LEDBAR_OUT", 25, 79)
h.part("Transistor_FET:AO3400A", "Q", "AO3400A", 82, 80, {"G": "START_LED", "S": "GND", "D": "START_LAMP"}, SOT23, ref="Q5")
h.w((83, 78), (83, 74)); h.up("START_LAMP", 83, 74); h.w((80, 80), (74, 80)); h.left("START_LED", 74, 80); r(h, "100k", 77, 80, "START_LED", "GND")
h.part("74xGxx:74AHCT1G125", "U", "SN74AHCT1G125", 116, 76, {"1": "GND", "2": "LEDBAR", "3": "GND", "4": "LEDBAR_Y", "5": "+5V"}, SOT235, ref="U17", fields="below")
h.w((110, 76), (102, 76)); h.left("LEDBAR", 102, 76); r(h, "100k", 106, 76, "LEDBAR", "GND")
h.w((116, 72), (118, 72), (118, 71)); h.power("GND", 118, 71, rot=180)
h.w((114, 72), (114, 70), (106, 70)); h.power("+5V", 109, 70); h.w((106, 70), (103, 70)); h.part("Device:C", "C", "100nF", 101.5, 70, {"1": "GND", "2": "+5V"}, C0603, rot=90)
h.w((121, 76), (127, 76)); h.tag("LEDBAR_Y", 123, 76); r(h, "100", 127, 76, "LEDBAR_Y", "LEDBAR_OUT", True); h.w((130, 76), (134, 76)); h.right("LEDBAR_OUT", 134, 76)
h.power("+5V", 132, 85); h.w((132, 85), (134, 85)); ptc(h, "PTC 1.1A", 134, 85, "+5V", "LEDBAR_5V", "F10"); h.w((137, 85), (142, 85)); h.right("LEDBAR_5V", 142, 85)

h = Sheet(d, "controller.kicad_sch", "Controller, clock, reset, debug, status lamps")
h.block("STM32G473, Cortex-M4F at 160 MHz", 10, 10, 78, 92)
nets = {port: net for net, (port, _n, _f) in PINS.items()}
ux, uy = 44, 53
h.part("MCU_ST_STM32G4:STM32G473VETx", "U", "STM32G473VET6", ux, uy, {"VDD": "+3V3", "VBAT": "+3V3", "VDDA": "+3V3A", "VREF+": "+3V3A", "VSS": "GND", "VSSA": "GND", "*": None} | nets,
       "Package_QFP:LQFP-100_14x14mm_P0.5mm", ref="U1", fields="below")
for k in range(-3, 3):
    h.w((ux + k, uy - 29), (ux + k, uy - 31))
h.w((ux - 3, uy - 31), (ux + 2, uy - 31)); h.power("+3V3", ux, uy - 31)
h.w((ux + 3, uy - 29), (ux + 3, uy - 33), (ux + 6, uy - 33)); h.right("+3V3A", ux + 6, uy - 33)
h.w((ux, uy + 28), (ux, uy + 30)); h.w((ux + 1, uy + 28), (ux + 1, uy + 30), (ux, uy + 30)); h.power("GND", ux, uy + 30)
h.block("Decoupling at the supply pins, filtered analog supply and reference", 82, 10, 158, 38)
h.w((88, 17), (129, 17)); h.power("+3V3", 88, 17)
for k in range(6):
    c(h, "100nF", 92 + 6 * k, 17, "+3V3")
c(h, "10uF", 129, 17, "+3V3")
h.w((88, 28), (92, 28)); h.power("+3V3", 88, 28)
h.two("Device:FerriteBead", "FB", "600R@100MHz", 92, 28, "+3V3", "+3V3A", "Inductor_SMD:L_0603_1608Metric", True, ref="FB1")
h.w((95, 28), (130, 28)); h.right("+3V3A", 130, 28)
for k, v in enumerate(("10uF", "1uF", "100nF", "100nF")):
    c(h, v, 100 + 7 * k, 28, "+3V3A")
h.block("Clock 8 MHz", 82, 41, 118, 60)
h.part("Device:Crystal_GND24", "Y", "8MHz", 100, 47, {"1": "OSC_IN", "3": "OSC_OUT", "2": "GND", "4": "GND"}, "Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm", ref="Y1", fields="above")
h.w((98.5, 47), (93, 47)); h.left("OSC_IN", 93, 47); h.w((101.5, 47), (107, 47)); h.right("OSC_OUT", 107, 47)
c(h, "12pF", 95, 47, "OSC_IN"); c(h, "12pF", 105, 47, "OSC_OUT")
h.block("Debug, reset, boot (hold BOOT while pressing RESET: load over USB)", 82, 63, 158, 92)
h.part("Connector:Conn_ARM_JTAG_SWD_10", "J", "SWD", 92, 77, {"1": "+3V3", "2": "SWDIO", "3": "GND", "4": "SWCLK", "5": "GND", "6": "SWO", "7": None, "8": None, "9": "GND", "10": "NRST"},
       "Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD", ref="J17", fields="below")
h.w((92, 83), (92, 85)); h.w((91, 83), (91, 85), (92, 85)); h.power("GND", 92, 85)
SW = "Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A"
h.w((97, 74), (118, 74)); h.tag("NRST", 106, 74); c(h, "100nF", 111, 74, "NRST")
h.part("Switch:SW_Push", "SW", "RESET", 120, 74, {"1": "NRST", "2": "GND"}, SW, ref="SW2", fields="above"); h.w((122, 74), (124, 74), (124, 77)); h.power("GND", 124, 77)
h.power("+3V3", 130, 74); h.w((130, 74), (132, 74)); h.part("Switch:SW_Push", "SW", "BOOT", 134, 74, {"1": "BOOT0", "2": "+3V3"}, SW, ref="SW1", rot=180, fields="above")
h.w((136, 74), (146, 74)); h.right("BOOT0", 146, 74); r(h, "10k", 141, 74, "BOOT0", "GND")
h.block("Status lamps on the board", 121, 41, 158, 61.5)
for k, (n, col) in enumerate((("LED_HB", "green"), ("LED_R2D", "green"), ("LED_CAN1", "green"), ("LED_CAN2", "green"), ("LED_FAULT", "red"))):
    x = 126 + 7 * k
    h.up(n, x, 48); r(h, "1k", x, 49, n, n + "_A"); h.w((x, 48), (x, 49))
    h.part("Device:LED", "D", col, x, 55.5, {"1": "GND", "2": n + "_A"}, LEDFP, rot=90)
    h.w((x, 52), (x, 54))

h = Sheet(d, "can.kicad_sch", "CAN 1: battery, charger. CAN 2: motor controller")
for i, ref, title in ((1, "U13", "CAN 1: battery management and charger, 250 kbit/s"), (2, "U14", "CAN 2: motor controller, isolated on the tractive board")):
    y = 10 + 34 * (i - 1)
    h.block(title, 10, y, 132, y + 32, "TERM: 120 ohm, closed when made. Cut the solder jumper when this board is not at the end of the cable.")
    H, L = f"CAN{i}_H", f"CAN{i}_L"
    x, yy = 40, y + 15
    h.part("vcu:TCAN1042V", "U", "TCAN1042V-Q1", x, yy, {"TXD": f"CAN{i}_TX", "RXD": f"CAN{i}_RX", "STB": f"CAN{i}_STB", "VIO": "+3V3", "VCC": "+5V", "GND": "GND", "CANH": H, "CANL": L},
           SOIC8, ref=ref, fields="above")
    h.w((35, yy - 2), (28, yy - 2)); h.left(f"CAN{i}_TX", 28, yy - 2); h.w((35, yy - 1), (28, yy - 1)); h.left(f"CAN{i}_RX", 28, yy - 1)
    h.w((35, yy), (18, yy)); h.left(f"CAN{i}_STB", 18, yy); r(h, "10k", 22, yy - 6, "+3V3", f"CAN{i}_STB"); h.w((22, yy - 3), (22, yy))
    h.w((35, yy + 2), (22, yy + 2)); h.power("+3V3", 22, yy + 2, rot=90); c(h, "100nF", 30, yy + 2, "+3V3")
    h.w((45, yy + 1), (56, yy + 1)); h.power("+5V", 56, yy + 1, rot=270); c(h, "100nF", 53, yy + 1, "+5V"); h.w((45, yy + 2), (47, yy + 2), (47, yy + 4)); h.power("GND", 47, yy + 4)
    h.w((45, yy - 2), (108, yy - 2)); h.right(H, 108, yy - 2)
    h.w((45, yy - 1), (62, yy - 1), (62, yy + 8), (108, yy + 8)); h.right(L, 108, yy + 8)
    h.part("Jumper:SolderJumper_2_Bridged", "JP", f"TERM {i}", 72, yy, {"1": H, "2": f"CAN{i}_T"}, "Jumper:SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm", ref=f"JP{i}", rot=270)
    r(h, "60.4", 72, yy + 2, f"CAN{i}_T", f"CAN{i}_M"); r(h, "60.4", 72, yy + 5, f"CAN{i}_M", L)
    h.w((72, yy + 5), (84, yy + 5)); h.tag(f"CAN{i}_M", 78, yy + 5); h.tag(f"CAN{i}_T", 72, yy + 2, -1, 0); h.part("Device:C", "C", "4.7nF", 84, yy + 3.5, {"1": "GND", "2": f"CAN{i}_M"}, C0603)
    h.part("Power_Protection:NUP2105L", "D", "NUP2105L", 98, yy + 3, {"1": H, "2": L, "3": "GND"}, SOT23, fields="right")
    h.w((97, yy + 1), (97, yy - 2)); h.w((99, yy + 1), (101, yy + 1), (101, yy + 8))
    h.w((98, yy + 5), (95, yy + 5)); h.power("GND", 95, yy + 5)
    if i == 1:
        conn2(h, "J9", "BMS CAN", 122, yy + 3, [H, L, "GND", H, L, "GND"])
        for k, n in enumerate((H, L)):
            h.w((120, yy + 2 + k), (119, yy + 2 + k)); h.left(n, 119, yy + 2 + k); h.w((125, yy + 2 + k), (126, yy + 2 + k)); h.right(n, 126, yy + 2 + k)
        h.w((120, yy + 4), (120, yy + 6)); h.power("GND", 120, yy + 6); h.w((125, yy + 4), (125, yy + 6)); h.power("GND", 125, yy + 6)

h = Sheet(d, "tractive_link.kicad_sch", "Signals to and from the tractive board")
h.block("Tractive board connector: everything on it is on the 12 V side of the isolation", 10, 10, 158, 51)
J10 = ["CAN2_H", "CAN2_L", "GND", "KEY_5V", "PACK_SENSE", "THR_OUT", "GND", "HV_SENSE", "ST_PLUS", "ST_RUN"]
conn2(h, "J10", "TRACTIVE BOARD", 28, 24, J10)
for k in (0, 1, 3, 4):
    h.w((26, 22 + k), (24, 22 + k)); h.left(J10[k], 24, 22 + k)
h.w((26, 24), (14, 24), (14, 28)); h.power("GND", 14, 28)
for k in (0, 2, 3, 4):
    h.w((31, 22 + k), (34, 22 + k)); h.right(J10[5 + k], 34, 22 + k)
h.w((31, 23), (32, 23), (32, 20), (40, 20), (40, 28)); h.power("GND", 40, 28)
for k, (a, b2) in enumerate((("HV_SENSE", "HV_AD"), ("PACK_SENSE", "PACK_AD"))):
    h.w((56 + 52 * k, 18), (58 + 52 * k, 18)); h.left(a, 56 + 52 * k, 18); divider(h, 58 + 52 * k, 18, a, b2, "1nF")
for k, (a, b2) in enumerate((("ST_PLUS", "TSTAT_IN"), ("ST_RUN", "TRUN_IN"))):
    h.w((56 + 52 * k, 29), (58 + 52 * k, 29)); h.left(a, 56 + 52 * k, 29); divider(h, 58 + 52 * k, 29, a, b2, "10nF", "100k", "33k")
h.part("74xGxx:74AHCT1G125", "U", "SN74AHCT1G125", 34, 42, {"1": "GND", "2": "KEY_EN", "3": "GND", "4": "KEY_Y", "5": "+5V"}, SOT235, ref="U19", fields="below")
h.w((28, 42), (20, 42)); h.left("KEY_EN", 20, 42); r(h, "100k", 24, 42, "KEY_EN", "GND")
h.w((34, 38), (36, 38), (36, 37)); h.power("GND", 36, 37, rot=180)
h.w((32, 38), (32, 36), (27, 36)); h.power("+5V", 27, 36); h.part("Device:C", "C", "100nF", 23, 36, {"1": "GND", "2": "+5V"}, C0603, rot=90); h.w((27, 36), (24.5, 36))
h.w((39, 42), (45, 42)); h.tag("KEY_Y", 42, 42); r(h, "100", 45, 42, "KEY_Y", "KEY_5V", True); h.w((48, 42), (52, 42)); h.right("KEY_5V", 52, 42)
h.s.text("5 V closes the relay on the tractive board that feeds the motor controller's key input; 0 V in reset", 59 * 2.54, 42 * 2.54, size=1.5)
h.block("Throttle voltage 0 to 5 V, only for a motor controller kit without torque control over CAN. Off in the delivered firmware", 10, 54, 158, 87)
h.w((22, 68), (24, 68)); h.left("THR_DAC", 22, 68); r(h, "1k", 24, 68, "THR_DAC", "THR_P", True)
h.part("vcu:TLV9001DBV", "U", "TLV9001-Q1", 52, 69, {"IN+": "THR_P", "IN-": "THR_FB", "OUT": "THR_O", "V+": "+5V", "V-": "GND"}, SOT235, ref="U16", fields="above")
h.w((27, 68), (47.5, 68)); h.tag("THR_P", 40, 68); r(h, "100k", 32, 68, "THR_P", "GND")
h.w((47.5, 69), (44, 69), (44, 78), (52, 78)); h.tag("THR_FB", 44, 76, -1, 0); r(h, "10k", 48, 78, "THR_FB", "GND")
r(h, "4.99k", 52, 78, "THR_FB", "THR_O", True); h.w((55, 78), (60, 78), (60, 70)); h.w((56.5, 70), (74, 70)); h.tag("THR_O", 64, 70)
h.w((56.5, 68), (62, 68), (62, 64)); h.power("+5V", 62, 64); h.w((62, 64), (68, 64)); h.part("Device:C", "C", "100nF", 68, 65.5, {"1": "+5V", "2": "GND"}, C0603)
r(h, "100", 74, 70, "THR_O", "THR_OUT", True); h.w((77, 70), (104, 70)); h.tag("THR_OUT", 80, 70); h.w((104, 70), (106, 70), (106, 64), (112, 64)); h.right("THR_OUT", 112, 64)
r(h, "10k", 84, 70, "THR_OUT", "GND"); c(h, "10nF", 90, 70, "THR_OUT"); tvs5(h, 98, 70, "THR_OUT")
r(h, "100k", 106, 70, "THR_OUT", "THR_RB", True); h.w((109, 70), (125, 70)); h.right("THR_RB", 125, 70); r(h, "150k 0.1%", 113, 70, "THR_RB", "GND"); c(h, "22nF", 121, 70, "THR_RB")

h = Sheet(d, "service.kicad_sch", "Display, USB, memory card")
h.block("Serial display 5 V", 10, 10, 100, 34)
conn1(h, "J14", "DISPLAY", 88, 20, ["DISP_5V", "GND", "DISP_TXD", "DISP_RXD", "GND"])
h.power("+5V", 50, 16); h.w((50, 16), (52, 16)); ptc(h, "PTC 1.1A", 52, 16, "+5V", "DISP_5V", "F9"); h.w((55, 16), (80, 16), (80, 18), (86, 18)); h.tag("DISP_5V", 70, 16)
c(h, "10uF", 57, 16, "DISP_5V")
h.w((86, 19), (83, 19), (83, 25)); h.w((86, 22), (83, 22)); h.power("GND", 83, 25)
h.w((70, 21), (81, 21), (81, 20), (86, 20)); r(h, "100", 67, 21, "DISP_TX", "DISP_TXD", True); h.left("DISP_TX", 65, 21); h.w((65, 21), (67, 21)); h.tag("DISP_TXD", 76, 21)
h.w((86, 21), (84, 21), (84, 26), (50, 26)); h.tag("DISP_RXD", 76, 26, 0, 1)
h.part("Device:R", "R", "4.7k", 48.5, 26, {"1": "DISP_RX", "2": "DISP_RXD"}, R0603, rot=90); h.w((47, 26), (24, 26)); h.left("DISP_RX", 24, 26)
clamp(h, 34, 26, "DISP_RX"); r(h, "10k", 42, 23, "+3V3", "DISP_RX")
h.block("USB-C, service only: load and console", 10, 38, 100, 72)
h.part("Connector:USB_C_Receptacle_USB2.0_16P", "J", "USB-C", 22, 54, {"VBUS": "VBUS", "GND": "GND", "SHIELD": "GND", "CC1": "USB_CC1", "CC2": "USB_CC2", "D+": "USB_CP", "D-": "USB_CN",
       "SBU1": None, "SBU2": None}, "Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12", ref="J15", fields="above")
h.w((28, 48), (60, 48)); h.right("VBUS", 60, 48); c(h, "1uF", 54, 48, "VBUS")
h.w((28, 50), (41, 50)); h.tag("USB_CC1", 34, 50); r(h, "5.1k", 41, 50, "USB_CC1", "GND", True, fields="under")
h.w((28, 51), (34, 51)); h.right("USB_CC2", 34, 51)
h.w((44, 57), (48, 57)); h.left("USB_CC2", 44, 57); r(h, "5.1k", 48, 57, "USB_CC2", "GND")
h.w((28, 53), (30, 53), (30, 54)); h.w((28, 54), (30, 54), (64, 54)); h.tag("USB_CN", 58, 54); h.w((28, 55), (30, 55), (30, 56)); h.w((28, 56), (30, 56), (36, 56), (36, 55), (64, 55)); h.tag("USB_CP", 58, 55, 0, 1)
h.part("Power_Protection:USBLC6-2SC6", "U", "USBLC6-2SC6", 66, 54, {"1": "USB_CN", "6": "USB_DM", "3": "USB_CP", "4": "USB_DP", "5": "VBUS", "2": "GND"}, SOT236, ref="U18", fields="right")
h.w((68, 54), (76, 54)); h.right("USB_DM", 76, 54); h.w((68, 55), (76, 55)); h.right("USB_DP", 76, 55)
h.w((22, 63), (22, 65)); h.w((19, 63), (19, 65), (22, 65)); h.power("GND", 22, 65)
h.block("Log, microSD on SPI", 102, 10, 158, 54)
h.part("Connector:Micro_SD_Card_Det2", "J", "microSD", 146, 40, {"1": "SD_D2", "2": "SD_CS", "3": "SD_MOSI", "4": "+3V3", "5": "SD_CLK", "6": "GND", "7": "SD_MISO", "8": "SD_D1",
       "9": "GND", "10": "SD_DET", "SH": "GND"}, "Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5", ref="J16", fields="above")
h.power("+3V3", 122, 16); h.w((122, 16), (142, 16))
for k, (n, yy) in enumerate((("SD_D2", 36), ("SD_CS", 37), ("SD_MISO", 42), ("SD_D1", 43), ("SD_DET", 44))):
    x = 122 + 3 * k
    r(h, "10k", x, 16, "+3V3", n); h.w((x, 19), (x, yy), (137, yy))
c(h, "10uF", 137, 16, "+3V3"); c(h, "100nF", 142, 16, "+3V3")
for n, yy in (("SD_CS", 37), ("SD_MISO", 42), ("SD_DET", 44)):
    xx = {"SD_CS": 125, "SD_MISO": 128, "SD_DET": 134}[n]
    h.w((xx, yy), (119, yy)); h.left(n, 119, yy)
h.w((137, 38), (119, 38)); h.left("SD_MOSI", 119, 38)
h.w((137, 40), (113, 40)); h.tag("SD_CLK", 120, 40, 0, 1); r(h, "22", 110, 40, "SD_SCK", "SD_CLK", True); h.w((110, 40), (109, 40)); h.left("SD_SCK", 109, 40)
h.w((137, 45), (136, 45), (136, 47)); h.power("GND", 136, 47)
