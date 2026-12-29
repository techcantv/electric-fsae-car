"""Thresholds, times and resistor loads of the tractive board, nominal and worst case.

    python3 calc/design_calc.py        # prints the tables, writes calc/design_calc.json; exit 1 when a limit is missed

Part values are the ones in hardware/gen_sch.py; tolerances are from the datasheets named beside them.
"""
import itertools
import json
import math
import os
import sys

VMAX, VNOM, VMIN = 100.8, 86.4, 60.0                 # 24s: 4.2 / 3.6 / 2.5 V per cell
res, bad = {}, []


def check(name, value, low=None, high=None, unit="", note=""):
    ok = (low is None or value >= low) and (high is None or value <= high)
    res[name] = {"value": round(value, 4), "low": low, "high": high, "unit": unit, "ok": ok, "note": note}
    if not ok:
        bad.append(name)
    lim = " .. ".join("" if v is None else f"{v:g}" for v in (low, high))
    print(f"  {'ok  ' if ok else 'FAIL'} {name:52s} {value:10.4g} {unit:4s} limit {lim} {note}")


def spread(f, tol):
    """min, nominal, max of f(*k) where each k is 1 +- its tolerance, all corners."""
    vals = [f(*[1 + s * t for s, t in zip(c, tol)]) for c in itertools.product((-1, 1), repeat=len(tol))]
    return min(vals), f(*[1] * len(tol)), max(vals)


def par(*r):
    return 1 / sum(1 / x for x in r)


# ------------------------------------------------------------------ voltage measurement (same chain for pack and vehicle)
RT, RB, RA, RF = 4 * 332e3, 10e3, 10e3, 22.1e3        # divider and difference amplifier, all 0.1 %, 25 ppm/K
SCALE = RB / (RT + RB) * 2 * RF / RA                 # AMC3330: gain 2
print(f"Measurement: {1 / SCALE:.3f} V per volt; {VMAX} V reads {VMAX * SCALE:.3f} V, 135 V reads {135 * SCALE:.3f} V")
DT = 45                                              # -20 .. 70 C on the board, parts trimmed at 25 C
KT = 0.001 + 25e-6 * DT                              # resistor: 0.1 % + 25 ppm/K
AMP = 0.002 + 45e-6 * DT                             # AMC3330 gain error 0.2 % + 45 ppm/K
OFS = (0.3e-3 + 4e-6 * DT) * 2 * RF / RA + 2.2e-3 * (1 + RF / RA)     # AMC3330 offset; TLV9064 offset 1.6 mV, 2.2 mV over temperature
one = lambda a, b, c, d, g: b * RB / (a * RT + b * RB) * 2 * g * (c * RF) / (d * RA)
lo, nom, hi = spread(one, [KT] * 4 + [AMP])
GAIN = max(hi / nom - 1, 1 - lo / nom)
check("measurement gain error, all parts at their limit", GAIN * 100, high=1.5, unit="%")
res["scale_V_per_V"] = 1 / SCALE
check("AMC3330 input at 135 V", 135 * RB / (RT + RB), high=1.0125, unit="V", note="linear to 1.0 V, clips at 1.25 V")

# ------------------------------------------------------------------ comparators
R1, R2, R3, RV1, RV2, RH, RHF = 4.02e3, 8.66e3, 37.4e3, 10e3, 40.2e3, 10e3, 2.2e6
VIO, IB = 5.5e-3, 50e-9                              # LM2901B over temperature


def ratio_on(vp, k=(1,) * 8, vio=0, ib=0, ok=False, v5=5.0):
    """vehicle / pack voltage at which the 92 % comparator switches; ok = its present output."""
    r1, r2, r3, a, b, h, hf, g = k
    n2 = vp * SCALE * r3 * R3 / (r1 * R1 + r2 * R2 + r3 * R3) + vio
    zs = par(a * RV1, b * RV2) + h * RH
    y = v5 * RHF * hf / (RHF * hf + 10e3) if ok else 0.15
    vc = (n2 * (1 / zs + 1 / (hf * RHF)) - (v5 / (hf * RHF + 10e3) if ok else y / (hf * RHF)) - ib) * zs
    return vc / (b * RV2 / (a * RV1 + b * RV2)) / SCALE / g / vp


