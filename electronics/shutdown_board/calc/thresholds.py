"""Worst case numbers of the shutdown board, from datasheet limits only (docs/CALCULATIONS.md is written by this file).

    python3 calc/thresholds.py            # prints the tables, writes docs/CALCULATIONS.md and calc/results.json

Every corner is a plain sum of the single worst cases (all errors at their limit in the same direction), then a Monte Carlo
run with flat distributions inside the same limits, which is what a batch of boards would look like.
Values here must equal hardware/gen_sch.py: calc/check_values.py compares them with the netlist.
"""
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(1)
out, res = [], {}


def p(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


def solve(nodes, rs, fixed):
    """Node voltages of a resistor network. rs: (a, b, ohm); fixed: {node: V}."""
    n = [x for x in nodes if x not in fixed]
    a = [[0.0] * (len(n) + 1) for _ in n]
    for i, x in enumerate(n):
        for u, v, r in rs:
            if x in (u, v):
                o = v if x == u else u
                a[i][i] += 1 / r
                if o in fixed:
                    a[i][-1] += fixed[o] / r
                else:
                    a[i][n.index(o)] -= 1 / r
    for i in range(len(n)):
        k = max(range(i, len(n)), key=lambda q: abs(a[q][i]))
        a[i], a[k] = a[k], a[i]
        for q in range(len(n)):
            if q != i:
                f = a[q][i] / a[i][i]
                a[q] = [s - f * t for s, t in zip(a[q], a[i])]
    return {x: a[i][-1] / a[i][i] for i, x in enumerate(n)} | fixed


def tol(v, t, m):
    """m = 0: a draw; else the corner sign."""
    return v * (1 + t * (random.uniform(-1, 1) if m == 0 else m))


# ------------------------------------------------------------------------------------------- parts
V5 = 5.0                                        # NCV4264-2C 4.90 to 5.10 V; everything below is a ratio of it
VOS = 0.002                                     # TLV9024: +-2 mV over -40 to 125 C
CMRR = 5 / 10 ** (60 / 20)                      # 60 dB min over the whole 0 to 5 V range: 5 mV end to end
P_RT, P_RB, P_RF = 37.4e3, 10e3, 1e6            # pressure threshold divider 0.1 %, hysteresis 1 M 1 % from BRAKE_n
A_RT, A_RM, A_RF = 11.8e3, 26.7e3, 1e6          # +-75 A channel window string, 0.1 %
B_RT, B_RM, B_RF = 23.2e3, 3.57e3, 4.7e6        # +-500 A channel
PULL = 10e3                                     # pull-up of the open-drain nets
R01, R1 = 0.001 + 25e-6 * 60, 0.01 + 100e-6 * 60  # tolerance plus 25 or 100 ppm/C over 60 C away from 25 C
SENS_A, SENS_B = 0.0267, 0.004                  # LEM DHAB S/124, V/A at 5 V
MLH = {"MLH03KPSB06A, 0-3000 psi": 206.843, "0-1500 psi sensor": 103.421}
MLH_TEB = 0.02 * 4.0                            # +-2 % of the 4 V span over -40 to 125 C
TRACK_P, TRACK_I = 0.005, 0.025                 # TLE4250-2: 5 mV up to 10 mA, 25 mV up to 50 mA


def vth_p(state, m=(0, 0, 0), rt=P_RT):
    """Pressure threshold; state 1 = brake seen (BRAKE_n low)."""
    r = [("v", "t", tol(rt, R01, m[0])), ("t", "g", tol(P_RB, R01, m[1])), ("t", "o", tol(P_RF, R1, m[2]) + (0 if state else PULL))]
    return solve("vtgo", r, {"v": V5, "g": 0, "o": 0 if state else V5})["t"]


def vth_i(ch, state, m=(0, 0, 0, 0)):
    rt, rm, rf = (A_RT, A_RM, A_RF) if ch == "A" else (B_RT, B_RM, B_RF)
    r = [("v", "h", tol(rt, R01, m[0])), ("h", "l", tol(rm, R01, m[1])), ("l", "g", tol(rt, R01, m[2])), ("h", "o", tol(rf, R1, m[3]) + (0 if state else PULL))]
    q = solve("vhlgo", r, {"v": V5, "g": 0, "o": 0 if state else V5})
    return q["h"], q["l"]


# ------------------------------------------------------------------------------------------- current
def err_amp(ch, i):
    """LEM error table, worst temperature column -40/125 C, straight lines between the given points (A)."""
    pts = [(0, .35), (37, 1.5), (75, 2.5)] if ch == "A" else [(0, 1.8), (250, 9.0), (500, 15.0)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if i <= x1:
            return y0 + (y1 - y0) * (i - x0) / (x1 - x0)


p("# Worst case calculations, shutdown board rev A")
p("")
p("Written by `calc/thresholds.py`. Limits are datasheet limits over temperature; **worst** = every error at its limit in the same")
p("direction, **typical batch** = 20 000 random boards inside the same limits, 0.1 to 99.9 %.")
p("")
p("## BSPD current threshold")
p("")
p("5 kW at the 86.4 V nominal pack voltage is **57.9 A**. The trip point must stay below that with every error against us.")
p("")
p("| Channel | Trip, nominal | Trip, worst | Typical batch | Releases at |")
p("|---|---|---|---|---|")
LIMIT = 5000 / 86.4
for ch, sens in (("A", SENS_A), ("B", SENS_B)):
    nom = (vth_i(ch, 0)[0] - 2.5) / sens
    rel = (vth_i(ch, 1)[0] - 2.5) / sens
    neg = (2.5 - vth_i(ch, 0)[1]) / sens
    hi = max(vth_i(ch, 0, (a, b, c, d))[0] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1))
    lo = min(vth_i(ch, 0, (a, b, c, d))[0] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1))
    vout = 2.5 + nom * sens                     # the sensor is ratiometric: a supply error moves the whole output
    extra = VOS + CMRR / 2 + vout * TRACK_I / V5 + vout * 0.006 * TRACK_I / 0.25 + 0.0005  # last: 5 nA (BAV199) in 10 k and its load
    e_hi, e_lo = (hi - 2.5 + extra) / sens, (lo - 2.5 - extra) / sens
    e_hi, e_lo = e_hi + err_amp(ch, e_hi), e_lo - err_amp(ch, e_lo)
    mc = []
    for _ in range(20000):
        u = random.uniform
        v = vth_i(ch, 0)[0] + VOS * u(-1, 1) + CMRR / 2 * u(-1, 1) + vout * (TRACK_I * u(-1, 1) / V5 + 0.006 * 0.1 * u(-1, 1))
        i = (v - 2.5) / sens
        mc.append(i + err_amp(ch, abs(i)) * u(-1, 1))
    mc.sort()
    a, b = mc[20], mc[-21]
    p(f"| {ch}, LEM output {'1, +-75 A' if ch == 'A' else '2, +-500 A'} | {nom:.1f} A (other direction {neg:.1f} A) | **{e_lo:.1f} to {e_hi:.1f} A** ({e_lo * 86.4 / 1000:.1f} to {e_hi * 86.4 / 1000:.1f} kW at 86.4 V) | {a:.1f} to {b:.1f} A | {rel:.1f} A |")
    res[f"trip_{ch}"] = dict(nominal=nom, lo=e_lo, hi=e_hi, reverse=neg, release=rel, mc=(a, b))
    assert e_hi < LIMIT, (ch, e_hi)
