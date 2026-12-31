"""Z470 CN trestle west of Crozier Avenue: the CN Westlock Subdivision over a farm lane and a stream, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z470-cn-west-of-crozier-avenue NOTES.md, geometry.json):
  * plan: OSM, moved 0.75 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: the shadow shows open bents about 4 m apart and a wider bay over the lane
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z470", "CN trestle west of Crozier Avenue"
DATUM = 660.00
F = "Z470-cn-west-of-crozier-avenue"
LAT0, LON0 = 53.6842, -113.5409
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z470-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z470_cn_crozier_west"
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
        ways=[27209465, 37808340, 37808339],
        far=5.4,
        rail=(0.0,),
        off=0.75,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37808340, a0=0.3, spans=(*[4.2167] * 6, 6.30, *[3.9750] * 4,), t=(-2.1, 2.1), wd=4.2, level=(11.85, 11.7), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(28.4, 2.5)], draw=timber_deck, timber=dict(refuge=False, deep=[(25.3, 31.6, 0.7)])),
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
