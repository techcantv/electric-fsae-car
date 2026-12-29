"""The project library: hardware/lib/fsae_s.kicad_sym and fsae_s.pretty (parts KiCad does not have).

    python3 hardware/gen_lib.py          # gen_sch.py runs it by itself

Pin numbers come from the makers' datasheets (read 28 Dec 2026), not from third-party symbols:
  TLV9024RTE        TI SNOSDA3H table 4-3, WQFN column; the pad goes to V-. Package RTE0016C, pad 1.68 mm.
  TLE4250-2G        Infineon rev 1.0 section 3.1. The package is SCT595, not SOT-23-5: pin 5 is a 1.2 mm wide lead.
  BTS5200-4EKA      Infineon rev 1.0 section 3.1. PG-DSO-14-48-EP, pad 6.4 x 2.65 mm = supply.
  NCV4264-2C        onsemi rev 4: 1 VIN, 2 and tab GND, 3 VOUT.
  MAX809            1 GND, 2 RESET#, 3 VCC (SOT-23).
  SZNUD3124LT1G     onsemi rev 15: 1 gate, 2 source, 3 drain.
"""
import os
import re

LIB = "fsae_s"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "lib")
KS = os.environ.get("KICAD_SYMBOLS", "/usr/share/kicad/symbols")
KF = os.environ.get("KICAD_FOOTPRINTS", "/usr/share/kicad/footprints")
G = 2.54


def font(h=""):
    return f"(effects (font (size 1.27 1.27)){h})"


def symbol(name, prefix, descr, left, right, width=10, datasheet=""):
    """left / right: [(number, name, electrical type) or None for a gap], top to bottom."""
    rows = max(len(left), len(right))
    top = (rows - 1) // 2 * G + G
    bot = top - (rows + 1) * G
    hw = width * G / 2
    s = [f'\t(symbol "{name}"\n\t\t(exclude_from_sim no) (in_bom yes) (on_board yes)']
    for k, v, x, y, h in (("Reference", prefix, -hw, top + 1.27, " (justify left)"),
                          ("Value", name, -hw, bot - 1.27, " (justify left)"), ("Footprint", "", 0, 0, " hide"),
                          ("Datasheet", datasheet, 0, 0, " hide"), ("Description", descr, 0, 0, " hide")):
        s.append(f'\t\t(property "{k}" "{v}" (at {x:g} {y:g} 0) {font(h)})')
    s.append(f'\t\t(symbol "{name}_0_1" (rectangle (start {-hw:g} {top:g}) (end {hw:g} {bot:g}) '
             f'(stroke (width 0.254) (type default)) (fill (type background))))')
    s.append(f'\t\t(symbol "{name}_1_1"')
    for side, pins in ((-1, left), (1, right)):
        for i, p in enumerate(pins):
            if p is None:
                continue
            num, nm, typ = p
            y = top - G * (i + 1)
            s.append(f'\t\t\t(pin {typ} line (at {side * (hw + G):g} {y:g} {0 if side < 0 else 180}) (length {G}) '
                     f'(name "{nm}" {font()}) (number "{num}" {font()}))')
    s.append("\t\t)\n\t)")
    return "\n".join(s)


def tlv9024():
    """KiCad's LM339 drawing with the WQFN-16 pin numbers. TI's WQFN: V+ 1, IN1- 2, IN1+ 4, IN2- 5, IN2+ 6, IN3- 7, IN3+ 8, IN4- 9,
    IN4+ 11, V- 12, OUT4 13, OUT3 14, OUT2 15, OUT1 16, no connection 3 and 10, pad 17."""
    t = open(os.path.join(KS, "Comparator.kicad_sym")).read()
    i = t.index('(symbol "LM339"')
    depth, j = 0, i
    while True:
        depth += {"(": 1, ")": -1}.get(t[j], 0)
        j += 1
        if depth == 0:
            break
    s = t[i:j].replace("LM339", "TLV9024RTE").replace("Quad Differential Comparators, SOIC-14/TSSOP-14", "Quad comparator, open drain, rail to rail, WQFN-16")
    s = s.replace("https://www.st.com/resource/en/datasheet/lm139.pdf", "https://www.ti.com/lit/ds/symlink/tlv9024.pdf")
    m = {"4": "2", "5": "4", "6": "5", "7": "6", "8": "7", "9": "8", "10": "9", "11": "11", "2": "16", "1": "15", "14": "14", "13": "13", "12": "12", "3": "1"}
    s = re.sub(r'\(number "(\d+)"', lambda q: f'(number "{m[q[1]]}"', s)
    k = s.index('(symbol "TLV9024RTE_5_1"') + len('(symbol "TLV9024RTE_5_1"')
    extra = (f'\n\t\t\t(pin passive line (at -2.54 -7.62 90) (length 3.81) (name "EP" {font()}) (number "17" {font()}))'
             f'\n\t\t\t(pin no_connect line (at 2.54 1.27 180) (length 2.54) (name "NC" {font()}) (number "3" {font()}))'
             f'\n\t\t\t(pin no_connect line (at 2.54 -1.27 180) (length 2.54) (name "NC" {font()}) (number "10" {font()}))')
    return "\t" + s[:k] + extra + s[k:]