p("")
p("The two channels work side by side and either one opens the circuit, so the board trips at the lower of the two and at the latest at the")
p(f"higher limit of channel A ({res['trip_A']['hi']:.1f} A) as long as channel A works, and at {res['trip_B']['hi']:.1f} A if only channel B is left. Both are below {LIMIT:.1f} A.")
p("Errors counted: LEM error table at -40/125 C, comparator offset and common mode, 0.1 % resistors, sensor supply against the 5 V of the thresholds, ratiometry.")
p("Not counted: the magnetic field of cables close to the sensor. Keep other high current cables 50 mm away and do the coil test in the car.")
p("")
p("**Saturation of the +-75 A output.** Above about 84 A it stops at 4.70 to 4.80 V (LEM table, clamping voltage) and stays above the trip point, so it still")
p(f"reads as \"current\". The window that finds a broken wire sits at 4.90 V, between that and a short to the 5 V supply (see below).")

# ------------------------------------------------------------------------------------------- windows
p("")
p("## Open and short detection of the sensor inputs")
p("")
W = [1e3, 1.5e3, 45.3e3, 1.5e3, 1e3]
tot = sum(W)
taps = [V5 * sum(W[i + 1:]) / tot for i in range(4)]


def tap(i, m):
    up = sum(W[:i + 1]) * (1 - R1 * m)
    dn = sum(W[i + 1:]) * (1 + R1 * m)
    return V5 * dn / (up + dn)


