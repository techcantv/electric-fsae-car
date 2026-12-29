"""fw/src/pins.h against hardware/pins.py (what the schematic is wired from), and the ADC channels in hw.c against the same table."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "hardware"))
from pins import PINS  # noqa: E402

text = open(os.path.join(HERE, "..", "src", "pins.h")).read()
code = {n: f"P{p}{b}" for n, p, b in re.findall(r"PIN\((\w+), ([A-G]), (\d+)\)", text)}
sheet = {n: v[0] for n, v in PINS.items()}
fixed = {"SWDIO", "SWCLK", "SWO", "BOOT0", "NRST", "OSC_IN", "OSC_OUT"}                    # not touched by the firmware
bad = [f"{n}: firmware {code.get(n)}, board {p}" for n, p in sheet.items() if n not in fixed and code.get(n) != p]
bad += [f"{n}: not on the board" for n in code if n not in sheet]
hw = open(os.path.join(HERE, "..", "src", "hw.c")).read()
order = {1: ["APPS1_AD", "APPS1_VS", "BP1_AD", "BP2_AD", "BPREF_AD", "HV_AD", "IS_FAN_AD", "IS_BB_AD", "PACK_AD"],
         2: ["APPS2_AD", "APPS2_VS", "THR_RB", "NTC1_AD", "NTC2_AD", "V12_AD", "IS_PUMP_AD", "IS_SP_AD"]}
for k, names in order.items():
    seq = [int(v) for v in re.search(rf"seq{k}\[\w+\] = \{{ ([\d, ]+) \}}", hw)[1].split(",")]
    for n, ch in zip(names, seq):
        if f"ADC{k}_IN{ch}" not in PINS[n][2].split(" / ")[0]:
            bad.append(f"{n}: firmware ADC{k} channel {ch}, table says {PINS[n][2]}")
print("\n".join(bad) or f"pins: {len(code)} firmware pins agree with the board")
sys.exit(bool(bad))
