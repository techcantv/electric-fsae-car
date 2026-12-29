"""The project library: lib/tract.kicad_sym and lib/tract.pretty (parts KiCad does not have).

    python3 hardware/gen_lib.py

Pin tables and drawings read 2026-12-28 in docs/datasheets:
  AMC1311B    TI, table 6-1 (DWV, SOIC-8 wide)
  ISO1042DW   TI, figure 4-1 (SOIC-16 wide)
  UCC12040    TI, table 5-1 (DVE, SOIC-16 wide); pins 6, 7, 8 belong to the primary side, 10, 11, 12 to the isolated side
  TPS1H100A   TI, section 5, version A (HTSSOP-14)
  TPS7B6950   TI, DCY (SOT-223)
  G2RG-2A4    Omron J142: coil 1 and 8, contacts 3-4 and 6-5; holes 1.3 mm, 20 + 5 mm along, 7.5 mm across. Same grid as KiCad's
              G2RL-2A, whose names are used: A1 A2 = 1 8, 13 14 = 3 4, 23 24 = 6 5. Body 29 x 13.5 x 25.7 mm.
  PV-xxA10-2P Eaton 720110: 39.2 +-0.9 mm over the end tabs, two pins 0.8 x 1.2 mm 5.1 mm apart on each, body 10.3 mm.
              The sheet gives no hole: 2.0 mm is ours, it takes the +-0.45 mm on each side.
"""
import os

LIB = "tract"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "lib")
G = 2.54


def font(h=""):
    return f"(effects (font (size 1.27 1.27)){h})"


def symbol(name, prefix, descr, left, right, width=10, datasheet=""):
    """left / right: [(number, name, electrical type) or None for a gap], top to bottom; the first pin sits on the symbol's origin row."""
    rows = max(len(left), len(right))
    top = (rows - 1) // 2 * G + G
    bot = top - (rows + 1) * G
    hw = width * G / 2
    s = [f'\t(symbol "{name}"\n\t\t(exclude_from_sim no) (in_bom yes) (on_board yes)']
    for k, v, x, y, h in (("Reference", prefix, -hw, top + 1.27, " (justify left)"), ("Value", name, -hw, bot - 1.27, " (justify left)"),
                          ("Footprint", "", 0, 0, " hide"), ("Datasheet", datasheet, 0, 0, " hide"), ("Description", descr, 0, 0, " hide")):
        s.append(f'\t\t(property "{k}" "{v}" (at {x:g} {y:g} 0) {font(h)})')
    s.append(f'\t\t(symbol "{name}_0_1" (rectangle (start {-hw:g} {top:g}) (end {hw:g} {bot:g}) (stroke (width 0.254) (type default)) (fill (type background))))')
    s.append(f'\t\t(symbol "{name}_1_1"')
    for side, pins in ((-1, left), (1, right)):
        for i, p in enumerate(pins):
            if p:
                num, nm, typ = p
                y = top - G * (i + 1)
                s.append(f'\t\t\t(pin {typ} line (at {side * (hw + G):g} {y:g} {0 if side < 0 else 180}) (length {G}) (name "{nm}" {font()}) (number "{num}" {font()}))')
    s.append("\t\t)\n\t)")
    return "\n".join(s)


P, I, O, PI, PO, NC = "passive", "input", "output", "power_in", "power_out", "no_connect"
SYMS = [
    symbol("AMC1311", "U", "Isolated amplifier, 0-2 V in, gain 1, 5 kV, SOIC-8 wide",
           [("1", "VDD1", PI), ("2", "IN", I), ("3", "SHTDN", I), ("4", "GND1", PI)], [("8", "VDD2", PI), ("7", "OUTP", O), ("6", "OUTN", O), ("5", "GND2", PI)], 8),
    symbol("ISO1042DW", "U", "Isolated CAN transceiver, 5 kV, SOIC-16 wide",
           [("1", "VCC1", PI), ("3", "TXD", I), ("5", "RXD", O), ("2", "GND1", PI), ("8", "GND1", PI)],
           [("16", "VCC2", PI), ("11", "VCC2", PI), ("13", "CANH", "bidirectional"), ("12", "CANL", "bidirectional"), ("15", "GND2", PI), ("10", "GND2", PI), ("9", "GND2", PI)], 9),
    symbol("UCC12040", "U", "Isolated 5 V to 5 V, 0.5 W DC/DC, 3 kV, SOIC-16 wide",
           [("3", "VINP", PI), ("1", "EN", I), ("4", "SYNC", I), ("5", "SYNC_OK", O), ("2", "GNDP", PI), ("6", "NCP", P), ("7", "NCP", P), ("8", "NCP", P)],
           [("14", "VISO", PO), ("13", "SEL", I), ("15", "GNDS", PI), ("16", "GNDS", PI), ("9", "GNDS", PI), ("10", "NCS", P), ("11", "NCS", P), ("12", "NCS", P)], 9),
    symbol("TPS1H100A", "U", "Protected high-side switch, 40 V, 80 mOhm, current limit set by a resistor, HTSSOP-14",
           [("8", "VS", PI), ("9", "VS", PI), ("10", "VS", PI), ("3", "IN", I), ("12", "DIAG_EN", I)],
           [("5", "OUT", O), ("6", "OUT", P), ("7", "OUT", P), ("13", "CL", P), ("2", "GND", PI), ("15", "EP", P)], 9),
    symbol("BAV99", "D", "Two diodes in series, SOT-23: 1 anode, 2 cathode, 3 the middle", [("3", "KA", P)], [("2", "K", P), ("1", "A", P)], 5),
    symbol("TPS7B6950", "U", "5 V 150 mA regulator, 40 V, SOT-223", [("1", "IN", PI), ("2", "GND", PI)], [("3", "OUT", PO)], 7),
]


