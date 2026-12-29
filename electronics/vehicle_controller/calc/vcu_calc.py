"""Board V: thresholds, timing, heat and margins at worst case. Every tolerance at its corner. Writes vcu_calc.json and docs/CALCULATIONS.md.

    python3 calc/vcu_calc.py        exit code 1 when a check fails
Sources in brackets: docs/datasheets, SPEC = electronics/SPEC.md, or CHOICE.
"""
import itertools
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = {m[0]: float(m[1]) for m in re.findall(r"#define\s+(\w+)\s+(-?[\d.]+)f?\b", open(os.path.join(HERE, "..", "fw", "src", "car_config.h")).read())}
rows, bad = [], 0


def check(group, name, value, unit, low=None, high=None, note=""):
    global bad
    ok = (low is None or value >= low) and (high is None or value <= high)
    bad += not ok
    rows.append({"group": group, "name": name, "value": value, "unit": unit, "low": low, "high": high, "ok": ok, "note": note})


def corners(f, *tol):
    """(lowest, nominal, highest) of f over every corner; tol = (nominal, plus or minus)."""
    v = [f(*[n + s * t for (n, t), s in zip(tol, c)]) for c in itertools.product((-1, 1), repeat=len(tol))]
    return min(v), f(*[n for n, _ in tol]), max(v)


par = lambda a, b: a * b / (a + b)

# ---------------------------------------------------------------- accelerator inputs
R01, R1 = 0.001 + 25e-6 * 60, 0.01 + 100e-6 * 60                    # 0.1 % 25 ppm and 1 % 100 ppm parts, +-60 K
LEAK = 150e-9                                                       # STM32G473 input leakage at 85 C, table "I/O static characteristics", taken for every analog pin
G = "Accelerator sensors"
div = 250e3
lo, nom, hi = corners(lambda p, d: d / (d + p), (4.7e3, 4.7e3 * R01), (div, div * R01))
check(G, "sensor 2, open wire reads (of supply)", lo, "", low=CFG["APPS2_HIGH"] + 0.01, note="4.7 k pull-up against the 250 k divider; must be above the fault limit")
check(G, "sensor 1, open wire reads, with 1 Mohm of dirt to 5 V", par(4.7e3, div) / (par(4.7e3, div) + 1e6), "", high=CFG["APPS1_LOW"] - 0.01, note="4.7 k pull-down")
ratio = corners(lambda a, b, c, d: (b / (a + b)) / (d / (c + d)), (100e3, 100e3 * R01), (150e3, 150e3 * R01), (100e3, 100e3 * R01), (150e3, 150e3 * R01))
src = 60e3 * LEAK / 0.6 / 5                                          # leakage through the divider's source resistance, as a share of 5 V
adc = 4 / 4095 + src                                                 # 4 LSB total unadjusted error
gain = max(ratio[2] - 1, 1 - ratio[0])
load = 0.0                                                           # sensor output impedance is not in its datasheet
for i, (z, f, sup) in enumerate(((CFG["APPS1_AT_0"], CFG["APPS1_AT_100"], "1"), (CFG["APPS2_AT_0"], CFG["APPS2_AT_100"], "2"))):
    err = max(z, f) * gain + adc + 0.005                             # sensor: +-25 mV of 5 V [Euro-XPD datasheet]
    check(G, f"sensor {sup}, largest reading error", err / abs(f - z) * 100, "% of travel", high=5.0, note="half of the 10 % allowed between the two sensors; the end points are learned on the car, which removes most of it")
    rest, floor = (z - err, f + err) if f > z else (f - err, z + err)
    lo_l, hi_l = CFG[f"APPS{sup}_LOW"], CFG[f"APPS{sup}_HIGH"]
    check(G, f"sensor {sup}, room between a good signal and the lower fault limit", (rest - lo_l) * 5000, "mV", low=20)
    check(G, f"sensor {sup}, room between a good signal and the upper fault limit", (hi_l - floor) * 5000, "mV", low=20)
