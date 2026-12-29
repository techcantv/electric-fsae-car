"""The precharge logic, gate by gate, with the relays and the car's capacitor: does it do the right thing in every case?

    python3 calc/sequence_sim.py [--plot calc/sequence.png]

Every element of the logic sheet is one line below, with its name: comparators U9, filter R61 C50, latches U12, gates U13, inverters U10,
supervisor U11, timer U14. Nothing here knows what the answer should be; the checks at the end of each case do. Step 0.1 ms.
Exit code 1 when a case does not end as it must.
"""
import json
import math
import os
import sys

DT = 1e-4
RATIO, HYST, HIGH, PMIN = 0.940, 0.0145, 1.149, 57.0          # calc/design_calc.py
PULL, DROP = 0.020, 0.012                                    # GV200: closes in 20 ms at most, opens in 12 ms


class Relay:
    def __init__(s, t_on, t_off, nc=False):
        s.t_on, s.t_off, s.nc, s.x, s.closed_coil, s.weld, s.dead = t_on, t_off, nc, 0.0, False, False, False

    def step(s, coil):
        coil = coil and not s.dead
        if coil != s.closed_coil:
            s.x += DT
            if s.x >= (s.t_on if coil else s.t_off):
                s.closed_coil, s.x = coil, 0.0
        else:
            s.x = 0.0
        return (s.closed_coil != s.nc) or s.weld


def run(T, C=20e-3, Rpre=47.0, Rdis=330.0, vpack=100.8, sdc=lambda t: t >= 0.1, v0=0.0, load=lambda t, v, key: 0.0, aux=True, fault=None, kill=None):
    """kill: {name: time} a part or wire that goes dead at that time; fault: names that are wrong from the start."""
    fault, kill = set(fault or ()), dict(kill or {})
    dead = lambda n, t: n in fault or (n in kill and t >= kill[n])
    minus, plus, pre, dis = Relay(PULL, DROP), Relay(PULL, DROP), Relay(.015, .008), Relay(.015, .008, nc=True)
    key = Relay(.015, .008)
    minus.weld, plus.weld, dis.weld = "minus welded" in fault, "plus welded" in fault, "discharge stuck closed" in fault
    v, okf, por_t, clk_t, cnt, run_, plus_, prev_clk = v0, 0.0, 0.0, 0.0, 0.0, False, False, False
    log, ev, okc, pk_peak, i_plus_peak, e_pre, e_dis = [], [], False, 0.0, 0.0, 0.0, 0.0
    last = {}
    for n in range(int(T / DT)):
        t = n * DT
        s = sdc(t)
        five = not dead("5 V of the car", t)
        # what the two isolated channels say (0 when their supply is gone)
        pk = 0.0 if dead("pack sense fuse", t) or not five else vpack
        vh = 0.0 if dead("vehicle sense fuse", t) or not five else (165.0 if dead("vehicle divider open", t) and vpack else v)
        # U9 A, B, C, wired together
        th = RATIO - (HYST if okc else 0.0)
        okc = s and vh >= th * pk and vh <= HIGH * pk and pk >= PMIN
        okf = okf + ((5.0 if okc else 0.1) - okf) * DT / 0.1 if s else 0.0                 # R61 C50
        schmitt = last.get("schmitt", False)
        schmitt = okf > 2.9 if not schmitt else okf > 1.9                                   # U10 A, B
        last["schmitt"] = schmitt
        OKF = schmitt and s
        # U11: 0.3 s after the shutdown circuit; U10 E, F: 10 ms later the clock of U12 A
        por_t = por_t + DT if s else 0.0
        POR = por_t >= 0.3
        clk = por_t >= 0.311
        if not s:
            run_ = plus_ = False; cnt = 0.0
        tout = cnt >= 5.47                                                                  # U14, U10 C
        trip = plus_ and not OKF                                                            # U13 B
        nclr = POR and not trip and not tout                                                # U13 D, U10 D, R69, D9
        if not nclr:
            run_ = False
        elif clk and not prev_clk:
            run_ = aux and not plus.weld and not minus.weld if "aux contacts" not in fault else True       # D = AUX_OK
        prev_clk = clk
        if not run_:
            plus_ = False
        elif OKF:                                                                           # U13 A, U12 B
            plus_ = True
        cnt = cnt + DT if (run_ and not plus_) else 0.0                                     # U13 C, U14
        # coils: all from the shutdown circuit
        cm = minus.step(s and run_ and not dead("minus coil wire", t))
        cp = plus.step(s and plus_ and not dead("plus coil wire", t)) or dead("plus switch shorted", t) and s
        cq = pre.step(s and run_ and not plus_ and not dead("precharge relay coil", t))
        cd = dis.step(s and run_)
        ck = key.step(s and plus_)
        # the capacitor
        i = 0.0
        if cm:
            if cp:
                x = (vpack - v) / 0.035
                i += x; i_plus_peak = max(i_plus_peak, abs(x))
            elif cq and not dead("precharge resistor open", t):
                x = (vpack - v) / Rpre
                i += x; e_pre += x * x * Rpre * DT; pk_peak = max(pk_peak, x)
        if cd and not dead("discharge resistor open", t):
            i -= v / Rdis; e_dis += v * v / Rdis * DT
        i -= load(t, v, ck) + v / 60e3
        v = max(0.0, v + i * DT / C) if abs(i) < 1000 else vpack + (v - vpack) * math.exp(-DT / (0.035 * C))
        now = dict(RUN=run_, PLUS=plus_, minus=cm, plus=cp, pre=cq, dis=cd, key=ck)
        for k, x in now.items():
            if last.get(k) != x:
                ev.append((round(t, 4), k, bool(x), round(v, 1)))
            last[k] = x
        if n % 50 == 0:
            log.append((t, v, *[int(x) for x in now.values()]))
    first = lambda k, val=True: next((e for e in ev if e[1] == k and e[2] == val and e[0] > 0), None)
    return dict(ev=ev, log=log, v=v, first=first, last=last, i_plus=i_plus_peak, i_pre=pk_peak, e_pre=e_pre, e_dis=e_dis)