extra = VOS + CMRR / 2
p("| Tap | Nominal | Worst | Must clear | Margin |")
p("|---|---|---|---|---|")
clamp_hi, clamp_lo = 4.80 * (1 + TRACK_I / V5) + 0.010, 0.20 * (1 - TRACK_I / V5) - 0.010      # noise 10 mV
short_i, short_p = V5 - TRACK_I, V5 - TRACK_P
mlh_hi, mlh_lo = 4.5 + MLH_TEB, 0.5 - MLH_TEB
rows = [("current high", 0, [("above the 4.80 V clamp, supply error, noise", clamp_hi, "min"), ("below a wire shorted to 5 V", short_i, "max")]),
        ("pressure high", 1, [("above 4.5 V + 2 % at 3000 psi", mlh_hi, "min"), ("below a wire shorted to 5 V", short_p, "max")]),
        ("pressure low", 2, [("below 0.5 V - 2 % at no pressure", mlh_lo, "max"), ("above 0 V (open or shorted to 0 V, 50 mV of ground error)", 0.05, "min")]),
        ("current low", 3, [("below the 0.20 V clamp, supply error, noise", clamp_lo, "max"), ("above 0 V (open or shorted to 0 V, 50 mV of ground error)", 0.05, "min")])]
for name, i, checks in rows:
    lo, hi = min(tap(i, 1), tap(i, -1)) - extra, max(tap(i, 1), tap(i, -1)) + extra
    for text, v, side in checks:
        m = lo - v if side == "min" else v - hi
        p(f"| {name} | {taps[i]:.3f} V | {lo:.3f} to {hi:.3f} V | {text}: {v:.3f} V | {m * 1000:.0f} mV |")
        assert m > 0, (name, text)
res["windows"] = taps
p("")
p("An open wire: 100 k to 0 V at the connector pulls the input to 0 V, so it reads low. The pull-down stands on the sensor side of the 10 k filter resistor and does not shift the reading (LEM allows 10 k or more).")

# ------------------------------------------------------------------------------------------- pressure
p("")
p("## BSPD pressure threshold")
p("")
v1, v0 = vth_p(0), vth_p(1)
hi = max(vth_p(0, (a, b, c)) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)) + extra + 1.1 * TRACK_P / V5
lo = min(vth_p(0, (a, b, c)) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)) - extra - 1.1 * TRACK_P / V5
p("| Sensor | Brake seen at | Worst (sensor +-2 % of full scale and board) | Board alone | Released at |")
p("|---|---|---|---|---|")
for name, fs in MLH.items():
    bar = lambda v: (v - 0.5) / 4 * fs  # noqa: E731
    p(f"| {name} | {bar(v1):.1f} bar ({v1:.3f} V) | {bar(lo - MLH_TEB):.1f} to {bar(hi + MLH_TEB):.1f} bar | {bar(lo):.1f} to {bar(hi):.1f} bar | {bar(v0):.1f} bar |")
    res[name] = dict(nominal=bar(v1), lo=bar(lo - MLH_TEB), hi=bar(hi + MLH_TEB))