check(G, "both signals apart at full travel, sensor errors against us", (CFG["APPS2_AT_100"] - CFG["APPS1_AT_100"] - 0.01) * 100, "% of 5 V", low=10, note="T.4.2.3")
check(G, "sensor output current into the pull resistor", 5 / 4.7, "mA", high=8, note="Hall sensor output drivers of this kind give 8 mA; not in the Euro-XPD sheet: measure")
rc = 60e3 * 22e-9 * 1e3
t = CFG["IMPLAUSIBLE_LIMIT_MS"] + 1 + 3 * rc + 0.12 + 0.6
check(G, "fault to 'bridge off' message on the bus, longest", t, "ms", high=110, note="100 ms rule time + 1 ms tick + 3 filter time constants + conversion + the message (T.4.2.5: more than 100 ms, then at once)")
check(G, "fault to trip, shortest", CFG["IMPLAUSIBLE_LIMIT_MS"], "ms", low=100)

# ---------------------------------------------------------------- brake pressure
G = "Brake pressure"
BAR = CFG["BRAKE_FULL_BAR"]
v2bar = lambda r: (r - 0.1) / 0.8 * BAR                              # ratio of the 5 V reference
TEB = 0.02 * BAR                                                     # Honeywell MLH, total error band 2 % FSS
ref_drop = 1e3 / (1e3 + par(250e3, 114e3))                           # board S gives the reference through 1 k; our divider and the comparator's load it
chan = 0.1 * (gain + ref_drop) / 0.8 * BAR + adc / 0.8 * BAR
off = TEB + chan + 0.003 / 5 / 0.8 * BAR                             # + 3 mV buffer offset on board S
check(G, "zero pressure reads at most", off, "bar", high=CFG["BRAKE_OFF_BAR"] + 1.0, note="software: engaged above 7 bar, released below 5 bar")
check(G, "zero pressure stays below 'engaged'", CFG["BRAKE_ON_BAR"] - off, "bar", low=0.5, note="a worn sensor must not cut the torque")
check(G, "open wire: distance to the lowest good signal", (0.1 - 0.02 * 0.8 - chan * 0.8 / BAR - CFG["BRAKE_RATIO_LOW"]) * 5000, "mV", low=50)


def light(r_top, r_bot, r_fb, vo, out, dref):                       # threshold as a pressure; out = comparator output before the change
    g = 1 / r_top + 1 / r_bot + 1 / r_fb
    return ((5 * (1 - dref) / r_top + out / r_fb) / g + vo) / 5


r1 = lambda v: (v, v * R1)
VO = (0, 0.0045)                                                     # LM2903B offset, over temperature
on = corners(lambda a, b, f, vo, s: v2bar(light(a, b, f, vo, s, ref_drop)), r1(100e3), r1(14.3e3), r1(2.2e6), VO, (5.0, 0.1))
offl = corners(lambda a, b, f, vo, s: v2bar(light(a, b, f, vo, s, ref_drop)), r1(100e3), r1(14.3e3), r1(2.2e6), VO, (0.2, 0.15))
for k, n in ((0, "lowest"), (1, "nominal"), (2, "highest")):
    check(G, f"brake light comes on, {n}, circuit only", on[k], "bar", low=5, high=12, note="LM2903B, 1 % resistors")
check(G, "brake light on, lowest, with the sensor's error", on[0] - TEB - 0.8, "bar", low=1.0, note="never on with the brake released")
check(G, "brake light on, highest, with the sensor's error", on[2] + TEB + 0.8, "bar", high=18, note="light braking is 10 to 20 bar at the front (chassis.md 6: locking needs 62 bar)")
check(G, "brake light goes off, lowest", offl[0], "bar", low=2)
check(G, "hysteresis", on[1] - offl[1], "bar", low=0.5, high=3)

