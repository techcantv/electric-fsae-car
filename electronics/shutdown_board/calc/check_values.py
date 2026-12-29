"""The numbers of thresholds.py against the schematic: every value the calculation uses must stand on the right nets.

    python3 calc/check_values.py hardware/fsae_ev_shutdown_board/fsae_ev_shutdown_board.kicad_sch
"""
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sch = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "hardware", "fsae_ev_shutdown_board", "fsae_ev_shutdown_board.kicad_sch")
subprocess.run([sys.executable, os.path.join(HERE, "thresholds.py")], check=True, stdout=subprocess.DEVNULL)
with tempfile.TemporaryDirectory() as t:
    f = os.path.join(t, "n.xml")
    subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "kicadxml", "-o", f, sch], check=True, capture_output=True)
    r = ET.parse(f).getroot()
val = {c.get("ref"): c.findtext("value") for c in r.iter("comp")}
pins = {}
for n in r.iter("net"):
    for q in n.iter("node"):
        pins.setdefault(q.get("ref"), set()).add(n.get("name").lstrip("/"))
between = {}
for ref, nets in pins.items():
    if re.match(r"[RC]\d", ref) and len(nets) == 2:
        between.setdefault((ref[0], frozenset(nets)), []).append(val[ref])
WANT = [("R", "+5VB", "LIM_P_A", ["37.4k 0.1%"]), ("R", "LIM_P_A", "GND", ["10k 0.1%"]), ("R", "LIM_P_A", "BRAKE_N", ["1M"]), ("R", "+5VB", "LIM_P_B", ["37.4k 0.1%"]), ("R", "LIM_P_B", "GND", ["10k 0.1%"]),
        ("R", "LIM_P_B", "BRAKE_N", ["1M"]), ("R", "+5VB", "LIM_IH_A", ["11.8k 0.1%"]), ("R", "LIM_IH_A", "LIM_IL_A", ["26.7k 0.1%"]), ("R", "LIM_IL_A", "GND", ["11.8k 0.1%"]), ("R", "LIM_IH_A", "IA_N", ["1M"]),
        ("R", "+5VB", "LIM_IH_B", ["23.2k 0.1%"]), ("R", "LIM_IH_B", "LIM_IL_B", ["3.57k 0.1%"]), ("R", "LIM_IL_B", "GND", ["23.2k 0.1%"]), ("R", "LIM_IH_B", "IB_N", ["4.7M"]),
        ("R", "+5VB", "W_IH", ["1k"]), ("R", "W_IH", "W_PH", ["1.5k"]), ("R", "W_PH", "W_PL", ["45.3k"]), ("R", "W_PL", "W_IL", ["1.5k"]), ("R", "W_IL", "GND", ["1k"]),
        ("R", "+5VB", "BRAKE_N", ["10k"]), ("R", "+5VB", "IA_N", ["10k"]), ("R", "+5VB", "IB_N", ["10k"]),
        ("R", "OSC_X", "OSC_R", ["73.2k"]), ("R", "OSC_X", "OSC_S", ["150k"]), ("C", "OSC_X", "OSC_C", ["100nF C0G"]),
        ("R", "+5VM", "BMS_OK_IN", ["2.2k"]), ("R", "+5VM", "WM_H", ["10k"]), ("R", "WM_H", "WM_L", ["13.3k"]), ("R", "WM_L", "GND", ["10k"]),
        ("R", "IMD_OK_IN", "GND", ["1.2k 1206"]), ("R", "IMD_OK_IN", "S_I", ["47k"]), ("R", "S_I", "GND", ["22k"]), ("R", "+12VP", "WI_H", ["75k"]), ("R", "WI_H", "WI_L", ["16.5k"]),
        ("R", "WI_L", "GND", ["8.06k"])]
for k in "AB":
    WANT += [("R", f"DEMAND_{k}", f"TIMER_{k}", ["1M 0.1%"]), ("C", f"TIMER_{k}", "GND", ["100nF C0G"] * 4), ("R", "+5VB", f"LIM_T_{k}", ["10k 0.1%"]), ("R", f"LIM_T_{k}", "GND", ["19.6k 0.1%"])]
for p in ("P1", "P2", "IA", "IB"):
    WANT += [("R", f"SIG_{p}", f"S_{p}", ["10k"]), ("R", f"SIG_{p}", "GND", ["100k"]), ("C", f"S_{p}", "GND", ["100nF"])]
for k in "BIML":
    WANT.append(("R", "+12VP", f"PRE5_{k}", ["100 1W"]))
wrong = 0
for t, a, b, v in WANT:
    got = between.get((t, frozenset((a, b))), [])
    if sorted(got) != sorted(v):
        wrong += 1
        print(f"WRONG {t} {a} - {b}: calculation {v}, schematic {got}")
print(f"{len(WANT)} values checked against the netlist, {wrong} wrong")
raise SystemExit(1 if wrong else 0)
