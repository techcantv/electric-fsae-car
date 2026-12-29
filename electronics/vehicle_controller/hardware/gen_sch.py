"""Schematic of board V, the vehicle controller and dash board of the FSAE EV (12 V only).

    python3 -m npi.sch.check hardware/gen_sch.py

Drawn by hand, positions in units of 2.54 mm (draw.py). One block per function; docs/theory.md explains each, calc/vcu_calc.py computes its values and tolerances.
Nets: +12V = after the ideal diode, +12V_x = after fuse x. SDC = shutdown circuit.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_lib  # noqa: E402

gen_lib.main()
from pins import PINS  # noqa: E402
from draw import Sheet  # noqa: E402
from sch_lib import Design  # noqa: E402

NAME = "vehicle_controller"
OUT = os.environ.get("PRODUCT_STUDIO_BUILD") or os.path.join(HERE, NAME)
d = Design(OUT, "FSAE EV vehicle controller and dash board")

# value: (maker part number, LCSC number)
PARTS = {
    "STM32G473VET6": ("STM32G473VET6", "C730122"), "LM74700-Q1": ("LM74700QDBVRQ1", "C2941042"),
    "BSC014N06NS": ("BSC014N06NS", "C113391"), "LMR14030-Q1": ("LMR14030SQDDARQ1", "C485817"),
    "AP7361C-33E": ("AP7361C-33E-13", "C500795"), "TPS7B6950-Q1": ("TPS7B6950QDBVRQ1", "C132202"),
    "BTS7004-1EPP": ("BTS7004-1EPP", "C534825"), "BTS7040-2EPA": ("BTS7040-2EPA", "C534839"),
    "TCAN1042V-Q1": ("TCAN1042VDRQ1", "C485806"), "LM2903B": ("LM2903BIDR", "C2869804"),
    "TLV9001-Q1": ("TLV9001QDBVRQ1", "C19632595"), "SN74AHCT1G125": ("SN74AHCT1G125DBVR", "C7484"),
    "USBLC6-2SC6": ("USBLC6-2SC6", "C7519"), "SMDJ18CA": ("SMDJ18CA", "C2994112"), "SMF5.0A": ("SMF5.0A", "C193402"),
    "NUP2105L": ("NUP2105LT1G", "C14486"), "BAT54S": ("BAT54S", "C408389"), "SS54": ("SS54", "C22452"), "B5819W": ("B5819W", "C8598"),
    "AO3400A": ("AO3400A", "C20917"), "AO3401A": ("AO3401A", "C15127"), "2N7002": ("2N7002", "C8545"),
    "10uH 8A": ("MWSA1004S-100MT", "C408487"), "8MHz": ("TAXM8M4RDBCCT2T", "C400090"), "600R@100MHz": ("BLM18KG601SN1D", "C85833"),
    "red": ("KT-0603R", "C2286"), "green": ("KT-0603G", "C12624"),
    "PTC 0.1A": ("BSMD1206-010-60V", "C883116"), "PTC 0.5A": ("BSMD1206-050-30V", "C883126"), "PTC 1.1A": ("BSMD1206-110-16V", "C2803346"),
    "BOOT": ("TS-1187A-B-A-B", "C318884"), "RESET": ("TS-1187A-B-A-B", "C318884"),
    "100nF": ("CC0603KRX7R9BB104", "C14663"), "1uF": ("CL21B105KBFNNNE", "C28323"), "4.7uF": ("CL21B475KOFNNNE", "C107365"),
    "10uF": ("CL21A106KAYNNNE", "C15850"), "10uF 50V": ("CL32B106KBJNNNE", "C138687"), "22uF 25V": ("CL32B226KAJNNNE", "C309062"),
    "220uF 35V": ("RVT220UF35V67RV0024", "C2836441"), "220nF": ("CL10B224KB8NNNC", "C64705"), "47nF": ("CL10B473KB8NNNC", "C1622"),
    "22nF": ("CL10B223KB8NNNC", "C21122"), "10nF": ("0603B103K500NT", "C57112"), "4.7nF": ("0603B472K500NT", "C53987"),
    "1nF": ("CL10B102KB8NNNC", "C1588"), "12pF": ("CL10C120JB8NNNC", "C38523"),
    "22": ("0603WAF220JT5E", "C23345"), "47": ("0805W8F470JT5E", "C17714"), "60.4": ("0805W8F604JT5E", "C72998"),
    "100": ("0603WAF1000T5E", "C22775"), "1k": ("0603WAF1001T5E", "C21190"), "2.2k": ("0603WAF2201T5E", "C4190"),
    "4.7k": ("0603WAF4701T5E", "C23162"), "4.99k": ("0603WAF4991T5E", "C23046"), "5.1k": ("0603WAF5101T5E", "C23186"),
    "10k": ("0603WAF1002T5E", "C25804"), "14.3k": ("FRC0603F1432TS", "C2933145"), "17.4k": ("0603WAF1742T5E", "C22819"),
    "22k": ("0603WAF2202T5E", "C31850"), "33k": ("0603WAF3302T5E", "C4216"), "49.9k": ("0603WAF4992T5E", "C23184"),
    "100k": ("0603WAF1003T5E", "C25803"), "2.2M": ("0603WAF2204T5E", "C22938"),
    "100k 0.1%": ("RT0603BRD07100KL", "C122538"), "150k 0.1%": ("RT0603BRD07150KL", "C326734"), "4.7k 0.1%": ("RT0603BRD074K7L", "C513565"),
    "FUSE 10A": ("Keystone 3568 + Littelfuse 0297010 (10 A mini blade)", "C5249699"),
    "FUSE 7.5A": ("Keystone 3568 + Littelfuse 029707.5 (7.5 A mini blade)", "C5249699"),
    "FUSE 3A": ("Keystone 3568 + Littelfuse 0297003 (3 A mini blade)", "C5249699"),
    "APPS1": ("Molex 43650-0300", "C503478"), "APPS2": ("Molex 43650-0300", "C503478"), "BRAKE PRESSURE": ("Molex 43650-0400", "C277684"),
    "DISPLAY": ("Molex 43650-0500", "C492351"), "COCKPIT": ("Molex 43650-0600", "C492352"), "BMS CAN": ("Molex 43045-0600", "C127367"),
    "TRACTIVE BOARD": ("Molex 43045-1000", "C122421"), "SHUTDOWN BOARD": ("Molex 43045-1200", "C277636"),
    "WHEELS + WATER": ("Molex 43045-1600", "C277731"), "PUMP": ("CJT C3030WR-2x2P (= Molex 43045-0400)", "C5362472"),
    "FAN": ("CJT C3030WR-2x2P (= Molex 43045-0400)", "C5362472"), "LIGHTS": ("HCTL HC-MX3.0-2*4AW (= Molex 43045-0800)", "C3294385"),
    "USB-C": ("TYPE-C-31-M-12", "C165948"), "microSD": ("DM3AT-SF-PEJM5(21)", "C49260564"), "SWD": ("PZ1.27-2x5P SMD", "C41376037"),
    "+12V IN": ("Wuerth 74651194 (M4 stud)", ""), "0V IN": ("Wuerth 74651194 (M4 stud)", ""),
}
d.mpn = {k: v[0] for k, v in PARTS.items()}
d.lcsc = {k: v[1] for k, v in PARTS.items() if v[1]}

MF1 = "Connector_Molex:Molex_Micro-Fit_3.0_43650-0{0}00_1x0{0}_P3.00mm_Horizontal"
MF2 = "Connector_Molex:Molex_Micro-Fit_3.0_43045-{0:02d}00_2x{1:02d}_P3.00mm_Horizontal"
R0603, R0805 = "Resistor_SMD:R_0603_1608Metric", "Resistor_SMD:R_0805_2012Metric"
C0603, C0805, C1210 = "Capacitor_SMD:C_0603_1608Metric", "Capacitor_SMD:C_0805_2012Metric", "Capacitor_SMD:C_1210_3225Metric"
FUSE, PTC = "Fuse:Fuseholder_Blade_Mini_Keystone_3568", "Fuse:Fuse_1206_3216Metric"
SOT23, SOT235, SOT236 = (f"Package_TO_SOT_SMD:SOT-23{x}" for x in ("", "-5", "-6"))
TSDSO, SOIC8 = "Package_SO:Infineon_PG-TSDSO-14-22", "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
SOD123, LEDFP = "Diode_SMD:D_SOD-123", "LED_SMD:LED_0603_1608Metric"


def r(h, v, x, y, a, b, hz=False, **k):
    return h.two("Device:R", "R", v, x, y, a, b, R0805 if v in ("47", "60.4") else R0603, hz, **k)


def c(h, v, x, y, a, b="GND", **k):
    fp = C1210 if v in ("10uF 50V", "22uF 25V") else C0805 if v.endswith("uF") else C0603
    return h.two("Device:C", "C", v, x, y, a, b, fp, **k)


def clamp(h, x, y, net):
    """BAT54S on the wire at (x, y): to 0 V on the left, to 3.3 V on the right. The series resistor limits the current."""
    h.part("Diode:BAT54S", "D", "BAT54S", x, y + 2, {"1": "GND", "2": "+3V3", "3": net}, SOT23, mirror="x", fields="below")


def tp(h, net, x, y):
    h.part("Connector:TestPoint", "TP", net.replace("+", ""), x, y, {"1": net}, "TestPoint:TestPoint_Pad_D1.5mm")


def tvs5(h, x, y, net):
    h.part("Device:D_Zener", "D", "SMF5.0A", x, y + 1.5, {"1": net, "2": "GND"}, "Diode_SMD:D_SOD-123F", rot=270)


def ptc(h, value, x, y, a, b, ref):
    h.two("Device:Polyfuse", "F", value, x, y, a, b, PTC, True, ref=ref)


def conn1(h, ref, value, x, y, nets, **k):
    n = len(nets)
    h.part(f"Connector_Generic:Conn_01x{n:02d}", "J", value, x, y, {str(i + 1): v for i, v in enumerate(nets)}, MF1.format(n), ref=ref, fields="above", **k)


def conn2(h, ref, value, x, y, nets, **k):
    n = len(nets) // 2
    h.part(f"Connector_Generic:Conn_02x{n:02d}_Top_Bottom", "J", value, x, y, {str(i + 1): v for i, v in enumerate(nets)}, MF2.format(2 * n, n), ref=ref,
           fields="above", **k)


def divider(h, x, y, a, b, cap="22nF", bottom="150k 0.1%", top="100k 0.1%"):
    """a - series resistor - node b with resistor, capacitor and clamp - label b. 27 units wide, 7 down."""
    r(h, top, x, y, a, b, True)
    h.w((x + 3, y), (x + 27, y)); h.right(b, x + 27, y)
    r(h, bottom, x + 6, y, b, "GND")
    c(h, cap, x + 13, y, b)
    clamp(h, x + 21, y, b)


exec(open(os.path.join(HERE, "sheets_power.py")).read())
exec(open(os.path.join(HERE, "sheets_signal.py")).read())

d.write()
import glob  # noqa: E402
for _f in glob.glob(os.path.join(OUT, "*.kicad_sch")):      # the revision in every title block
    _s = open(_f).read()
    if '(rev "' not in _s and "(title_block" in _s:
        _i = _s.index("(company", _s.index("(title_block"))
        open(_f, "w").write(_s[:_i] + '(rev "A")\n    ' + _s[_i:])
import npi.sch as _n  # noqa: E402
sym = {p[1]: p[2] for p in _n.symbol_pins(_n.load_symbol("MCU_ST_STM32G4:STM32G473VETx"))}
bad = [n for n, (port, num, _f) in PINS.items() if sym[str(num)] != port]
if bad or len({v[0] for v in PINS.values()}) != len(PINS):
    raise SystemExit(f"pins.py disagrees with the symbol: {bad}")
single = {n: c for n, c in d.nets().items() if len([x for x in c if not x[0].startswith("#")]) < 2}
if single:
    raise SystemExit(f"nets with a single connection: {single}")
print(f"{OUT}: {len(d.nets())} nets, {len(d.hints)} parts")
