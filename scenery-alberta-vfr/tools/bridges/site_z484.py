"""Z484 CN bridge east of Onoway, west: the CN Sangudo Subdivision over a creek, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z484-cn-east-of-onoway-west NOTES.md, geometry.json):
  * plan: OSM, moved 2.1 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: pale ballasted deck over the creek at the east end of the line that OSM marks as a bridge; the west end is on fill
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z484", "CN bridge east of Onoway, west"
DATUM = 681.00
F = "Z484-cn-east-of-onoway-west"
LAT0, LON0 = 53.7087, -114.0429
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z484-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z484_cn_onoway_east_1"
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
        ways=[97068714, 97068400, 97069133],
        far=5.4,
        rail=(0.0,),
        off=2.1,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97068400, a0=44.7, spans=(*[4.3714] * 7,), t=(-2.5, 2.5), wd=5.0, level=(5.05, 5.05), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(60.0, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
