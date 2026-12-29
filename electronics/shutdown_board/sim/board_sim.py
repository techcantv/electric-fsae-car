"""The whole board in ngspice, made from the real KiCad netlist: every resistor, capacitor, diode and chip pin is where the schematic puts it.

    python3 sim/board_sim.py [case ...]        # all cases without arguments; writes docs/SIMULATION.md and sim/out/

Chips are simple behaviour models (switch thresholds, output levels tied to their own supply pin), so this proves wiring and logic, timing by
RC values and the reaction to single faults. It does not prove electromagnetic behaviour or tolerances (calc/thresholds.py does those).
NGSPICE: environment variable, else `ngspice` on the path. XSPICE code models are needed (they come with ngspice).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
SCH = os.path.join(ROOT, "hardware", "fsae_ev_shutdown_board", "fsae_ev_shutdown_board.kicad_sch")
NG = os.environ.get("NGSPICE") or shutil.which("ngspice") or "ngspice"
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)


def netlist():
    f = os.path.join(OUT, "netlist.xml")
    subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "-o", f, SCH], check=True, capture_output=True)
    r = ET.parse(f).getroot()
    comps = {c.get("ref"): c.findtext("value") for c in r.iter("comp")}
    pins = {}
    for n in r.iter("net"):
        name = re.sub(r"[^A-Za-z0-9]", "_", n.get("name").lstrip("/").replace("+", "p"))
        name = "0" if name == "GND" else name.lower()
        for q in n.iter("node"):
            pins.setdefault(q.get("ref"), {})[q.get("pin")] = name
    return comps, pins


def num(v):
    m = re.match(r"([\d.]+)\s*(k|M|m|uF|nF|pF)?", v)
    return float(m[1]) * {"k": 1e3, "M": 1e6, "uF": 1e-6, "nF": 1e-9, "pF": 1e-12, None: 1}[m[2]]


MODELS = """
.model bav d(is=1e-13 n=1.7 rs=2 cjo=2p)
.model scho d(is=1e-7 n=1.05 rs=5 cjo=10p)
.model z56 d(is=1e-13 bv=5.6 ibv=60m rs=2)
.model z62 d(is=1e-13 bv=6.2 ibv=5m rs=10)
.model z12 d(is=1e-13 bv=12 ibv=5m rs=20)
.model tvs d(is=1e-12 bv=27 ibv=1m rs=0.3)
.model led d(is=1e-20 n=2.3 rs=10)
.model od sw(vt=0 vh=0.0003 ron=30 roff=2G)
.model nud sw(vt=1.8 vh=0.1 ron=1 roff=20Meg)
.model z34 d(is=1e-13 bv=34 ibv=10m rs=2)
.model rel sw(vt=20m vh=8m ron=0.05 roff=1G)
.model npn npn(bf=150)
.model pnp pnp(bf=150)
.model adc adc_bridge(in_low=0.45 in_high=0.55 rise_delay=1u fall_delay=1u)
.model dac dac_bridge(out_low=0 out_high=1 t_rise=2u t_fall=2u)
.model dff d_dff(clk_delay=1u set_delay=1u reset_delay=1u ic=0 rise_delay=1u fall_delay=1u)
.model dinv d_inverter(rise_delay=1u fall_delay=1u)
.model dbuf d_buffer(rise_delay=1u fall_delay=1u)
"""


def deck(comps, pins, world, stop, faults=()):
    """faults: ('open', ref) leave the part out | ('stuck_low'/'stuck_high'/'dead', ref) chips | ('weld', Kn) | ('short', net, net, ohm)."""
    L = ["* shutdown board from the KiCad netlist", MODELS]
    fd = {}
    for f in faults:
        if f[0] == "short":
            L.append(f"Rfault{len(L)} {f[1]} {f[2]} {f[3]}")
        else:
            fd[f[1]] = f[0]
    n = 0

    def out(node, expr, vcc, r=60):
        nonlocal n
        n += 1
        L.append(f"Bo{n} xo{n} 0 V = {expr}")
        L.append(f"Ro{n} xo{n} {node} {r}")

    def comparator(p, m, o, vcc, ref, k):
        mode = fd.get(f"{ref}.{k}") or fd.get(ref)
        if mode in ("dead", "stuck_high"):
            return
        if mode == "stuck_low":
            L.append(f"R{ref}_{k}s {o} 0 30")
            return
        L.append(f"S{ref}_{k} {o} 0 {m} {p} od")            # conducts when - is above +

    for ref, val in sorted(comps.items()):
        q = pins.get(ref, {})
        if fd.get(ref) == "open" or not q:
            continue
        t = re.match(r"[A-Z]+", ref)[0]
        if t == "R":
            L.append(f"{ref} {q['1']} {q['2']} {num(val)}")
        elif t == "C":
            L.append(f"{ref} {q['1']} {q['2']} {num(val)}")
        elif t == "F":
            L.append(f"R{ref} {q['1']} {q['2']} 0.03")
        elif t == "D":
            if val == "BAV199":
                L += [f"{ref}a {q['1']} {q['3']} bav", f"{ref}b {q['3']} {q['2']} bav"]
            elif val == "BAT54C":
                L += [f"{ref}a {q['1']} {q['3']} scho", f"{ref}b {q['2']} {q['3']} scho"]
            elif val == "BAT54A":
                L += [f"{ref}a {q['3']} {q['1']} scho", f"{ref}b {q['3']} {q['2']} scho"]
            elif val == "BAT54":
                L.append(f"{ref} {q['1']} {q['3']} scho")
            elif val == "SMCJ24CA":
                L += [f"{ref}a x{ref} {q['1']} tvs", f"{ref}b x{ref} {q['2']} tvs"]
            else:
                L.append(f"{ref} {q['2']} {q['1']} {({'5.6V 1.5W': 'z56', '12V': 'z12', '6.2V': 'z62', 'green': 'led'})[val]}")
        elif t == "K":
            L += [f"L{ref} {q['A1']} x{ref} 0.6", f"R{ref} x{ref} y{ref} 360", f"V{ref} y{ref} {q['A2']} 0", f"B{ref} c{ref} 0 V = i(V{ref})", f"R{ref}c c{ref} 0 1k"]
            L.append(f"R{ref}w {q['13']} {q['14']} 0.05" if fd.get(ref) == "weld" else f"S{ref} {q['13']} {q['14']} c{ref} 0 rel")
        elif t == "Q":
            if val == "SZNUD3124":
                if fd.get(ref) == "driver_on":
                    L.append(f"R{ref}s {q['3']} 0 1")
                else:
                    L += [f"R{ref}g {q['1']} g{ref} 10k", f"R{ref}p g{ref} 0 100k", f"S{ref} {q['3']} {q['2']} g{ref} 0 nud", f"D{ref} 0 {q['3']} z34"]
            elif val == "FDD5614P":
                L += [f"R{ref} {q['2']} {q['3']} 0.1", f"R{ref}g {q['1']} {q['3']} 10Meg"]
            else:
                L.append(f"{ref} {q['3']} {q['1']} {q['2']} {'npn' if '3904' in val else 'pnp'}")
        elif t == "U":
            mode = fd.get(ref)
            if val == "NCV4264-2C":
                if mode == "dead":
                    L.append(f"R{ref}d {q['3']} 0 200")
                elif mode == "through":
                    L.append(f"R{ref}d {q['1']} {q['3']} 1")
                else:
                    L += [f"B{ref} x{ref} 0 V = max(0, min(5, v({q['1']}) - 0.3))", f"R{ref}o x{ref} {q['3']} 0.5", f"R{ref}i {q['1']} 0 30k"]
            elif val == "TLE4250-2G":
                L += [f"B{ref} x{ref} 0 V = max(0, min(v({q['1']}), v({q['3']}) - 0.2))", f"R{ref}o x{ref} {q['4']} 0.5", f"R{ref}a {q['1']} 0 1Meg"]
            elif val == "MAX809L":
                v = q["3"]
                L += [f"B{ref} x{ref} 0 V = v({v}) > 4.63 ? 5 : 0", f"R{ref}t x{ref} t{ref} 1Meg", f"C{ref} t{ref} 0 0.35u", f"D{ref} t{ref} x{ref} scho"]
                out(q["2"], f"v(t{ref}) > 2.5 ? v({v}) : 0", v)
            elif val == "TLV9024":
                for k, (p, m, o) in {1: ("4", "2", "16"), 2: ("6", "5", "15"), 4: ("11", "9", "13"), 3: ("8", "7", "14")}.items():
                    comparator(q[p], q[m], q[o], q["1"], ref, k)
            elif val == "TLV9022":
                for k, (p, m, o) in {1: ("3", "2", "1"), 2: ("5", "6", "7")}.items():
                    comparator(q[p], q[m], q[o], q["8"], ref, k)
            elif val == "MCP6002":
                for k, (p, m, o) in {1: ("3", "2", "1"), 2: ("5", "6", "7")}.items():
                    L += [f"B{ref}{k} x{ref}{k} 0 V = max(0, min(v({q['8']}), v({q[p]})))", f"R{ref}{k} x{ref}{k} {q[o]} 50"]
                    assert q[m] == q[o]
            elif val in ("74HC02", "74HC00", "74HC10"):
                vcc = q["14"]
                gates = {"74HC02": [("1", "2", "3"), ("4", "5", "6"), ("10", "8", "9"), ("13", "11", "12")], "74HC00": [("3", "1", "2"), ("6", "4", "5"), ("8", "9", "10"), ("11", "12", "13")],
                         "74HC10": [("12", "1", "2", "13"), ("6", "3", "4", "5"), ("8", "9", "10", "11")]}[val]
                for o, *ins in gates:
                    if o not in q or q[o].startswith("unconnected"):
                        continue
                    hi = [f"v({q[i]}) > 0.5*v({vcc})" for i in ins]
                    lo = [f"v({q[i]}) <= 0.5*v({vcc})" for i in ins]
                    e = f"({' && '.join(lo)}) ? v({vcc}) : 0" if val == "74HC02" else f"({' || '.join(lo)}) ? v({vcc}) : 0"
                    assert hi
                    out(q[o], {"stuck_high": f"v({vcc})", "stuck_low": "0"}.get(mode, e), vcc)
            elif val == "74HC1G14":
                v = q["5"]
                L += [f"B{ref} x{ref} 0 V = v({q['2']}) > (v(y{ref}) > 0.5*v({v}) ? 0.53 : 0.33)*v({v}) ? 0 : v({v})", f"R{ref}y x{ref} y{ref} 1k", f"C{ref}y y{ref} 0 1n"]
                out(q["4"], f"v(y{ref})", v)
            elif val == "74HC74":
                v = q["14"]
                for k, (r_, d_, c_, s_, o, on) in {1: ("1", "2", "3", "4", "5", "6"), 2: ("13", "12", "11", "10", "9", "8")}.items():
                    if q[o].startswith("unconnected") and q[on].startswith("unconnected"):
                        continue
                    m = f"{ref}_{k}".lower()
                    for z, pin in (("d", d_), ("c", c_), ("s", s_), ("r", r_)):
                        L.append(f"Bin{m}{z} n{m}{z} 0 V = v({v}) > 1 ? v({q[pin]})/v({v}) : 0")
                    L.append(f"A{m}a [n{m}d n{m}c n{m}s n{m}r] [d{m}d d{m}c d{m}s d{m}r] adc")
                    L += [f"A{m}i1 d{m}s d{m}sp dinv", f"A{m}i2 d{m}r d{m}rp dinv", f"A{m}f d{m}d d{m}c d{m}sp d{m}rp d{m}q d{m}qn dff", f"A{m}o [d{m}q d{m}qn] [a{m}q a{m}qn] dac"]
                    st = fd.get(f"{ref}.{k}")
                    for pin, a in ((o, "q"), (on, "qn")):
                        if not q[pin].startswith("unconnected"):
                            e = f"v(a{m}{a})*v({v})"
                            out(q[pin], {"stuck_high": f"v({v})", "stuck_low": "0"}.get(st, e), v)
            elif val == "74HC4060":
                v = q["16"]
                out(q["10"], f"v({q['11']}) > 0.5*v({v}) || v({q['12']}) > 0.5*v({v}) ? 0 : v({v})", v, 130)
                out(q["9"], f"v({q['10']}) > 0.5*v({v}) ? 0 : v({v})", v, 130)
                L += [f"D{ref}u {q['11']} {v} bav", f"D{ref}l 0 {q['11']} bav", f"C{ref} {q['10']} 0 100p", f"C{ref}b {q['9']} 0 100p"]
                L += [f"B{ref}k k{ref} 0 V = v({v}) > 1 ? v({q['10']})/v({v}) : 0", f"B{ref}m m{ref} 0 V = v({q['12']}) > 0.5*v({v}) ? 1 : 0",
                      f"A{ref}a [k{ref} m{ref}] [c0 mr] adc", f"A{ref}z lo0 pd"]
                L.append(".model pd d_pulldown")
                for i in range(1, 11):                       # stage i toggles on the falling edge of the one before; KiCad names Q4..Q10 = stages 4..10
                    L += [f"A{ref}n{i} c{i - 1} cn{i - 1} dinv", f"A{ref}f{i} cq{i} cn{i - 1} lo0 mr c{i} cq{i} dff"]
                for pin, i in (("7", 4), ("13", 9), ("15", 10)):
                    L.append(f"A{ref}o{i} [c{i}] [ac{i}] dac")
                    out(q[pin], f"v(ac{i})*v({v})", v)
            elif val == "BTS5200-4EKA":
                for i, o in (("7", "1"), ("6", "2"), ("8", "14"), ("9", "13")):
                    out(q[o], f"v({q[i]}) > 2 ? max(0, v({q['15']})) : 0", q["15"], 0.3)
                    L.append(f"R{ref}{i} {q[i]} 0 100k")
            elif val == "74HCS244":
                v = q["20"]
                for a, y in (("2", "18"), ("4", "16"), ("6", "14"), ("8", "12"), ("17", "3"), ("15", "5"), ("13", "7"), ("11", "9")):
                    out(q[y], f"v({q[a]}) > 0.5*v({v}) ? v({v}) : 0", v)
            else:
                raise SystemExit(f"no model for {ref} {val}")
    return "\n".join(L + world + [f".tran 0.5m {stop} 0 0.5m uic", ".options reltol=0.005 abstol=1e-9 vntol=1e-5 gmin=1e-11 method=gear itl4=60", ".end"])


def pwl(*p):
    """(t, v) steps with 1 ms edges."""
    s, last = [], None
    for t, v in p:
        if last is not None:
            s.append(f"{t} {last}")
        s.append(f"{t + (0.001 if last is not None else 0)} {v}")
        last = v
    return "PWL(" + " ".join(s) + ")"


def world(brake1=((0, 0),), brake2=((0, 0),), amps=((0, 0),), bms=((0, 0), (0.8, 1)), imd=((0, 0), (1.5, 1)), button=((0, 0), (6.0, 1), (6.3, 0)), v12=((0, 0), (0.01, 12.6)),
          cut=()):
    """The car: sensors, Orion BMS, IMD, reset button, the shutdown circuit wired in the order of the rules, lamps, relay coils (42 ohm)."""
    c = set(cut)
    w = [".model butt sw(vt=0.5 vh=0.1 ron=0.1 roff=1G)", "Vbat p12v_in 0 " + pwl(*v12), "Vbt nbt 0 " + pwl(*button), "Sbt rst_12v rst_in nbt 0 butt"]
    for i, b in ((1, brake1), (2, brake2)):
        w += [f"Vb{i} nb{i} 0 " + pwl(*b), f"Bs{i} xs{i} 0 V = v(vs_p{i})*(0.1 + 0.8*v(nb{i})/206.843)"]
        if f"p{i}" not in c:
            w.append(f"Rs{i} xs{i} sig_p{i} 250")
    w += ["Vam nam 0 " + pwl(*amps)]
    for ch, s in (("ia", 0.0267), ("ib", 0.004)):
        w += [f"Bl{ch} xl{ch} 0 V = v(vs_i)*min(0.95, max(0.05, 0.5 + {s}/5*v(nam)))", f"Rl{ch}f xl{ch} yl{ch} 1k", f"Cl{ch} yl{ch} 0 2.27u", f"El{ch} zl{ch} 0 yl{ch} 0 1"]
        if ch not in c:
            w.append(f"Rl{ch} zl{ch} sig_{ch} 250")
    w += ["Vbms nbms 0 " + pwl(*bms), "Sbms xbms 0 nbms 0 butt"] + ([] if "bms" in c else ["Rbms xbms bms_ok_in 2.2k"])
    w += ["Vimd nimd 0 " + pwl(*imd), "Bimd ximd 0 V = v(nimd) > 0.5 ? max(0, v(p12v_in) - 1) : 0"] + ([] if "imd" in c else ["Rimd ximd imd_ok_in 1.0k"])
    w += ["Rw0 p12v_in bspd_1 0.02", "Rw1 bspd_2 imd_1 0.02", "Rw2 sdc1 sdc2 0.05", "Rw3 bms_2 sdc3_in 0.03", "Rw4 sdc3_in sdc4_in 0.03", "Rw5 sdc4_in sdc5_in 0.03", "Rcoils sdc5_in 0 42"]
    w += [f"Rlamp{n} lamp_{n} 0 60" for n in ("green", "red", "bms", "imd")] + ["Rck check_out 0 100k"]
    w += [f"Rv{n} {n} 0 133k" for n in ("bspd_ok", "imd_ok", "bms_ok", "sdc1_out", "sdc2_out", "sdc3_out", "sdc4_out", "sdc5_out", "rst_sense")] + [f"Rv{n} {n} 0 250k" for n in ("bp1", "bp2")] + ["Rvref bp_ref 0 71k"]
    return w


SIG = ["sdc5_in", "lamp_green", "lamp_red", "lamp_bms", "lamp_imd", "check_out", "timer_a", "timer_b", "ok_m", "ok_i", "range_n", "run_ba", "run_bb", "run_i", "run_m", "p5vb", "rst_in", "bspd_ok", "imd_ok", "bms_ok",
       "bspd_mid", "imd_mid", "bms_mid", "trip_a_n", "trip_b_n", "flash", "bp1", "bp_ref", "sdc1_out", "sdc4_out"]


def run(name, faults=(), stop=9.0, **kw):
    comps, pins = NET
    txt = deck(comps, pins, world(**kw), stop, faults)
    dat = os.path.join(OUT, name + ".dat")
    ctl = f".control\nset wr_singlescale\nset wr_vecnames\nrun\nwrdata {dat} {' '.join(f'v({s})' for s in SIG)}\n.endc\n"
    f = os.path.join(OUT, name + ".cir")
    open(f, "w").write(txt.replace("\n.end", "\n" + ctl + ".end"))
    if os.path.exists(dat):
        os.remove(dat)
    r = subprocess.run([NG, "-b", f], capture_output=True, text=True, timeout=900, cwd=tempfile.gettempdir(), env=os.environ | {"OMP_NUM_THREADS": "1"})
    if not os.path.exists(dat):
        raise SystemExit(f"{name}: ngspice failed\n" + (r.stdout + r.stderr)[-2500:])
    rows = [list(map(float, q.split())) for q in open(dat).read().splitlines()[1:]]
    t = [q[0] for q in rows]
    if t[-1] < stop - 0.01:
        raise SystemExit(f"{name}: stopped at {t[-1]} s\n" + (r.stdout + r.stderr)[-1500:])
    return Trace(t, {s: [q[i + 1] for q in rows] for i, s in enumerate(SIG)})


class Trace:
    def __init__(self, t, v):
        self.t, self.v = t, v

    def at(self, s, t):
        import bisect
        return self.v[s][min(bisect.bisect(self.t, t), len(self.t) - 1)]

    def on(self, s, t, lim=6.0):
        return self.at(s, t) > lim

    def cross(self, s, lim, t0, up=False):
        for i in range(1, len(self.t)):
            if self.t[i] > t0 and ((self.v[s][i - 1] < lim <= self.v[s][i]) if up else (self.v[s][i - 1] >= lim > self.v[s][i])):
                return self.t[i]
        return None

    def ever(self, s, t0, t1, lim=6.0):
        return any(t0 <= t <= t1 and v > lim for t, v in zip(self.t, self.v[s]))


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    NET = netlist()
    import cases
    cases.main(sys.argv[1:], run, ThreadPoolExecutor)