for v in (VMIN, VMAX):
    tol = [KT, KT, KT, KT, KT, 0.02, 0.02, 2 * GAIN]
    vals = [ratio_on(v, [1 + s * t for s, t in zip(c, tol)], vio, ib) + e
            for c in itertools.product((-1, 1), repeat=8) for vio in (-VIO, VIO) for ib in (0, IB) for e in (-2 * OFS / SCALE / v, 2 * OFS / SCALE / v)]
    n = ratio_on(v)
    if v == VMAX:
        res["ratio_nominal"] = n
    print(f"  plus relay closes at {n * 100:.2f} % of the pack ({min(vals) * 100:.2f} .. {max(vals) * 100:.2f} %) at {v} V; lets go at {ratio_on(v, ok=True) * 100:.1f} %")
    check(f"precharge end, worst case at {v:g} V", min(vals) * 100, low=90, high=None, unit="%", note="EV.5.6.1: at least 90 %")
    check(f"precharge end, worst case high at {v:g} V", max(vals) * 100, high=98, unit="%", note="must be reachable, and in time (below)")
    check(f"release, highest, at {v:g} V", (ratio_on(v, ok=True) + (max(vals) - n)) * 100, high=97.5, unit="%", note="a closed relay reads 100 % less the error")
vc = 0.8008 * SCALE
print(f"  too-high limit: {(R2 + R3) / (R1 + R2 + R3) / (RV2 / (RV1 + RV2)) * 100:.1f} % of the pack")
VREF = 2.5
vp = lambda a, b, c, g: VREF * c * 22.6e3 / (22.6e3 + a * 10e3) / ((R2 + R3) / (R1 + R2 + R3)) / SCALE / g
lo, nom, hi = spread(vp, [0.02, 0.0, 0.0137, GAIN + 0.004])
print(f"Pack present: {lo:.1f} .. {nom:.1f} .. {hi:.1f} V")
check("pack-present threshold, highest", hi, high=VMIN, unit="V", note="24s empty = 60 V")

# ------------------------------------------------------------------ 60 V / 50 V detectors (indicator, Ready to Move)
RTOP, RBOT, RHYS, RPU = 200e3, 9.31e3, 470e3, 100e3


def det(rt, rb, rh, vr, rp, vz, on, load=0.0):
    ref = 2.5 * vr
    if on:                                          # output low: threshold going up
        return ref * (1 + rt * RTOP * (1 / (rb * RBOT) + 1 / (rh * RHYS)))
    z = rh * RHYS + rp * RPU
    vs = 11.6 * vz - rp * RPU * load
    return ref * (1 + rt * RTOP * (1 / (rb * RBOT) + 1 / z)) - rt * RTOP * vs / z


T = [0.0022, 0.0145, 0.0145, 0.013, 0.016, 0.06]      # top 0.1 % + 25 ppm/K, others 1 % + 100 ppm/K; LM4040C 1.2 % up to 85 C + TLV1701 offset; zener 5 %
for load, name in ((8e-6, "voltage indicator"), (0.0, "Ready to Move light")):
    a = spread(lambda *k: det(*k, on=True), T)
    b = spread(lambda *k: det(*k, on=False, load=load), T)
    print(f"{name}: on at {a[0]:.1f} .. {a[1]:.1f} .. {a[2]:.1f} V, off at {b[0]:.1f} .. {b[1]:.1f} .. {b[2]:.1f} V")
    check(f"{name}: on, highest", a[2], high=60, unit="V", note="EV.5.7.3 / EV.6.2.7")
    check(f"{name}: off, lowest", b[0], low=50, unit="V", note="EV.5.7.3 / EV.6.2.7")
iz = lambda v: (v - 11.4) / 94e3
need = 11.6 / 100e3 + 75e-6 + (11.6 - 2.5) / 75e3
check("detector supply at 53 V over what it needs", iz(53) / need, low=1.1, unit="x")
ILED = 0.62 / 100
check("LED current at 55 V, external lamp of 8 red LEDs", (55 - 3 * 2.1 - 8 * 2.2 - 0.62) / 3.2e3 * 1e3, low=ILED * 1e3, unit="mA", note="the resistor leaves room for the current source")
for v in (VMAX, 120.0, 135.0):
    p = (v - ILED * 3.2e3 - 3 * 2.0 - 0.62) * ILED
    print(f"  LED current source at {v:g} V, lamp shorted: {p:.2f} W in Q (SOT-223), {ILED ** 2 * 1.6e3:.3f} W per 1.6 k, zener feed {((v - 11.6) / 94e3) ** 2 * 47e3:.3f} W per 47 k")
check("LED transistor junction at 120 V, 60 C air", 60 + (120 - ILED * 3.2e3 - 6 - 0.62) * ILED * 95, high=140, unit="C", note="RthJA 95 K/W taken for a few cm2 of copper")
iop = (55 - 1.2) / 66e3
check("optocoupler LED current at 55 V", iop * 1e3, low=0.7, unit="mA")
check("optocoupler pull-down margin", iop * 0.5 * 0.5 / (5 / 47e3), low=1.5, unit="x", note="CTR 50 % (lowest of any rank, ours is C) halved by age, against 47 k")
check("optocoupler series resistors at 135 V, each", ((135 - 1.2) / 66e3) ** 2 * 33e3, high=0.25, unit="W", note="1206, 0.25 W")

