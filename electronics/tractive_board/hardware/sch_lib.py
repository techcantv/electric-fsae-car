"""This board's configuration of Product Studio's schematic library (npi.sch)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if os.environ.get("NPI_HOME") and os.environ["NPI_HOME"] not in sys.path:
    sys.path.insert(0, os.environ["NPI_HOME"])
try:
    import npi.sch as _npi
except ImportError as e:
    raise SystemExit(f"sch_lib.py: cannot load npi.sch ({e}): run this from Product Studio, or set PYTHONPATH to its folder") from None

# Four grounds that never meet: GND = 12 V side (chassis), P_M = pack minus, V_M = vehicle minus behind its fuse, V_SGND = the Sevcon's B- pin
_npi.configure(project="tractive_board", company="FSAE EV", generator="hardware/gen_sch.py", paper="A3", lib="tract",
               lib_dir=os.path.join(HERE, "lib"), lib_descr="FSAE EV tractive board: project symbols and footprints",
               power={"GND": "power:GND", "P_M": "power:GNDA", "V_M": "power:GNDPWR", "V_SGND": "power:GNDS", "+5V": "power:+5V", "+5VS": "power:+5VA",
                      "+12V": "power:+12V", "VSDC": "power:VDC", "V_5": "power:+5VL"})

from npi.sch import *  # noqa: E402,F401,F403
from npi.sch import CONFIG, POWER_SYMBOLS, _find  # noqa: E402,F401

# The library writes a ground symbol's name under it only for power:GND, and an inverter's value over its body: put both right
from npi.sch.lib import Sheet as _S  # noqa: E402

_geo = _S._geometry


def _geometry(self, rec, x, y):
    by_pos, pos_of, (fx, fy, just) = _geo(self, rec, x, y)
    if rec["prefix"] == "#PWR" and rec["lib_id"] in ("power:GNDA", "power:GNDPWR", "power:GNDS"):
        fy = y + (-1 if rec["rot"] == 180 else 1) * 5.08 - 2.54
    if rec["lib_id"] == "74xx:74HC14" and rec["unit"] < 7:
        fy -= 2.54
    return by_pos, pos_of, (fx, fy, just)


_S._geometry = _geometry