p("")
p("Another threshold: change R_top (37.4 k, one per circuit, front and rear may differ), 0.1 %:")
p("")
p("| Threshold | " + " | ".join(f"{b} bar" for b in (20, 25, 30, 40, 50)) + " |")
p("|---|" + "---|" * 5)
E96 = [round(10 ** (i / 96), 2) for i in range(96)]
for name, fs in MLH.items():
    row = []
    for b in (20, 25, 30, 40, 50):
        want = 0.5 + 4 * b / fs
        best = min((abs(vth_p(0, rt=e * d) - want), e * d) for e in E96 for d in (1e3, 1e4))[1]
        row.append(f"{best / 1000:.3g} k")
    p(f"| R_top, {name} | " + " | ".join(row) + " |")

# ------------------------------------------------------------------------------------------- delay
p("")
p("## BSPD delay")
p("")
RT, CT, K1, K2 = 1.0e6, 400e-9, 10e3, 19.6e3


def delay(r, c, k, voh, leak, vos, x=1.0):
    """Capacitor charged from voh through r; `leak` (A) into the node; threshold k*V5+vos."""
    vf = voh + leak * r
    return -r * c * math.log(1 - (k * V5 + vos) / vf)


k = K2 / (K1 + K2)
nom = delay(RT, CT, k, V5, 0, 0)
dk = k * (1 - k) * 2 * R01
C_TOL = 0.05 + 30e-6 * 60
hi = delay(RT * (1 + R01), CT * (1 + C_TOL), k + dk, V5 - 0.01, -5e-9, VOS + CMRR / 2)
lo = delay(RT * (1 - R01), CT * (1 - C_TOL), k - dk, V5, 25e-9, -VOS - CMRR / 2)
mc = sorted(delay(tol(RT, R01, 0), sum(tol(100e-9, C_TOL, 0) for _ in range(4)) , k + dk * random.uniform(-1, 1), V5 - random.uniform(0, .01), random.uniform(-2e-9, 5e-9),
                  (VOS + CMRR / 2) * random.uniform(-1, 1)) for _ in range(20000))
p("4 x 100 nF C0G (+-5 %, 30 ppm/C) charged through 1.00 M (0.1 %, 25 ppm/C) to 66.2 % of the 5 V; both follow the same 5 V, so the supply drops out.")
p("")
p("| | Nominal | Worst | Typical batch |")
p("|---|---|---|---|")
p(f"| Delay of each timer | {nom:.3f} s | **{lo:.3f} to {hi:.3f} s** | {mc[20]:.3f} to {mc[-21]:.3f} s |")
rest_lo, rest_hi = 0.001, 0.0022 + 0.010 + 0.001 + 0.005 + 0.001   # filter; sensors 2 ms and settling 10 ms, filter, relay release 5 ms, driver
p(f"| Condition to open contact (plus sensor up to 12 ms, filter 1 ms, relay release up to 5 ms, driver 1 ms) | {nom + .012:.3f} s | **{lo + rest_lo:.3f} to {hi + rest_hi:.3f} s** | |")
res["delay"] = dict(nominal=nom, lo=lo, hi=hi, open_lo=lo + rest_lo, open_hi=hi + rest_hi, mc=(mc[20], mc[-21]))
assert lo >= 0.400 and hi <= 0.480 and hi + rest_hi < 0.5
p("")
p("Counted: gate output up to 10 mV below its supply (the 74HC limit at 4 mA is 165 ohm; here it gives 5 uA), 25 nA of diode leakage at high temperature, 5 nA of board leakage. A demand that comes back quickly")
again = RT * CT * math.log((V5 - 0.5) / (V5 - k * V5))
p(f"finds up to 0.5 V left on the capacitor (one diode drop) and trips after {again:.2f} s instead: earlier, never later.")