# ------------------------------------------------------------------ timers (74HC4060: f = 1 / (2.5 Rt Ct))
RCT = [0.012, 0.05, 0.10]                             # Rt, Ct (C0G 5 %), the chip (its curve is typical only: 10 % taken)
rtm = spread(lambda r, c, k: 1 / (2.5 * r * 24.3e3 * c * 1e-9 * k) / 16384, RCT)
print(f"Ready to Move light: {rtm[0]:.3f} .. {rtm[1]:.3f} .. {rtm[2]:.3f} Hz, 50 % duty by the last divider stage")
check("flash rate, lowest", rtm[0], low=0.75, unit="Hz", note="rule 0.66, specification 1 Hz +-25 %")
check("flash rate, highest", rtm[2], high=1.25, unit="Hz", note="rule 1.33")
tmo = spread(lambda r, c, k: 8192 * 2.5 * r * 26.7e3 * c * 10e-9 * k, RCT)
print(f"Precharge time limit: {tmo[0]:.2f} .. {tmo[1]:.2f} .. {tmo[2]:.2f} s")
tf = 100e3 * 1e-6
fil = (0.8 * tf * math.log(5 / (5 - 1.7)), tf * math.log(5 / (5 - 2.9)), 1.2 * tf * math.log(5 / (5 - 3.5)), 0.8 * tf * math.log(5 / 2.3), tf * math.log(5 / 1.9), 1.2 * tf * math.log(5 / 1.0))
print(f"Filter behind the comparators: rise {fil[0] * 1e3:.0f} .. {fil[1] * 1e3:.0f} .. {fil[2] * 1e3:.0f} ms, fall {fil[3] * 1e3:.0f} .. {fil[4] * 1e3:.0f} .. {fil[5] * 1e3:.0f} ms")
rcan = 3.9e3 * 270e-12
hold = (rcan * 0.93 * math.log(5 / (5 - 1.9)), rcan * math.log(5 / (5 - 2.9)), rcan * 1.07 * math.log(5 / (5 - 3.5)))
print(f"CAN repeater hold-off: {hold[0] * 1e9:.0f} .. {hold[1] * 1e9:.0f} .. {hold[2] * 1e9:.0f} ns")
late = 100e-9 * 1.07 * math.log(5 / (5 - 3.15)) + 20e-9          # R176 C173 to the highest threshold of U151, and U151
check("CAN hold-off over the longest echo", hold[0] * 1e9, low=250 + late * 1e9, unit="ns", note="TJA1051T/3 250 ns, the input filter, the gate")
early = 40e-9 + 100e-9 * 0.93 * math.log(5 / 3.15)
check("CAN shortest echo over the slowest block", early * 1e9, low=60, unit="ns", note="40 ns loop + filter, against D151, U152 (45 ns)")

# ------------------------------------------------------------------ precharge and discharge resistors
E92 = math.log(1 / (1 - res["ratio_nominal"]))
print("\nPrecharge (resistor outside the board, K1 contacts proven 5 A at 110 V DC, two poles in series)")
table = []
for c, r in ((5e-3, 100.0), (5e-3, 150.0), (20e-3, 47.0), (20e-3, 100.0)):
    t = E92 * r * c
    row = dict(C_mF=c * 1e3, R=r, t_s=t, t_max=t * 1.05 * 1.2, I_peak=VMAX / r, P_peak=VMAX ** 2 / r, E=0.5 * c * VMAX ** 2, E_max=0.5 * 1.2 * c * VMAX ** 2,
               E_fault=VMAX ** 2 / r * (tmo[2] + 0.05))
    table.append(row)
    print(f"  {c * 1e3:4.0f} mF {r:5.0f} ohm: {t:5.2f} s (with +20 % C, +5 % R {row['t_max']:5.2f}), peak {row['I_peak']:.2f} A {row['P_peak']:.0f} W, "
          f"{row['E']:.0f} J per precharge, {row['E_fault']:.0f} J if the output is shorted until the time limit")
