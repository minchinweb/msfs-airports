"""Z445 CPKC over Blackmud Creek: the CPKC Leduc Subdivision over Blackmud Creek, beside the QE2

Sourced (docs/edmonton-bridges/reference/Z445-cpkc-blackmud-creek NOTES.md, geometry.json):
  * plan: OSM, moved 0.2 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Google Street View, July 2026: one black through plate girder span with rounded ends, on concrete abutments
Assumed (flagged): floor depth. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z445", "CPKC over Blackmud Creek"
DATUM = 686.00
F = "Z445-cpkc-blackmud-creek"
LAT0, LON0 = 53.3796, -113.5192
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z445-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z445_cpkc_blackmud_creek"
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
        ways=[488355641, 37881821, -496367352],
        far=5.4,
        rail=(0.0,),
        off=0.2,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37881821, a0=-0.5, spans=(20.8,), t=(-2.5, 2.5), wd=5.0, level=(6.9, 6.85), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='BLACKST', dmax=1.1, clr=1.0, through=0.65, over=[(9.3, 5.0)]),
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