def line(x0, y0, x1, y1, layer, w=0.12):
    return f'\t(fp_line (start {x0:g} {y0:g}) (end {x1:g} {y1:g}) (stroke (width {w}) (type solid)) (layer "{layer}"))'


def box(x0, y0, x1, y1, layer, w=0.12):
    return "\n".join((line(x0, y0, x1, y0, layer, w), line(x1, y0, x1, y1, layer, w), line(x1, y1, x0, y1, layer, w), line(x0, y1, x0, y0, layer, w)))


def tht(n, x, y, d, drill, shape="circle"):
    return f'\t(pad "{n}" thru_hole {shape} (at {x:g} {y:g}) (size {d:g} {d:g}) (drill {drill:g}) (layers "*.Cu" "*.Mask"))'


def footprint(name, descr, attr, ref, val, items, model):
    m = f'\t(model "{model}" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))' if model else ""
    return (f'(footprint "{name}"\n\t(version 20240108)\n\t(generator "gen_lib")\n\t(layer "F.Cu")\n\t(descr "{descr}")\n\t(attr {attr})\n'
            f'\t(property "Reference" "REF**" (at {ref[0]:g} {ref[1]:g} 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))\n'
            f'\t(property "Value" "{name}" (at {val[0]:g} {val[1]:g} 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))\n' + "\n".join(items) + f"\n{m}\n)\n")


def fuse_pv():
    it = [tht(n, x, y, 3.2, 2.0) for n, x in ((1, -19.2), (2, 19.2)) for y in (-2.55, 2.55)]
    it += [box(-19.6, -5.15, 19.6, 5.15, "F.Fab", 0.1), box(-21.1, -5.5, 21.1, 5.5, "F.CrtYd", 0.05), line(-16.9, -5.27, 16.9, -5.27, "F.SilkS"), line(-16.9, 5.27, 16.9, 5.27, "F.SilkS")]
    return footprint("Fuse_Eaton_PV-A10-2P", "Eaton Bussmann PV-xxA10-2P, 10 x 38 mm gPV fuse with two pins per end, 1000 V DC, 50 kA", "through_hole", (0, -6.4), (0, 0), it,
                     "${KIPRJMOD}/../lib/tract.3dshapes/Fuse_PV10x38.step")


def g2rg():
    pads = [("A1", 0, 0, "rect"), ("A2", 7.5, 0, "circle"), ("13", 0, 20, "circle"), ("14", 0, 25, "circle"), ("23", 7.5, 20, "circle"), ("24", 7.5, 25, "circle")]
    it = [tht(n, x, y, 2.0, 1.3, s) for n, x, y, s in pads]
    x0, x1, y0, y1 = 3.75 - 6.75, 3.75 + 6.75, -2.1 + 0.05, 26.95
    it += [box(x0, y0, x1, y1, "F.Fab", 0.1), *[line(*p, "F.SilkS") for x, sx in ((x0 - .12, 1), (x1 + .12, -1)) for y, sy in ((y0 - .12, 1), (y1 + .12, -1)) for p in ((x, y, x + 2 * sx, y), (x, y, x, y + 2 * sy))], box(x0 - .25, y0 - .25, x1 + .25, y1 + .25, "F.CrtYd", 0.05)]
    return footprint("Relay_DPST_Omron_G2RG-2A4", "Omron G2RG-2A4: two make contacts, 5 A at 110 V DC with both in series, coil to contacts 8 mm", "through_hole", (3.75, -3.4), (3.75, 10), it,
                     "${KIPRJMOD}/../lib/tract.3dshapes/Relay_G2RG.step")


def hole_m4():
    """M4 screw to the metal box: bare hole; the gap round the 9 mm washer is kept by hardware/gen_pcb.py and checked by spacing.py."""
    it = ['\t(pad "" np_thru_hole circle (at 0 0) (size 4.3 4.3) (drill 4.3) (layers "*.Cu" "*.Mask"))']
    it += ["\n".join(f'\t(fp_circle (center 0 0) (end {r} 0) (stroke (width {w}) (type solid)) (fill none) (layer "{l}"))' for l, w, r in (("F.CrtYd", .05, 4.5), ("B.CrtYd", .05, 4.5), ("F.SilkS", .12, 3.9), ("F.Fab", .1, 4.5)))]
    return footprint("MountingHole_M4_washer9", "M4 screw with a 9 mm washer", "exclude_from_pos_files exclude_from_bom", (0, -5.4), (0, 5.4), it, None)


def main():
    os.makedirs(os.path.join(OUT, LIB + ".pretty"), exist_ok=True)
    with open(os.path.join(OUT, LIB + ".kicad_sym"), "w") as f:
        f.write('(kicad_symbol_lib\n\t(version 20231120)\n\t(generator "gen_lib")\n' + "\n".join(SYMS) + "\n)\n")
    for n, t in {"Fuse_Eaton_PV-A10-2P": fuse_pv(), "Relay_DPST_Omron_G2RG-2A4": g2rg(), "MountingHole_M4_washer9": hole_m4()}.items():
        with open(os.path.join(OUT, LIB + ".pretty", n + ".kicad_mod"), "w") as f:
            f.write(t)


if __name__ == "__main__":
    main()