# ------------------------------------------------------------------------------------------- lamp clock
p("")
p("## Lamp clock (74HC4060): flash rate, lamp check, start-up blanking")
p("")
RX, RS, CX = 73.2e3, 150e3, 100e-9


def period(r, c, vt, rs=RS):
    """RC oscillator of the 4060, simulated: input clamps (0.7 V) through RS taken into account, vt = switching point / supply."""
    dt, v5 = r * c / 4000, V5
    rtc, ctc = v5, 0.0                          # Philips three-inverter oscillator: CTC follows RS, RTC is its inverse
    vc, t, edges = 0.0, 0.0, []                 # vc = V(node X) - V(CTC)
    while len(edges) < 6:
        x = ctc + vc
        i_in = (x - (v5 + .7)) / rs if x > v5 + .7 else (x + .7) / rs if x < -.7 else 0.0
        vc += ((rtc - x) / r - i_in) / c * dt
        t += dt
        x = ctc + vc
        hi_now = x > vt * v5
        if hi_now and ctc == 0.0:
            ctc, rtc = v5, 0.0
        elif not hi_now and ctc == v5:
            ctc, rtc = 0.0, v5
            edges.append(t)
    return edges[-1] - edges[-2]


vals = {v: period(RX, CX, v) for v in (.2, .3, .4, .5, .6, .7, .8)}
tmin, tmax, tn = min(vals.values()), max(vals.values()), vals[.5]
lo_t, hi_t = tmin * (1 - R1) * (1 - C_TOL), tmax * (1 + R1) * (1 + C_TOL)
p(f"RC oscillator 73.2 k, 100 nF C0G, 150 k: {1 / tn:.1f} Hz with the switching point at half supply; the datasheet formula f = 1/(2.5 RC) gives {1 / (2.5 * RX * CX):.1f} Hz.")
p("Worst case: switching point anywhere between 20 and 80 % of the supply (the VIL/VIH limits of the RS pin), C +-5 %, R +-1 %.")
p("")
p("| Function | Made from | Nominal | Worst | Rule |")
p("|---|---|---|---|---|")
f = lambda n, t: 1 / (n * t)  # noqa: E731
p(f"| Red flash | clock / 16, exactly 50 % on | {f(16, tn):.2f} Hz | **{f(16, hi_t):.2f} to {f(16, lo_t):.2f} Hz** | 2.5 to 5 Hz |")
por = (0.14, 0.56)
p(f"| Lamp check | 256 clocks after the 5 V supervisor (140 to 560 ms, lamps already on) | {256 * tn + .24:.2f} s | **{256 * lo_t + por[0]:.2f} to {256 * hi_t + por[1]:.2f} s** | 2 to 6 s, starts within 1 s |")
p(f"| Start-up blanking of the red light | 512 clocks | {512 * tn + .24:.1f} s | **{512 * lo_t + por[0]:.1f} to {512 * hi_t + por[1]:.1f} s** | FAQ 387: IR155 ready after 2 s, iso175 after 5 s |")
res["lamps"] = dict(flash=(f(16, tn), f(16, hi_t), f(16, lo_t)), check=(256 * tn + .24, 256 * lo_t + por[0], 256 * hi_t + por[1]), blank=(512 * tn + .24, 512 * lo_t + por[0], 512 * hi_t + por[1]))
assert f(16, hi_t) > 2.5 and f(16, lo_t) < 5 and 256 * lo_t + por[0] > 2 and 256 * hi_t + por[1] < 6