CASES, bad = [], 0


def case(name, r, ok, text):
    """ok None: a case the board cannot help with; what happens is written down, not judged."""
    global bad
    bad += ok is not None and not ok
    CASES.append(dict(name=name, ok=None if ok is None else bool(ok), result=text))
    print(f"  {'LIMIT' if ok is None else 'ok   ' if ok else 'FAIL '} {name}: {text}")


for C, R in ((5e-3, 100.0), (20e-3, 47.0)):
    r = run(8, C, R, 470 if C < 1e-2 else 330)
    p, m = r["first"]("PLUS"), r["first"]("minus")
    case(f"normal start, {C * 1e3:.0f} mF, {R:.0f} ohm", r, p and p[3] >= 0.9 * 100.8 and r["last"]["plus"] and r["last"]["key"],
         f"minus relay at {m[0] - .1:.2f} s, plus relay ordered at {p[0] - .1:.2f} s with {p[3]} V ({p[3] / 1.008:.1f} %), {r['i_pre']:.2f} A peak, {r['e_pre']:.0f} J in the resistor, step at the plus relay {r['i_plus']:.0f} A")
START = run(8, 20e-3, 47, 330)
r = run(9, 20e-3, 47, 330, sdc=lambda t: .1 <= t < 4.0)
t60 = next(t for t, v, *_ in r["log"] if t > 4 and v < 60)
op = [e for e in r["ev"] if e[0] >= 4.0 and e[1] in ("minus", "plus") and not e[2]]
case("shutdown circuit opens", r, t60 - 4 < 5 and max(e[0] for e in op) - 4 < .05, f"both isolation relays open after {(max(e[0] for e in op) - 4) * 1e3:.0f} ms, under 60 V after {t60 - 4:.2f} s, {r['e_dis']:.0f} J in the discharge resistor")
r = run(12, 20e-3, 47, 330, load=lambda t, v, k: 8.0 if v > 5 else 0)
case("short or heavy load on the vehicle side", r, not r["last"]["RUN"] and not r["first"]("PLUS"), f"plus relay never closes, all off after {r['first']('RUN', False)[0] - .1:.2f} s, {r['e_pre']:.0f} J in the precharge resistor; stays off")
r = run(12, 20e-3, 47, 330, fault=["discharge stuck closed"])
case("discharge relay stuck closed", r, not r["first"]("PLUS") and not r["last"]["RUN"], f"stops at {max(l[1] for l in r['log']):.1f} V, off after {r['first']('RUN', False)[0] - .1:.2f} s")
r = run(12, 20e-3, 47, 330, fault=["plus welded"])
case("plus relay welded, auxiliary contacts wired", r, not r["first"]("RUN") and r["i_plus"] < 1, "minus relay never closes: no inrush")
r = run(12, 20e-3, 47, 330, fault=["plus welded", "aux contacts"])
case("plus relay welded, relays WITHOUT auxiliary contacts (JP1 closed)", r, None, f"NOT found: {r['i_plus']:.0f} A inrush through the minus relay (35 mohm loop taken)")
r = run(12, 20e-3, 47, 330, fault=["minus welded"])
case("minus relay welded, auxiliary contacts wired", r, not r["first"]("RUN"), "nothing starts")
for f in ("pack sense fuse", "vehicle sense fuse", "vehicle divider open", "5 V of the car"):
    r = run(12, 20e-3, 47, 330, fault=[f])
    case(f"{f} (blown, open or missing) at the start", r, not r["first"]("PLUS") and not r["last"]["RUN"], f"plus relay never closes, off after {r['first']('RUN', False)[0] - .1:.2f} s")
    r = run(12, 20e-3, 47, 330, kill={f: 7.0})
    x = r["first"]("RUN", False)
    case(f"{f} while driving", r, x and x[0] - 7 < .25, f"all relays off {(x[0] - 7) * 1e3:.0f} ms later, stays off")
