"""Z444 CPKC over 13 Avenue: the CPKC Leduc Subdivision over 13 Avenue NW (Alberta 85134-1, 2003)

Sourced (docs/edmonton-bridges/reference/Z444-cpkc-13-avenue NOTES.md, geometry.json):
  * plan: OSM, moved 0.8 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Alberta Structure-Export.csv: one 31.8 m span, 5.9 m wide
  * Google Street View, June 2023: one black through plate girder span on concrete walls
Assumed (flagged): floor depth. The concrete retaining walls beside 13 Avenue are not drawn.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z444", "CPKC over 13 Avenue"
DATUM = 673.00
F = "Z444-cpkc-13-avenue"
LAT0, LON0 = 53.4414, -113.4862
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z444-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z444_cpkc_13_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 110.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-816994729, 23245771, 428668019],
        far=5.4,
        rail=(0.0,),
        off=0.75,
        app=(60.0, 60.0),
    ),
}
YH = {"under": [1280071708]}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=23245771, a0=0.6, spans=(31.8,), t=(-2.95, 2.95), wd=5.9, level=(9.6, 9.55), rail=(0.0,), lamps=0.0, lanes=1, ab='85134-1', skew=0.0, n=2, cols=[], gsw='BLACKST', dmax=1.1, clr=4.5, through=1.45),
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