def pmos():
    """KiCad's P-channel drawing with DPAK pin numbers: 1 gate, 2 drain (tab), 3 source."""
    t = open(os.path.join(KS, "Device.kicad_sym")).read()
    i = t.index('(symbol "Q_PMOS"')
    depth, j = 0, i
    while True:
        depth += {"(": 1, ")": -1}.get(t[j], 0)
        j += 1
        if depth == 0:
            break
    s = t[i:j].replace("Q_PMOS", "PMOS_DPAK")
    for a, b in (("G", "1"), ("D", "2"), ("S", "3")):
        s = s.replace(f'(number "{a}"', f'(number "{b}"')
    return "\t" + s


def bat54():
    """KiCad's Schottky diode with the SOT-23 numbers of the single BAT54: 1 anode, 3 cathode, 2 not connected."""
    t = open(os.path.join(KS, "Device.kicad_sym")).read()
    i = t.index('(symbol "D_Schottky"')
    depth, j = 0, i
    while True:
        depth += {"(": 1, ")": -1}.get(t[j], 0)
        j += 1
        if depth == 0:
            break
    s = t[i:j].replace("D_Schottky", "BAT54").replace('(number "1"', '(number "K"').replace('(number "2"', '(number "1"').replace('(number "K"', '(number "3"')
    return "\t" + s


P, I, O, PI, PO, NC = "passive", "input", "output", "power_in", "power_out", "no_connect"
SYMS = [
    tlv9024(),
    symbol("TLE4250-2G", "U", "Voltage tracker 50 mA for sensors off the board, output safe against a short to the battery, SCT595-5",
           [("3", "I", PI), None, ("1", "ADJ/EN", I)], [("4", "Q", PO), None, ("2", "GND", PI), ("5", "GND", PI)], 8),
    symbol("NCV4264-2C", "U", "5 V 100 mA low dropout regulator, 45 V, automotive, SOT-223",
           [("1", "VIN", PI), None], [("3", "VOUT", PO), ("2", "GND", PI)], 8),
    symbol("BTS5200-4EKA", "U", "Four protected high-side switches, 200 mohm, 12 V, PG-DSO-14-48-EP",
           [("7", "IN0", I), ("6", "IN1", I), ("8", "IN2", I), ("9", "IN3", I), None, ("10", "DEN", I), ("5", "DSEL0", I), ("4", "DSEL1", I)],
           [("15", "VS", PI), None, ("1", "OUT0", P), ("2", "OUT1", P), ("14", "OUT2", P), ("13", "OUT3", P), None, ("12", "IS", P), ("11", "GND", PI),
            ("3", "NC", NC)], 10),
    symbol("MAX809", "U", "5 V supervisor, 4.63 V, 140 ms minimum reset, push-pull active low, SOT-23",
           [("3", "VCC", PI), None], [("2", "~{RESET}", O), ("1", "GND", PI)], 7),
    pmos(),
    bat54(),
    symbol("SZNUD3124", "Q", "Relay driver with clamp and gate resistors, automotive, SOT-23",
           [None, ("1", "G", I)], [("3", "D", P), None, ("2", "S", P)], 5),
]