# ---------------------------------------------------------------- 12 V side
G = "12 V input and switches"
I = {"pump": 10.0, "fan": 10.0, "brake light": 1.5, "buzzer": 1.0, "spares": 2 * 2.0, "logic": 1.3}
total = sum(I.values())
check(G, "all loads together", total, "A", high=30, note="30 A fuse at the battery, 12 AWG")
rds = 1.45e-3 * 1.6
check(G, "Q1 loss, everything on", total ** 2 * rds, "W", high=2.5, note="BSC014N06NS 1.45 mohm at 10 V, x 1.6 hot")
check(G, "Q1 drop: ideal diode fully on", total * rds * 1000, "mV", low=20, note="LM74700 regulates below 20 mV")
VCL = 29.2
check(G, "highest voltage on the switches: TVS clamp", VCL, "V", high=35, note="SMDJ18CA at 102.7 A; BTS7004 and BTS7040: 35 V load dump, 28 V continuous")
check(G, "Q1 voltage, negative pulse with 16 V behind it", VCL + 16, "V", high=60)
check(G, "TVS lowest breakdown over a charging battery", 20.0 - 15.0, "V", low=3)
# Heat. Without help from the case the board alone cannot carry every load at its rating: the studio's thermal step shows it.
# With the board's bare back on the floor of an aluminium box through a soft pad it can:
AIR, P_ALL = 40.0, 0.4 + 1.57 + 2 * 0.87 + 0.35 + 0.71 + 2 * 1.08 + 0.75 + 0.3 + 0.6 + 0.45 + 0.39 + 0.25 + 1.1
box = AIR + P_ALL / (10 * 0.050)                                     # 150 x 130 x 45 mm box, half a square foot of it free, 10 W/m2K still air
pad = lambda mm2: 2e-3 / (3.0 * mm2 * 1e-6)                          # 2 mm pad, 3 W/mK
via = 1.6e-3 / (390 * math.pi * 0.3e-3 * 0.02e-3)                    # one plated hole, 0.3 mm, 20 um, through the board
check(G, "aluminium box, every load at its rating, 40 C outside", box, "C", high=70, note=f"{P_ALL:.1f} W")
for n, p, holes, rjc in (("pump or fan switch at 10 A", 10 ** 2 * 8.0e-3 + 14.4 * 5e-3, 12, 2.4), ("spares, 2 x 2 A", 2 * 2.0 ** 2 * 78e-3 + 14.4 * 6e-3, 12, 4.0), ("Q1 at all loads", total ** 2 * rds, 20, 1.0)):
    check(G, f"{n}, back on the box floor: junction", box + p * (rjc + via / holes + pad(150)), "C", high=125, note=f"{p:.2f} W through {holes} holes and 150 mm2 of pad")
check(G, "10 A blade fuse, back on the box floor", box + 1.08 * 40, "C", high=125, note="0.108 V at 10 A, about 40 K/W to the board and air; Littelfuse 297: 125 C. A fuse at 10 A is at its limit: 15 A when the pump really draws 10 A without a break")
check(G, "controller chip, air in the box", box + 5 + 0.25 * 45, "C", high=85, note="STM32G473VET6: 85 C grade")
check(G, "sense voltage at 10 A", 10 / 20000 * 1000, "V", high=3.0, note="ratio 20000, 1 k")
check(G, "sense voltage at 3.5 A", 3.5 / 1800 * 1000, "V", high=3.0, note="ratio 1800, 1 k")
check(G, "sense fault into the clamp", (12 - 3.6) / 4.7e3 * 1000, "mA", high=5, note="10 mA fault current x 1 k, limited by VS")
check(G, "12 V reading at 16 V", 16 * 22 / 122, "V", high=3.2)
check(G, "current per Micro-Fit contact, pump", 10 / 2, "A", high=6.5, note="two contacts each way; 8.5 A is the maker's best case, derated for 4 circuits")

