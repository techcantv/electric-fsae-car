"""The cases for board_sim.py: normal behaviour first, then one fault at a time. Every case has checks; a failed check ends in FAIL."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
B60 = ((0, 0), (10.5, 60), (12.0, 0))                                      # brake pressed for 1.5 s, 60 bar
B60L = ((0, 0), (10.5, 60))
A100 = ((0, 0), (10.0, 100))
N = {}


def base(**kw):
    """Healthy car, reset at 6.3 s, then braking with current from 10.5 s."""
    return dict(brake1=B60, brake2=B60, amps=A100, stop=12.5) | kw


def armed(r, t=9.5):
    return r.on("sdc5_in", t)


def opened(r, t0=10.5):
    return r.cross("sdc5_in", 6, t0)


CASES = []


def case(group, title, check, faults=(), **kw):
    CASES.append((group, title, check, faults, kw))


def ms(t, t0):
    return "never" if t is None else f"{t - t0:.3f} s"


# ------------------------------------------------------------------------------------------------ normal behaviour
def start_up(r):
    d = r.cross("check_out", 6, 1.0)
    f0, n = r.cross("lamp_bms", 6, 0.8), sum(1 for i in range(1, len(r.t)) if r.v["lamp_red"][i - 1] < 6 <= r.v["lamp_red"][i] and r.t[i] > d + .05)
    ok = r.on("lamp_green", .3) and r.on("lamp_red", .3) and r.on("lamp_bms", .3) and r.on("lamp_imd", .3) and 2 <= d <= 6 and not armed(r, 5.9) and armed(r, 6.6) and n == 0 and r.on("lamp_green", 9) \
        and not r.on("lamp_red", 9) and not r.on("lamp_bms", 9) and not r.on("lamp_imd", 9) and f0
    return ok, f"all four lamps on from the start until {d:.2f} s, red never flashes, circuit open until the button is let go (6.30 s), then closed; green on"


case("Normal", "Switch on, healthy after 0.8 s (BMS) and 1.5 s (IMD), reset", start_up, stop=9.5)
case("Normal", "Braking with 60 bar and 100 A", lambda r: ((lambda t: (t is not None and .40 <= t - 10.5 <= .48 and not armed(r, 12.4), f"opens after {ms(t, 10.5)}, stays open; BSPD ok line low: {not r.on('bspd_ok', 12.4, 2.5)}"))(opened(r))),
     **base())
case("Normal", "Braking with 60 bar for 0.35 s only, 100 A", lambda r: (armed(r, 12.4), "stays closed"), **base(brake1=((0, 0), (10.5, 60), (10.85, 0)), brake2=((0, 0), (10.5, 60), (10.85, 0))))
case("Normal", "Braking with 60 bar at 40 A", lambda r: (armed(r, 12.4), "stays closed"), **base(amps=((0, 0), (10.0, 40))))
case("Normal", "Light braking, 20 bar, 100 A", lambda r: (armed(r, 12.4), "stays closed"), **base(brake1=((0, 0), (10.5, 20)), brake2=((0, 0), (10.5, 20))))
case("Normal", "400 A without brakes (LEM output 1 saturated)", lambda r: (armed(r, 12.4), "stays closed, saturation is not taken for a wire fault"), **base(brake1=((0, 0),), brake2=((0, 0),), amps=((0, 0), (10.0, 400))))
case("Normal", "Front brake circuit only, 60 bar, 100 A", lambda r: ((lambda t: (t is not None, f"opens after {ms(t, 10.5)}"))(opened(r))), **base(brake2=((0, 0),)))
case("Normal", "BSPD trip, brakes released, then the button", lambda r: (not armed(r, 13.9) and armed(r, 14.6), "stays open until the button, then closes"),
     brake1=B60, brake2=B60, amps=((0, 0), (10.0, 100), (12.2, 0)), button=((0, 0), (6.0, 1), (6.3, 0), (14.0, 1), (14.3, 0)), stop=15)
case("Normal", "Button pressed while brakes and current are still there", lambda r: (not armed(r, 13.5), "stays open"),
     brake1=B60L, brake2=B60L, amps=A100, button=((0, 0), (6.0, 1), (6.3, 0), (12.5, 1), (12.8, 0)), stop=13.6)


def bms_fault(r):
    t = r.cross("sdc5_in", 6, 11)
    e = [r.t[i] for i in range(1, len(r.t)) if r.v["lamp_red"][i - 1] < 6 <= r.v["lamp_red"][i] and r.t[i] > 11]
    hz = (len(e) - 1) / (e[-1] - e[0]) if len(e) > 2 else 0
    on = sum(1 for a, v in zip(r.t, r.v["lamp_red"]) if e and e[0] <= a < e[-1] and v > 6) / max(1, sum(1 for a in r.t if e and e[0] <= a < e[-1]))
    lamp = "lamp_bms" if N["which"] == "bms" else "lamp_imd"
    other = "lamp_imd" if N["which"] == "bms" else "lamp_bms"
    ok = t and t - 11 < .06 and 2.5 <= hz <= 5 and .45 < on < .55 and r.on(lamp, 13.9) and not r.on(other, 13.9) and not r.on("lamp_green", 13.9) and not armed(r, 13.9)
    return ok, f"opens after {ms(t, 11)}; its lamp stays on although the fault is gone at 12 s; green off, red flashes at {hz:.2f} Hz, {on * 100:.0f} % on"


def which(k, f):
    def g(r):
        N["which"] = k
        return f(r)
    return g


case("Normal", "BMS fault for 1 s", which("bms", bms_fault), bms=((0, 0), (.8, 1), (11, 0), (12, 1)), stop=14)
case("Normal", "IMD fault for 1 s", which("imd", bms_fault), imd=((0, 0), (1.5, 1), (11, 0), (12, 1)), stop=14)
case("Normal", "IMD bad from the start", lambda r: (not r.ever("lamp_red", 5.8, 7.5) and r.on("lamp_imd", 7) and r.ever("lamp_red", 9.5, 11.9) and not armed(r, 11.9), "cockpit lamp on at once, red roll hoop light only from about 8 s, circuit cannot be closed"),
     imd=((0, 0),), stop=12)
case("Normal", "12 V drops to 0 for 1 s (master switch)", lambda r: (not armed(r, 13.9) and r.on("lamp_green", 11.6), "circuit open until the next reset, lamp check runs again"), v12=((0, 0), (.01, 12.6), (10, 0), (11, 12.6)), stop=14)
case("Normal", "Battery at 9.5 V", lambda r: ((lambda t: (t is not None and .40 <= t - 10.5 <= .48 and armed(r, 9.5), f"works, delay {ms(t, 10.5)}"))(opened(r))) if armed(r, 9.5) else (False, "not armed"),
     **base(v12=((0, 0), (.01, 12.6), (8, 9.5))))

# ------------------------------------------------------------------------------------------------ inputs, one at a time
sf = lambda r: ((lambda t: (t is not None and t - 9 < .1 and not r.on("sdc5_in", 9.4), f"opens after {ms(t, 9)} and stays open"))(r.cross("sdc5_in", 6, 9)))  # noqa: E731


def static_fault(name, title, faults, **kw):
    case("Inputs", title, lambda r: (not r.ever("sdc5_in", 6.4, 9.4), "the circuit cannot be closed"), faults=faults, stop=9.5, **kw)


for n, t in (("sig_p1", "Brake pressure 1"), ("sig_p2", "Brake pressure 2"), ("sig_ia", "Current, +-75 A output"), ("sig_ib", "Current, +-500 A output")):
    static_fault(n, f"{t}: wire open", (), cut=(n[4:],))
    static_fault(n, f"{t}: short to 0 V", (("short", n, "0", 0.01),))
    static_fault(n, f"{t}: short to its 5 V", (("short", n, {"sig_p1": "vs_p1", "sig_p2": "vs_p2"}.get(n, "vs_i"), 0.01),))
    static_fault(n, f"{t}: short to 12 V", (("short", n, "p12v_in", 0.01),))
for n, t in (("vs_p1", "Supply of pressure sensor 1"), ("vs_p2", "Supply of pressure sensor 2"), ("vs_i", "Supply of the current sensor")):
    static_fault(n, f"{t}: short to 0 V", (("short", n, "0", 0.01),))
    static_fault(n, f"{t}: short to 12 V", (("short", n, "p12v_in", 0.01),))
static_fault("bms", "BMS wire open", (), cut=("bms",))
static_fault("bms", "BMS wire shorted to 0 V", (("short", "bms_ok_in", "0", 0.01),))
static_fault("bms", "BMS wire shorted to 12 V", (("short", "bms_ok_in", "p12v_in", 0.01),))
static_fault("imd", "IMD wire open", (), cut=("imd",))
static_fault("imd", "IMD wire shorted to 0 V", (("short", "imd_ok_in", "0", 0.01),))
static_fault("imd", "IMD wire shorted to 12 V", (("short", "imd_ok_in", "p12v_in", 0.01),))
case("Inputs", "Reset wire shorted to 12 V, BMS fault from 8 s to 9 s", lambda r: (not r.ever("sdc5_in", 8.1, 11), "opens and stays open: a stuck button cannot reset"), bms=((0, 0), (.8, 1), (8, 0), (9, 1)),
     button=((0, 0), (6.0, 1), (6.3, 0), (7.5, 1)), stop=11)
static_fault("rst", "Reset wire open or shorted to 0 V", (("short", "rst_in", "0", 0.01),))

# ------------------------------------------------------------------------------------------------ inside the board
trip = lambda r: ((lambda t: (t is not None and t - 10.5 < .5, f"braking with current still opens the circuit, after {ms(t, 10.5)}") if armed(r) else (not r.ever("sdc5_in", 6.4, 12.4), "the circuit cannot be closed"))(opened(r)))  # noqa: E731


def lost(what):
    def f(r):
        t = opened(r)
        return t is None and armed(r), f"NOT DETECTED: {what}"
    return f


case("Board", "5 V of the BSPD missing", trip, faults=(("dead", "U1"),), **base())
case("Board", "5 V regulator of the BSPD shorted through", trip, faults=(("through", "U1"),), **base())
case("Board", "5 V of the IMD part missing", lambda r: (not r.ever("sdc5_in", 6.4, 12.4) and r.on("lamp_imd", 11) and r.ever("lamp_red", 9, 12), "the circuit cannot be closed, IMD lamp on, red flashing"), faults=(("dead", "U2"),), **base())
case("Board", "5 V of the BMS part missing", lambda r: (not r.ever("sdc5_in", 6.4, 12.4) and r.on("lamp_bms", 11) and r.ever("lamp_red", 9, 12), "the circuit cannot be closed, BMS lamp on, red flashing"), faults=(("dead", "U3"),), **base())
case("Board", "5 V of the lamps missing", lambda r: (trip(r)[0] and not r.on("lamp_green", 9), "all lamps dark (seen at the lamp check); the shutdown functions work: " + trip(r)[1]), faults=(("dead", "U4"),), **base())
for f, t in ((("dead", "U14"), "Comparator U14 dead (channel A)"), (("dead", "U15"), "Comparator U15 dead (channel B)"), (("stuck_high", "U14.1"), "Pressure 1 comparator never sees the brake"),
             (("stuck_high", "U14.2"), "Current comparator A never sees the current"), (("stuck_high", "U14.4"), "Timer comparator A never trips"), 
             (("stuck_low", "U14.2"), "Current comparator A stuck at current on"), (("stuck_low", "U14.4"), "Timer comparator A stuck at trip"), (("stuck_low", "U12.1"), "Window comparator stuck at fault"),
             (("dead", "U16"), "Gate U16 dead (channel A)"), (("stuck_high", "U18.1"), "Flip-flop A stuck on"), (("driver_on", "Q1"), "Driver Q1 shorted: relay K1 always on"), (("weld", "K1"), "Contact K1 welded"),
             (("weld", "K2"), "Contact K2 welded")):
    case("Board", t, trip, faults=((f if f[0] != "dead" or f[1] != "U16" else ("open", "U16")),), **base())
case("Board", "Pressure comparator stuck at brake on", lambda r: (r.cross("sdc5_in", 6, 10) is not None and r.cross("sdc5_in", 6, 10) < 10.5, f"opens {ms(r.cross('sdc5_in', 6, 10), 10)} after the current passes 50 A, without any braking: the car cannot be driven"),
     faults=(("stuck_low", "U14.1"),), **base(brake1=((0, 0),), brake2=((0, 0),)))
case("Board", "Window comparators U12 dead, pressure wire 2 open", lambda r: (not r.ever("sdc5_in", 6.4, 9.4), "two faults: the other window chip still opens the circuit"), faults=(("dead", "U12"),), cut=("p2",), stop=9.5)
case("Board", "Window comparators U12 dead, pressure wire 1 open", lambda r: (r.on("sdc5_in", 9), "two faults: not detected. The dead chip alone changes nothing, only the wire test before driving finds it"), faults=(("dead", "U12"),), cut=("p1",), stop=9.5)


def fault_opens(t0):
    return lambda r: ((lambda t: (t is not None and t - t0 < .1, f"a real fault still opens the circuit, after {ms(t, t0)}; " + ("it stays open after the fault goes" if not r.on("sdc5_in", 9.9) else "it closes again when the fault goes: the memory is lost, the lamp and the test before driving show it")))(r.cross("sdc5_in", 6, t0)))


F = dict(stop=10)
for k, u, a, c in (("BMS", "U20", "K5", "K6"), ("IMD", "U21", "K3", "K4")):
    w = {k.lower(): ((0, 0), (1.0, 1), (8, 0), (9, 1))}
    for f, t in ((("weld", a), f"{k}: contact {a} welded"), (("weld", c), f"{k}: contact {c} welded"), (("driver_on", "Q" + a[1:]), f"{k}: driver Q{a[1:]} shorted"), (("stuck_high", u + ".1"), f"{k}: latch flip-flop stuck on")):
        case("Board", t, fault_opens(8), faults=(f,), **w, **F)
    m = {"BMS": "U22", "IMD": "U23"}[k]
    case("Board", f"{k}: input comparator stuck at healthy", lambda r: (r.on("sdc5_in", 9), "NOT DETECTED: this input no longer trips. Only the unplug test before driving finds it"), faults=(("dead", m),), **w, **F)
    case("Board", f"{k}: input comparator stuck at fault", lambda r: (not r.ever("sdc5_in", 6.4, 9.9), "the circuit cannot be closed"), faults=(("stuck_low", m + ".1"),), **w, **F)


def main(names, run, Pool):
    todo = [(i, c) for i, c in enumerate(CASES) if not names or any(n.lower() in c[1].lower() for n in names)]

    def one(ic):
        i, (g, title, check, faults, kw) = ic
        try:
            return i, g, title, *check(run(f"c{i:02d}", faults, **kw))
        except (SystemExit, Exception) as e:  # noqa: B014
            return i, g, title, False, str(e)
    with Pool(8) as p:
        rows = sorted(p.map(one, todo))
    bad = [r for r in rows if not r[3]]
    for i, g, t, ok, text in rows:
        print(f"{'ok  ' if ok else 'FAIL'} c{i:02d} {g}: {t}: {text}")
    print(f"{len(rows)} cases, {len(bad)} failed")
    if not names:
        o = ["# Simulation of the whole board", "", "Written by `sim/board_sim.py`: ngspice on the netlist exported from the KiCad schematic, one run per line, simple models of the chips.",
             "Time zero = 12 V on. BMS healthy from 0.8 s, IMD from 1.5 s, reset button let go at 6.3 s, brakes from 10.5 s unless the line says otherwise.", ""]
        for g, h in (("Normal", "Normal behaviour"), ("Inputs", "One wire fault at a time"), ("Board", "One fault on the board at a time")):
            o += [f"## {h}", "", "| Case | Result |", "|---|---|"] + [f"| {t} | {'' if ok else '**FAILED** '}{x} |" for _, gg, t, ok, x in rows if gg == g] + [""]
        open(os.path.join(HERE, "..", "docs", "SIMULATION.md"), "w").write("\n".join(o))
    raise SystemExit(1 if bad else 0)
