"""Writes parts.toml from hardware/parts.py and the table below: python3 hardware/make_config.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parts  # noqa: E402

TH = "through-hole, soldered by hand after reflow"
X = {   # value: maker, height mm, more
    "PV 4A 1000V DC": ("Eaton Bussmann", 12.5, 'hand_solder = "axial fuse with two pins per end, not for reflow"', "PV-4A10-2P. gPV, 1000 V DC, breaks 50 kA. Pack plus: precharge current and measuring. Not at LCSC: Digi-Key, Mouser, RS"),
    "PV 6A 1000V DC": ("Eaton Bussmann", 12.5, 'hand_solder = "axial fuse with two pins per end, not for reflow"', "PV-6A10-2P. Vehicle plus: precharge resistor, Sevcon key, lights"),
    "PV 1A 1000V DC": ("Eaton Bussmann", 12.5, 'hand_solder = "axial fuse with two pins per end, not for reflow"', "PV-1A10-2P. The two minus wires; they carry milliamperes"),
    "G2RG-2A4 DC12": ("Omron", 26.5, f'power_w = 0.27\ntmax_c = 85\nhand_solder = "{TH}"', "two make contacts in series: 5 A at 110 V DC, 125 V DC at most (J142 page 1). Coil 0.8 W: a third is taken to leave through the pins, the rest through the case. The maker allows 70 C air at the relay"),
    "G2RL-2 DC12": ("Omron", 15.7, f'power_w = 0.13\ntmax_c = 100\nhand_solder = "{TH}"', "break contacts in series; curve: 0.4 A at 100 V DC for one pole"),
    "SHUTDOWN": ("Molex", 9.9, f'hand_solder = "{TH}"', "Micro-Fit 3.0, 2 x 2, 8.5 A. Plug 43025-0400"),
    "RELAYS": ("Molex", 9.9, f'hand_solder = "{TH}"', "Micro-Fit 3.0, 2 x 3. Plug 43025-0600"),
    "SIGNALS": ("Molex", 9.9, f'hand_solder = "{TH}"', "Micro-Fit 3.0, 2 x 6. Plug 43025-1200"),
    "LAMP": ("Molex", 9.9, f'hand_solder = "{TH}"', "Micro-Fit 3.0, 2 x 1. Plug 43025-0200"),
    "PACK": ("Molex", 12.8, f'hand_solder = "{TH}"', "Mini-Fit Jr 5566, 2 x 2, 9 A, 600 V: cannot enter a Micro-Fit plug. Plug 39-01-2040"),
    "VEHICLE": ("Molex", 12.8, f'hand_solder = "{TH}"', "Mini-Fit Jr, 2 x 3. Plug 39-01-2060"),
    "PRECHARGE R": ("Molex", 12.8, f'hand_solder = "{TH}"', "Mini-Fit Jr, 2 x 1. Plug 39-01-2020"),
    "SEVCON": ("Molex", 12.8, f'hand_solder = "{TH}"', "Mini-Fit Jr, 2 x 4. Plug 39-01-2080"),
    "AMC3330": ("Texas Instruments", 2.65, "power_w = 0.17\ntmax_c = 125", "8 mm creepage, reinforced, own isolated supply inside"),
    "UCC12040": ("Texas Instruments", 2.65, "power_w = 0.22\ntmax_c = 125", "3 kV, more than 8 mm creepage; loss at about 45 mA out, a bus dominant half the time"),
    "ISO1042": ("Texas Instruments", 2.65, "power_w = 0.13\ntmax_c = 125", "5 kV; bus half the time dominant, most of that power leaves in the terminators"),
    "AMC1311B": ("Texas Instruments", 2.8, "power_w = 0.08\ntmax_c = 125", "8.5 mm creepage"),
    "BSP89": ("Infineon", 1.8, "power_w = 0.36\ntmax_c = 140", "240 V. 0.36 W at 100.8 V with eight LEDs outside, 0.46 W with that lamp shorted, 0.67 W shorted at 135 V"),
    "TPS1H100A": ("Texas Instruments", 1.2, "power_w = 0.05\ntmax_c = 140", "coil or lamp at 0.5 A; 1.8 W for 75 ms at pull-in"),
    "TPS7B6950": ("Texas Instruments", 1.8, "power_w = 0.13\ntmax_c = 140", "14.4 V, 13 mA"),
    "LMR16006X": ("Texas Instruments", 1.1, "power_w = 0.18\ntmax_c = 125", "0.3 A out, 85 % with diode and coil"),
    "SS36": ("MDD", 2.3, "power_w = 0.09\ntmax_c = 125", None), "22uH": ("Sunlord", 4.0, "power_w = 0.03\ntmax_c = 125", None),
    "33k 1206": ("UNI-ROYAL", 0.6, "power_w = 0.076\ntmax_c = 125", "200 V, at 100.8 V"), "47k 1206": ("UNI-ROYAL", 0.6, "power_w = 0.042\ntmax_c = 125", "200 V, at 100.8 V"), "1.6k 1206": ("UNI-ROYAL", 0.6, "power_w = 0.062\ntmax_c = 125", "200 V"),
    "SMAJ24A": ("MDD", 2.3, "power_w = 0.02\ntmax_c = 125", "carries the LED current (0.16 W) when the outside lamp is missing"),
    "TJA1051T/3": ("NXP", 1.7, "power_w = 0.13\ntmax_c = 125", None), "LM2901B": ("Texas Instruments", 1.2, "power_w = 0.01\ntmax_c = 125", None), "TLV9064": ("Texas Instruments", 1.7, "power_w = 0.02\ntmax_c = 125", None), "TLV9062": ("Texas Instruments", 1.7, "power_w = 0.01\ntmax_c = 125", None),
    "SQD50P06-15L": ("Vishay", 2.4, "power_w = 0.03\ntmax_c = 150", "60 V, 15.5 mOhm"), "TPS3808G01": ("Texas Instruments", 1.45, "power_w = 0.001\ntmax_c = 125", None),
    "LTV-817S-C": ("Lite-On", 3.5, "power_w = 0.005\ntmax_c = 100", "wide pads, 8 mm between the two sides"),
}
for v in ("74HC74", "74HC14", "74HC00", "74HC32", "74HC4060"):
    X[v] = ("Nexperia", 1.75, "power_w = 0.005\ntmax_c = 125", None)
for v in ("BSS123", "BSS131", "MMBT3904", "TLV1701", "LM4040-2.5", "SMCJ24A", "BAT54", "BAT54C", "BAV99", "BZT52C12", "BZT52C24", "BZT52C5V1", "1N4148W", "ESDCAN24"):
    X[v] = (None, None, "power_w = 0.005\ntmax_c = 125", None)
# net voltages for the spacing check. The three sides float against each other: each gets an offset that puts every pair of sides at least
# 135 V apart (the highest voltage the motor can push into the vehicle side is about 120 V)
P0, V0 = 135, -270
N = {"GND": 0, "P_M": P0, "P_AGND": P0, "P_SNS": P0 + 1, "P_INP": P0 + 1, "P_DCO": P0 + 5, "P_HLDO": P0 + 3, "P_BATN": P0, "P_BATP": P0 + 101, "P_HV": P0 + 101, "P_D1": P0 + 76, "P_D2": P0 + 51, "P_D3": P0 + 26,
     "X_MID": P0 + 101,
     "V_M": V0, "V_AGND": V0, "V_SNS": V0 + 1, "V_INP": V0 + 1, "V_DCO": V0 + 5, "V_HLDO": V0 + 3, "V_BUSN": V0, "V_DISN": V0, "V_DISM": V0, "V_DISR": V0 + 135, "V_BUSP": V0 + 135, "V_HV": V0 + 135, "V_PRE": V0 + 135, "V_KEY": V0 + 135, "V_KEYM": V0 + 135,
     "V_D1": V0 + 101, "V_D2": V0 + 68, "V_D3": V0 + 34, "V_LEDP": V0 + 117, "V_LEDN": V0 + 117, "V_L1": V0 + 119, "V_L2": V0 + 121, "V_L3": V0 + 123, "V_L4": V0 + 129, "V_GI": V0 + 5, "V_SI": V0 + 1,
     "V_O1": V0 + 91, "V_OA2": V0 + 135, "V_OK2": V0 + 135,
     "V_SGND": V0, "V_5": V0 + 5, "V_CANH": V0 + 5, "V_CANL": V0 + 5, "V_CAN_T": V0 + 5, "V_TP": V0 + 3, "V_TN": V0 + 3, "V_AP": V0 + 3, "V_AN": V0 + 3, "V_THO": V0 + 5, "V_THR": V0 + 5, "V_SPARE": V0,
     "VSDC": 14, "+12V": 14, "SDC_*": 14, "GLV_*": 14, "COIL_?": 14, "LAMP?": 14, "+5V": 5, "+5VS": 5, "AUX_?": 14, "K?_*": 38, "BUCK_*": 14}
for k in "12":
    N |= {f"V_Z{k}": V0 + 12, f"V_ZF{k}": V0 + 73, f"V_REF{k}": V0 + 3, f"V_DIV{k}": V0 + 6, f"V_DH{k}": V0 + 70, f"V_ON{k}": V0 + 12}
LOGIC = ("PACK_* VEH_* PK_* VH_* CANH CANL CAN_T TXA TXB RXA RXB INH_? HOLD_? KEY_* THR_* LAMP_* LCHK RTM_Q RM_* TM_* TMR_MR TOUT nTOUT nHV60 OK_* OKF nOKF POR POR_* CLK nCLK nCLR RUN nRUN PLUS nPLUS nSET nTRIP STOP nSTOP "
         "VREF VMIN IN_* LIM_* LED_* ST_*").split()

out = ["# Written by hardware/make_config.py: edit that, not this."]
for v, t in parts.T.items():
    m, h, more, note = X.get(v, (None, None, None, None))
    out.append(f'\n[[part]]\nvalue = "{v}"\nmpn = "{t[0]}"')
    if m:
        out.append(f'manufacturer = "{m}"')
    if h:
        out.append(f"height_mm = {h}")
    if more:
        out.append(more)
    if note:
        out.append(f'note = "{note}"')
for v, note in (("M4", "bare hole, metal or nylon screw"), ("NO AUX", "solder bridge: close when the isolation relays have no auxiliary contacts"), ("KEY ALWAYS", "solder bridge: key without the vehicle controller"), ("120", "terminator, closed; cut it when this board is not the end of the bus")):
    out.append(f'\n[[part]]\nvalue = "{v}"\ndnp = true\nnote = "{note}"')
for n, u in N.items():
    out.append(f'\n[[net]]\nnet = "{n}"\nvoltage = {u}')
for n in LOGIC:
    out.append(f'\n[[net]]\nnet = "{n}"\nvoltage = 5')
open(os.path.join(HERE, "..", "parts.toml"), "w").write("\n".join(out) + "\n")
print(f"parts.toml: {len(parts.T)} parts, {len(N) + len(LOGIC)} net entries")
