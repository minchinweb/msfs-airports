"""Z469 CN over Township Road 542A: the CN Westlock Subdivision over Township Road 542A, a black timber trestle

Sourced (docs/edmonton-bridges/reference/Z469-cn-sturgeon-valley-road NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 1 m LiDAR
  * Google Street View, April 2026: black timber trestle, two braced towers beside the road, a handrail with pipe rails on the northwest side, clearance sign 4.2 m
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z469", "CN over Township Road 542A"
DATUM = 674.00
F = "Z469-cn-sturgeon-valley-road"
LAT0, LON0 = 53.6706, -113.5707
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z469-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z469_cn_township_road_542a"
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
        ways=[-37806760, 27209464, 27209465],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=27209464, a0=-1.5, spans=(5.70, 3.80, 6.75, 4.00, 4.75,), t=(-2.7, 2.7), wd=5.4, level=(7.05, 7.0), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(10.8, 3.0)], draw=timber_deck, timber=dict(refuge=False, rail=(1,))),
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
