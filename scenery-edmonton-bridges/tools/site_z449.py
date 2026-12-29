"""Z449 CPKC over Whitemud Creek: the CPKC Breton Subdivision, drawn as a timber trestle

Sourced (docs/edmonton-bridges/reference/Z449-cpkc-whitemud-creek NOTES.md, geometry.json):
  * plan: OSM, moved 0.5 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * satellite view: dark deck over open water
Assumed (flagged): the structure type, bent count and spacing, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z449", "CPKC over Whitemud Creek"
DATUM = 706.00
F = "Z449-cpkc-whitemud-creek"
LAT0, LON0 = 53.2577, -113.6498
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z449-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z449_cpkc_whitemud_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 90.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[98249985, 98250118, 98248585],
        far=5.4,
        rail=(0.0,),
        off=0.5,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=98250118, a0=0.3, spans=(4.50, 4.50, 4.50, 4.50, 4.50,), t=(-2.1, 2.1), wd=4.2, level=(6.5, 6.45), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, draw=timber_deck, timber=dict(refuge=False), over=[(11.6, 4.0)]),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