def fp_sct595():
    """Infineon's reflow footprint, datasheet figure 4."""
    pads = [("1", -.95, 1.2, .4, .5), ("2", 0, 1.2, .75, .5), ("3", .95, 1.2, .4, .5), ("4", .95, -1.2, .4, .5), ("5", -.5, -1.2, 1.3, .5)]
    pads = [(n, x, y * 1.04, w, h + .1) for n, x, y, w, h in pads]                 # 0.1 mm longer for hand rework
    s = [f'\t(pad "{n}" smd roundrect (at {x:g} {y:g}) (size {w:g} {h:g}) (layers "F.Cu" "F.Mask" "F.Paste") (roundrect_rratio 0.2))' for n, x, y, w, h in pads]
    L = lambda x0, y0, x1, y1, la, w: f'\t(fp_line (start {x0:g} {y0:g}) (end {x1:g} {y1:g}) (stroke (width {w}) (type solid)) (layer "{la}"))'  # noqa: E731
    s += [L(*q, "F.Fab", .1) for q in ((-1.45, -.8, 1.45, -.8), (1.45, -.8, 1.45, .8), (1.45, .8, -1.45, .8), (-1.45, .8, -1.45, -.8))]
    s += [L(-1.55, -.8, -1.55, .8, "F.SilkS", .12), L(1.55, -.8, 1.55, .8, "F.SilkS", .12)]
    s += ['\t(fp_circle (center -1.6 1.35) (end -1.5 1.35) (stroke (width 0.2) (type solid)) (fill solid) (layer "F.SilkS"))']
    s += [L(*q, "F.CrtYd", .05) for q in ((-1.8, -1.8, 1.8, -1.8), (1.8, -1.8, 1.8, 1.8), (1.8, 1.8, -1.8, 1.8), (-1.8, 1.8, -1.8, -1.8))]
    s += ['\t(model "${KICAD10_3DMODEL_DIR}/Package_TO_SOT_SMD.3dshapes/SOT-23-5.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 -90)))']
    return ('(footprint "Infineon_PG-SCT595-5"\n\t(version 20240108)\n\t(generator "gen_lib")\n\t(layer "F.Cu")\n\t(descr "Infineon PG-SCT595-5, TLE4250-2 datasheet figure 4")\n'
            '\t(attr smd)\n\t(property "Reference" "REF**" (at 0 -2.6 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
            '\t(property "Value" "Infineon_PG-SCT595-5" (at 0 2.6 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))\n' + "\n".join(s) + "\n)\n")


def fp_dso14ep():
    """KiCad's SOIC-14 with the 6.4 x 2.65 mm supply pad of PG-DSO-14-48-EP and vias under it."""
    t = open(os.path.join(KF, "Package_SO.pretty", "SOIC-14_3.9x8.7mm_P1.27mm.kicad_mod")).read()
    t = t.replace('"SOIC-14_3.9x8.7mm_P1.27mm"', '"Infineon_PG-DSO-14-48-EP"', 1)
    ep = ['\t(pad "15" smd rect (at 0 0) (size 2.65 6.4) (layers "F.Cu" "F.Mask"))']
    ep += [f'\t(pad "" smd roundrect (at {x:g} {y:g}) (size 1.05 1.2) (layers "F.Paste") (roundrect_rratio 0.2))' for x in (-.65, .65) for y in (-2.4, -.8, .8, 2.4)]
    ep += [f'\t(pad "15" thru_hole circle (at {x:g} {y:g}) (size 0.7 0.7) (drill 0.3) (layers "*.Cu"))' for x in (-1, 0, 1) for y in (-2.8, -1.6, 0, 1.6, 2.8)]
    i = t.rindex(")")
    return t[:i] + "\n".join(ep) + "\n)\n"


def main():
    os.makedirs(os.path.join(OUT, LIB + ".pretty"), exist_ok=True)
    new = {os.path.join(OUT, LIB + ".kicad_sym"): '(kicad_symbol_lib\n\t(version 20231120)\n\t(generator "gen_lib")\n\t(generator_version "8.0")\n' + "\n".join(SYMS) + "\n)\n",
           os.path.join(OUT, LIB + ".pretty", "Infineon_PG-SCT595-5.kicad_mod"): fp_sct595(),
           os.path.join(OUT, LIB + ".pretty", "Infineon_PG-DSO-14-48-EP.kicad_mod"): fp_dso14ep()}
    for f, t in new.items():
        if not os.path.exists(f) or open(f).read() != t:                          # an unchanged file keeps its date: the studio's steps stay fresh
            open(f, "w").write(t)


if __name__ == "__main__":
    main()
