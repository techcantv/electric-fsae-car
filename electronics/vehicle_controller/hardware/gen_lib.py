"""Project symbols (hardware/lib/vcu.kicad_sym): parts KiCad's libraries lack. Pin tables read from the makers' datasheets
in docs/datasheets (not from third-party symbols):
  BTS7040-2EPA   Infineon Rev. 2.00, table 2 (1 GND, 2 IN0, 3 DEN, 4 IS, 5 DSEL, 6 IN1, 8-10 OUT1, 12-14 OUT0, EP VS)
  LMR14030-Q1    TI SNVSAG3B, table 4-1, SO-8 column (1 BOOT 2 VIN 3 EN 4 RT 5 FB 6 SS 7 GND 8 SW, pad GND)
  TPS7B6950 DBV  TI SLVSCJ8B, pin functions, SOT-23 column (1 IN, 2 NC, 3 and 4 GND, 5 OUT)
  TCAN1042V D    TI SLLSES9D, table 6-1 (1 TXD 2 GND 3 VCC 4 RXD 5 VIO 6 CANL 7 CANH 8 STB)
  TLV9001 DBV    TI TLV900x, SOT-23-5 DBV (1 OUT 2 V- 3 IN+ 4 IN- 5 V+)
"""
import os

G = 2.54
HERE = os.path.dirname(os.path.abspath(__file__))
P, I, O, B, PI, PO, NC = "passive", "input", "output", "bidirectional", "power_in", "power_out", "no_connect"


def font(h=""):
    return f"(effects (font (size 1.27 1.27)){h})"


def symbol(name, prefix, descr, left, right, width=8, sheet="", stacked=()):
    """left / right: [(number, name, type) or None for a gap]; stacked: (number, name, type, over) hidden pins on another."""
    top = (max(len(left), len(right)) - 1) // 2 * G + G
    bot = top - (max(len(left), len(right)) + 1) * G
    hw = width * G / 2
    s = [f'\t(symbol "{name}"\n\t\t(exclude_from_sim no) (in_bom yes) (on_board yes)']
    for k, v, x, y, h in (("Reference", prefix, -hw, top + 1.27, " (justify left)"), ("Value", name, -hw, bot - 1.27, " (justify left)"),
                          ("Footprint", "", 0, 0, " hide"), ("Datasheet", sheet, 0, 0, " hide"), ("Description", descr, 0, 0, " hide")):
        s.append(f'\t\t(property "{k}" "{v}" (at {x:g} {y:g} 0) {font(h)})')
    s.append(f'\t\t(symbol "{name}_0_1" (rectangle (start {-hw:g} {top:g}) (end {hw:g} {bot:g}) (stroke (width 0.254) (type default)) (fill (type background))))')
    s.append(f'\t\t(symbol "{name}_1_1"')
    at = {}
    for side, pins in ((-1, left), (1, right)):
        for i, p in enumerate(pins):
            if p:
                at[p[0]] = (side * (hw + G), top - G * (i + 1), 0 if side < 0 else 180)
                s.append(pin(*p, *at[p[0]]))
    for num, nm, typ, over in stacked:
        s.append(pin(num, nm, typ, *at[over], hide=" hide"))
    s.append("\t\t)\n\t)")
    return "\n".join(s)


def pin(num, nm, typ, x, y, a, hide=""):
    return f'\t\t\t(pin {typ} line (at {x:g} {y:g} {a}) (length {G}){hide} (name "{nm}" {font()}) (number "{num}" {font()}))'


SYMS = [
    symbol("BTS7040-2EPA", "U", "Two channel smart high-side switch, 2 x 40 mOhm, 3.5 A, PG-TSDSO-14-22",
           [("2", "IN0", I), ("6", "IN1", I), None, ("3", "DEN", I), ("5", "DSEL", I), ("4", "IS", O), None, ("1", "GND", PI)],
           [("15", "VS", PI), None, ("12", "OUT0", P), None, ("8", "OUT1", P), None, ("7", "NC", NC), ("11", "NC", NC)], 8,
           "https://www.infineon.com/BTS7040-2EPA", (("13", "OUT0", P, "12"), ("14", "OUT0", P, "12"), ("9", "OUT1", P, "8"), ("10", "OUT1", P, "8"))),
    symbol("LMR14030", "U", "40 V 3.5 A step-down converter, FB = 0.75 V, SO-8 with pad",
           [("2", "VIN", PI), ("3", "EN", I), None, ("4", "RT", P), ("6", "SS", P)],
           [("1", "BOOT", P), ("8", "SW", PO), None, ("5", "FB", I), ("7", "GND", PI), ("9", "EP", PI)], 8, "https://www.ti.com/lit/ds/symlink/lmr14030-q1.pdf"),
    symbol("TPS7B6950DBV", "U", "40 V 150 mA 5 V low-dropout regulator, SOT-23-5", [("1", "IN", PI), None, ("3", "GND", PI)], [("5", "OUT", PO), None, ("2", "NC", NC)], 7,
           "https://www.ti.com/lit/ds/symlink/tps7b69-q1.pdf", (("4", "GND", PI, "3"),)),
    symbol("TCAN1042V", "U", "CAN FD transceiver, 3.3 V logic side, SOIC-8",
           [("1", "TXD", I), ("4", "RXD", O), ("8", "STB", I), None, ("5", "VIO", PI)], [("7", "CANH", B), ("6", "CANL", B), None, ("3", "VCC", PI), ("2", "GND", PI)], 8,
           "https://www.ti.com/lit/ds/symlink/tcan1042v-q1.pdf"),
    symbol("TLV9001DBV", "U", "Rail-to-rail operational amplifier, SOT-23-5", [("3", "IN+", I), ("4", "IN-", I), None, ("2", "V-", PI)], [("5", "V+", PI), None, ("1", "OUT", O)], 7,
           "https://www.ti.com/lit/ds/symlink/tlv9001.pdf"),
]


def main():
    os.makedirs(os.path.join(HERE, "lib"), exist_ok=True)
    text = '(kicad_symbol_lib\n\t(version 20231120)\n\t(generator "gen_lib")\n' + "\n".join(SYMS) + "\n)\n"
    path = os.path.join(HERE, "lib", "vcu.kicad_sym")
    if not os.path.exists(path) or open(path).read() != text:
        open(path, "w").write(text)


if __name__ == "__main__":
    main()