drive = lambda t, v, k: 200.0 if t > 5 and k and v > 40 else 0.0
r = run(12, 20e-3, 47, 330, load=drive, kill={"plus coil wire": 7.0})
x = r["first"]("RUN", False)
case("plus relay's coil wire breaks at 200 A", r, x and x[0] - 7 < .3, f"voltage falls, all off {(x[0] - 7) * 1e3:.0f} ms later")
for name, amps in (("only the lights (12 mA) drawing", 0.012), ("the Sevcon's key input drawing 1 A", 1.0)):
    r = run(20, 20e-3, 47, 330, load=lambda t, v, k: amps if v > 5 and (k or amps < .1) else 0, kill={"plus coil wire": 0.0})
    x, p = r["first"]("RUN", False), r["first"]("PLUS")
    case(f"plus relay's coil wire off from the start, {name}", r, x and x[0] - p[0] < 8, f"K1 lets go when the plus relay is ordered, the voltage sinks, all off {x[0] - p[0]:.2f} s later")
r = run(12, 20e-3, 47, 330, load=drive, kill={"minus coil wire": 7.0})
x = r["first"]("RUN", False)
case("minus relay's coil wire breaks at 200 A", r, x and x[0] - 7 < .3, f"off {(x[0] - 7) * 1e3:.0f} ms later")
r = run(12, 20e-3, 47, 330, fault=["plus switch shorted"])
case("switch U16 shorted (closes the plus relay with the shutdown circuit)", r, None, f"NOT prevented: {r['i_plus']:.0f} A inrush; the relays still open with the shutdown circuit")
for gap in (0.005, 0.05, 0.4):
    r = run(12, 20e-3, 47, 330, sdc=lambda t: t >= .1 and not 7 <= t < 7 + gap)
    pl = [e for e in r["ev"] if e[1] == "plus" and e[2]]
    case(f"shutdown circuit blinks for {gap * 1e3:.0f} ms", r, r["last"]["plus"] and r["i_plus"] < 400, f"restarts by itself, plus relay closes again at {pl[-1][0] - 7:.2f} s, step {r['i_plus']:.0f} A")
r = run(12, 20e-3, 47, 330, v0=100.8)
case("start with the capacitors still full", r, r["last"]["plus"], f"plus relay {r['first']('PLUS')[0] - .1:.2f} s after the shutdown circuit, step {r['i_plus']:.0f} A")
r = run(9, 20e-3, 47, 330, v0=125.0, load=lambda t, v, k: -v / 330 if t < 3 else 0.02 * v)
case("motor still turning, vehicle side above the pack", r, r["last"]["plus"], f"plus relay ordered at {r['first']('PLUS')[0] - .1:.2f} s with {r['first']('PLUS')[3]} V" if r["first"]("PLUS") else "waits")
here = os.path.dirname(os.path.abspath(__file__))
json.dump(CASES, open(os.path.join(here, "sequence_sim.json"), "w"), indent=1)
if "--plot" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    r = run(12, 20e-3, 47, 330, sdc=lambda t: .1 <= t < 6.0)
    L = r["log"]; t = [l[0] for l in L]
    fig, (a, b) = plt.subplots(2, 1, sharex=True, figsize=(10, 6), height_ratios=(3, 2))
    a.plot(t, [l[1] for l in L], color="#b5401f", lw=2); a.axhline(100.8, color="#888", lw=1, ls=":"); a.axhline(60, color="#888", lw=1, ls=":")
    a.set_ylabel("vehicle side, V"); a.set_title("Start and shutdown with 20 mF, 47 ohm precharge, 330 ohm discharge (simulated)", loc="left"); a.text(11.9, 61.5, "60 V", ha="right"); a.text(11.9, 102, "pack 100.8 V", ha="right"); a.set_ylim(0, 112)
    for k, (i, name) in enumerate(((3 + 1, "minus relay"), (5 + 1, "precharge K1"), (4 + 1, "plus relay"), (6 + 1, "discharge K2"), (7 + 1, "key K3"))):
        i -= 0
        b.fill_between(t, 4 - k, [4 - k + .7 * l[i] for l in L], step="pre", color="#2f6f9f"); b.text(-.15, 4.2 - k, name, ha="right")
    b.set_yticks([]); b.set_xlabel("time, s"); b.set_xlim(0, 12)
    for x in (a, b):
        x.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(sys.argv[sys.argv.index("--plot") + 1], dpi=130)
print(f"{len(CASES)} cases, {bad} wrong, {sum(c['ok'] is None for c in CASES)} the board cannot prevent")
sys.exit(1 if bad else 0)