check("precharge 5 mF, 100 ohm", table[0]["t_s"], low=1, high=3, unit="s")
check("precharge 20 mF, 47 ohm, slowest", table[2]["t_max"], high=tmo[0], unit="s", note="must end before the time limit")
hi_r = max(v["value"] for k, v in res.items() if isinstance(v, dict) and k.startswith("precharge end, worst case high")) / 100
check("precharge 20 mF, 47 ohm, slowest and highest threshold", -math.log(1 - hi_r) * 47 * 1.05 * 20e-3 * 1.2, high=tmo[0], unit="s", note="every tolerance against us")
check("precharge 20 mF, 47 ohm", table[2]["t_s"], low=1, high=3, unit="s")
check("relay K1 current, 47 ohm", table[2]["I_peak"] * 1.05, high=5, unit="A", note="G2RG-2A4: 5 A at 110 V DC, poles in series")
check("47 ohm resistor of 100 W, output shorted until the time limit", VMAX ** 2 / 47 / 100, high=4.3, unit="x", note="TE HSC100: 4.3 times rated power for 6 s, read from its overload curve")
print("Discharge to 60 V (EV.8.2.2: 5 s), relay NC contacts, no fuse")
dis = []
for c, r in ((5e-3, 470.0), (20e-3, 470.0), (20e-3, 330.0)):
    t = r * c * math.log(VMAX / 60)
    tm = 1.05 * r * 1.2 * c * math.log(VMAX / 60) + 0.02
    dis.append(dict(C_mF=c * 1e3, R=r, t_s=t, t_max=tm, P=VMAX ** 2 / r, I=VMAX / r, P120=120 ** 2 / r, E15=VMAX ** 2 / r * 15, E=0.5 * c * VMAX ** 2))
    print(f"  {c * 1e3:4.0f} mF {r:5.0f} ohm: {t:5.2f} s (worst {tm:5.2f}), {VMAX / r:.2f} A, {VMAX ** 2 / r:.1f} W steady at {VMAX} V, {120 ** 2 / r:.1f} W at 120 V, {VMAX ** 2 / r * 15:.0f} J in 15 s")
check("discharge 5 mF, 470 ohm, slowest", dis[0]["t_max"], high=5, unit="s")
check("discharge 20 mF, 330 ohm, slowest", dis[2]["t_max"], high=5, unit="s")
check("relay K2 contact current at 120 V, 330 ohm", 120 / 330, high=0.40, unit="A", note="G2RL-2 curve, ONE pole at 100 V; two in series, 60 V each, allow about 0.9 A")
for rp, rd in ((47, 330), (100, 470), (150, 470), (47, 470)):
    print(f"  discharge relay stuck closed: precharge stops at {rd / (rp + rd) * 100:.1f} % with {rp}/{rd} ohm", end="")
    print("" if rd / (rp + rd) > .905 else "  -> found by the time limit")
check("stuck discharge relay is found with 47/330 ohm", 330 * 1.05 / (330 * 1.05 + 47 * .95) * 100, high=90, unit="%")

# ------------------------------------------------------------------ supplies
print("\nSupplies")
imeas = 2 * 41 + 2.2
icp = 82 / 0.6                                       # VISO 82 mA (ISO1042 dominant 73, AMC1311 8, amplifier 1), 60 % efficiency (UCC12040 figure 6-?)
ican = 65 + 2
i5 = imeas + icp + ican + 5
print(f"  +5V: {i5:.0f} mA with both CAN sides dominant; from 12 V {i5 * 5 / 12 / 0.85:.0f} mA")
check("+5V load", i5, high=600, unit="mA", note="LMR16006X")
check("+5VS load (precharge logic)", 1.6 + 2.3 + 1.1 + 4 * 1.4 + 2, high=150, unit="mA", note="TPS7B6950; 14.4 V: %.2f W" % ((14.4 - 5) * 0.0126))
v5 = spread(lambda a, b, f: 0.765 * f * (1 + a * 54.9e3 / (b * 10e3)), [0.015, 0.015, 0.023])
check("+5V lowest", v5[0], low=4.7, unit="V"); check("+5V highest", v5[2], high=5.25, unit="V")
uv = spread(lambda a, b, v: 0.405 * v * (1 + a * 100e3 / (b * 6.2e3)), [0.015, 0.015, 0.02])
print(f"  shutdown circuit under-voltage: relays let go below {uv[0]:.2f} .. {uv[1]:.2f} .. {uv[2]:.2f} V")
check("under-voltage release, highest", uv[2], high=8.0, unit="V", note="GV200MA pulls in at 8.5 V, holds to 6.5 V")
check("under-voltage release, lowest", uv[0], low=6.5, unit="V")
check("coil switch current limit, lowest", 1.233 * 2000 / 499 * 0.86, low=3.6, unit="A", note="GV200MA pull-in 3.6 A")
check("lamp switch current limit, lowest", 1.233 * 2000 / 1650 * 0.8, low=0.75, unit="A", note="0.5 A lamp + 50 %")
t_off = 47e-6 / 4 * (14.4 - 6.5) / 0.3 + 0.012
check("relays open after the shutdown circuit", t_off * 1e3, high=50, unit="ms", note="GV200 release 12 ms; the board's own 10 uF holds the coils under 1 ms")
json.dump(dict(results=res, precharge=table, discharge=dis, timeout_s=tmo, rtm_hz=rtm, filter_s=fil, can_hold_s=hold), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "design_calc.json"), "w"), indent=1)
print(f"\n{len([1 for r in res.values() if isinstance(r, dict)])} limits checked, {len(bad)} missed: {', '.join(bad) or 'none'}")
sys.exit(1 if bad else 0)