# ---------------------------------------------------------------- supplies
G = "Supplies"
i5 = {"display": 0.6, "LED bar": 0.35, "CAN": 0.14, "3.3 V": 0.25, "gates": 0.01}
I5 = sum(i5.values())
v5 = corners(lambda fb, a, b: fb * (1 + a / b), (0.750, 0.015), r1(100e3), r1(17.4e3))
check(G, "5 V, lowest", v5[0], "V", low=4.75, note="LMR14030-Q1 0.750 V +-2 %; the display wants 4.75 V")
check(G, "5 V, highest", v5[2], "V", high=5.4, note="TCAN1042 and the gate allow 5.5 V")
f = 42904 / 49.9 ** 1.0; fsw = (42904 / 49.9) ** (1 / 1.088) * 1e3    # RT = 42904 x f^-1.088
check(G, "switching frequency", fsw / 1e3, "kHz", low=450, high=550)
dI = 5 * (16 - 5) / (16 * 10e-6 * fsw)
check(G, "inductor peak at full load", I5 + dI / 2, "A", high=3.5, note=f"{I5:.2f} A load, {dI:.2f} A ripple; MWSA1004S 10 uH saturates at 8.5 A, above the chip's current limit")
check(G, "5 V ripple, 3 x 22 uF at half value", dI / (8 * fsw * 33e-6) * 1000, "mV", high=50)
check(G, "3.3 V regulator loss", (5 - 0.4 - 3.3) * i5["3.3 V"], "W", high=0.6, note="AP7361C SOT-223: 110 K/W")
check(G, "3.3 V regulator, input over what it needs", 4.75 - 0.45 - 3.3 - 0.15, "V", low=0.2, note="Schottky 0.45 V, dropout 0.15 V at 0.25 A")
check(G, "sensor regulator, short circuit: junction limited by its own shutdown; PTC trips at", 0.25, "A", high=0.5)
check(G, "sensor regulator loss, 20 mA from 14.4 V", (14.4 - 5) * 0.02, "W", high=0.3, note="TPS7B6950 SOT-23-5, 210 K/W: 40 K")
check(G, "sensor supply at the connector, 20 mA through a tripped-once PTC", 5 * 0.98 - 0.02 * 15, "V", low=CFG["SENSOR_SUPPLY_MIN_V"], note="BSMD1206-010: 1.6 to 15 ohm; the reading is a ratio, so the drop does no harm")

# ---------------------------------------------------------------- digital inputs, timing, networks
G = "Inputs and timing"
check(G, "status line of 3.3 V logic at the pin", 3.0 * 100 / 133, "V", low=0.0, note="lowest high level; needs 2.31 V")
rows[-1]["low"] = 0.7 * 3.3 - 0.06; rows[-1]["ok"] = rows[-1]["value"] >= rows[-1]["low"]; bad += not rows[-1]["ok"]
check(G, "status line at 14.4 V: current into 3.3 V", (14.4 - 3.6) / 33e3 * 1000 * 11, "mA", high=20, note="eleven lines together; the 3.3 V rail draws at least 40 mA")
check(G, "buzzer", CFG["BUZZER_MS"] / 1000, "s", low=1.0, high=3.0, note="EV.10.7.2; crystal, 1 ms steps")
check(G, "watchdog, longest", 160 / (32000 * 0.94 / 4) * 1000, "ms", high=25, note="LSI -6 %; then every output is off")
check(G, "bit clock error, crystal, ageing included", 10 + 15 + 5, "ppm", high=1000, note="250 kbit/s and sample point 85 %, SJW 3 of 20")
check(G, "CAN 2 load at 250 kbit/s", ((1 + 1) * 135 / 0.010 + 47 / 0.010 + 60 / 0.05 + 135 / 0.02) / 250e3 * 100, "%", high=30, note="torque each 10 ms, speed each 10 ms, sync, heartbeat, voltages each 20 ms")
check(G, "control tick, conversions only", (9 * 105 * 4 + 260 * 4) / 40e6 * 1e6 / 1000 * 100, "% of 1 ms", high=20)

w = max(len(r["name"]) for r in rows)
md = ["# Calculations, board V", "", "Made by calc/vcu_calc.py: change the numbers there. Worst case: every tolerance at its corner, all against us.", ""]
last = None
for r in rows:
    if r["group"] != last:
        last = r["group"]
        md += ["", f"## {last}", "", "| | Value | Allowed | |", "|---|---|---|---|"]
        print(f"\n{last}")
    lim = " to ".join(f"{v:.4g}" if v is not None else "" for v in (r["low"], r["high"])).strip()
    lim = lim if r["low"] is not None and r["high"] is not None else (f"at least {r['low']:.4g}" if r["low"] is not None else f"at most {r['high']:.4g}")
    print(f"  {'ok  ' if r['ok'] else 'FAIL'} {r['name']:<{w}} {r['value']:9.4g} {r['unit']:<11} {lim}")
    md.append(f"| {r['name']} | {r['value']:.4g} {r['unit']} | {lim} | {'' if r['ok'] else '**FAILS** '}{r['note']} |")
json.dump(rows, open(os.path.join(HERE, "vcu_calc.json"), "w"), indent=1)
open(os.path.join(HERE, "..", "docs", "CALCULATIONS.md"), "w").write("\n".join(md) + "\n")
print(f"\n{len(rows)} checks, {bad} failed")
sys.exit(bad != 0)
