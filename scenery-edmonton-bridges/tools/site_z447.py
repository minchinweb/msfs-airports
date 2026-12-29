"""Z447 CPKC over Bigstone Creek: the CPKC Leduc Subdivision over Bigstone Creek, northwest of Wetaskiwin

Sourced (docs/edmonton-bridges/reference/Z447-cpkc-bigstone-creek NOTES.md, geometry.json):
  * plan: OSM, moved 1.7 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Google Street View, May 2026: dark plate girders about 2 m deep with an open timber deck, concrete abutments with wing walls, pipe handrails
  * satellite view: deck about 50 m long, the end of a pier near the middle
Assumed (flagged): two equal spans (trees hide the middle), pier size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from railspan import open_girders

CODE, TITLE = "Z447", "CPKC over Bigstone Creek"
DATUM = 748.00
F = "Z447-cpkc-bigstone-creek"
LAT0, LON0 = 53.0385, -113.4357
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z447-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z447_cpkc_bigstone_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 140.0
SIM_LOW = (
    1.1,
    4.0,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[98548222, 98550033, -1334631342],
        far=5.4,
        rail=(0.0,),
        off=1.7,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=98550033, a0=4.0, spans=(25.8, 25.8), t=(-2.6, 2.6), wd=5.2, level=(9.65, 9.7), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=1.0, draw=open_girders, steel=dict(depth=2.1), over=[(21.5, 4.0)]),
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