# ------------------------------------------------------------------------------------------- BMS, IMD
p("")
p("## BMS and IMD inputs (supervised wires)")
p("")
p("A resistor at the far end of the wire makes the healthy level a middle voltage. Both a broken wire and a short to 0 V or 12 V then read as a fault.")
p("")
p("| Input | Healthy | Window on the board | Open wire | Short to 0 V | Short to 12 V |")
p("|---|---|---|---|---|---|")
wl, wh = V5 * .3, V5 * .7                       # 10 k / 13.3 k / 10 k
RL, RM = 10e3, 13.3e3
wl, wh = V5 * RL / (2 * RL + RM), V5 * (RL + RM) / (2 * RL + RM)
h_lo = V5 * (2.2e3 * (1 - R1)) / (2.2e3 * 2) - 0.0
h_hi = V5 * (2.2e3 * (1 + R1) + 50) / (2.2e3 * 2 + 50) + 0.5
p(f"| BMS: Orion output, 2.2 k in the plug at the Orion, 2.2 k to 5 V here | 2.5 V ({h_lo - .5:.2f} to {h_hi:.2f} V with 50 ohm of switch and +-0.5 V between grounds) | {wl:.2f} to {wh:.2f} V | 5 V, fault | 0 V, fault | above 5 V, fault |")
assert wl + .02 < h_lo - .5 and h_hi < wh - .02
IR, IE, IA, IB = 1.2e3, 1.0e3, 47e3, 22e3
T3, T2, T1 = 8.06e3, 16.5e3, 75e3
div = IB / (IA + IB)
f_lo_h = []
for vb in (9.0, 12.6, 16.0):
    f_lo_h.append(((vb - 2) * IR / (IR + IE) / vb, IR / (IR + IE)))
tl, th = T3 / (T1 + T2 + T3) / div, (T3 + T2) / (T1 + T2 + T3) / div
p(f"| IMD: OKHS, 1.0 k in the plug at the IMD, 1.2 k to 0 V here (2.2 k together, as Bender asks) | {min(a for a, _ in f_lo_h) * 100:.0f} to {IR / (IR + IE) * 100:.0f} % of the 12 V supply (9 to 16 V, output up to 2 V below it) | {tl * 100:.0f} to {th * 100:.0f} % of the 12 V supply | 0 V, fault | 0 V, fault | 100 %, fault |")
assert tl * 1.05 < min(a for a, _ in f_lo_h) and th * .95 > IR / (IR + IE) * 1.03 and th * 1.05 < .97
res["imd_window"] = (tl, th)

# ------------------------------------------------------------------------------------------- relays, supply
p("")
p("## Relay coils and supply")
p("")
rh = 360 * 1.1
r_hot = 1 + 0.00393 * (85 + 40 - 23)            # Omron: about 40 K coil rise, 85 C air
p(f"- G2RL-1A-E DC12 pulls in at 8.4 V or less with a 23 C coil. With 85 C air and the coil's own 40 K it needs {8.4 * r_hot:.1f} V, at 50 C air {8.4 * (1 + .00393 * 67):.1f} V. The relays may not re-arm on a flat battery in high heat: safe side.")
p(f"- Coil current {12.6 / 360 * 1000:.0f} mA at 12.6 V, six coils {6 * 12.6 / 360 * 1000:.0f} mA and {6 * 12.6 ** 2 / 360:.1f} W.")
p(f"- A regulator shorted from input to output: 100 ohm feeds a 5.6 V, 1.5 W Zener diode with {(14.4 - 5.6) / 100 * 1000:.0f} mA. Zener {(14.4 - 5.6) / 100 * 5.8:.2f} W, resistor {(14.4 - 5.6) ** 2 / 100:.2f} W (1 W part), 5 V rail at most 5.88 + 0.05 V, below the 6 V limit of the comparators.")
p(f"- Lowest battery voltage for the logic: 5.1 V + 0.5 V dropout + 100 ohm x 15 mA + 0.1 V = {5.1 + .5 + 1.5 + .1:.1f} V.")
json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
os.makedirs(os.path.join(HERE, "..", "docs"), exist_ok=True)
open(os.path.join(HERE, "..", "docs", "CALCULATIONS.md"), "w").write("\n".join(out) + "\n")
