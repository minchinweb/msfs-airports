"""Z477 CN over Township Road 564: the CN Coronado Subdivision over Township Road 564, a black timber trestle with a deep beam span over the road

Sourced (docs/edmonton-bridges/reference/Z477-cn-township-road-564 NOTES.md, geometry.json):
  * plan: OSM, moved 0.5 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, May 2026: black timber trestle, one longer span of deep beams over the road, bents about 3.2 m apart beside it
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z477", "CN over Township Road 564"
DATUM = 640.00
F = "Z477-cn-township-road-564"
LAT0, LON0 = 53.8618, -113.3048
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z477-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z477_cn_township_road_564"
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
        ways=[-97794835, 97791451, 97792656],
        far=5.4,
        rail=(0.0,),
        off=0.5,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97791451, a0=0.0, spans=(3.20, 3.10, 3.20, 3.20, 3.00, 10.70, 3.10, 3.30, 3.30, 3.30, 4.10,), t=(-2.1, 2.1), wd=4.2, level=(7.62, 7.57, 7.4), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(21.0, 4.3)], draw=timber_deck, timber=dict(refuge=False, deep=[(15.7, 26.4, 1.1)])),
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
