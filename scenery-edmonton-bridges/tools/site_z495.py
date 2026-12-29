"""Z495 CN bridge west of Sangudo 5: the CN Sangudo Subdivision over a small stream west of Sangudo, a short timber trestle

Sourced (docs/edmonton-bridges/reference/Z495-cn-sangudo-bridge-5 NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 1 m LiDAR
  * satellite view: a short opening under the track
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z495", "CN bridge west of Sangudo 5"
DATUM = 691.00
F = "Z495-cn-sangudo-bridge-5"
LAT0, LON0 = 53.8879, -114.9731
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z495-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z495_cn_sangudo_5"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 70.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1337334713, 262316057, 262316058],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262316057, a0=-1.0, spans=(*[4.7333] * 3,), t=(-2.1, 2.1), wd=4.2, level=(6.8, 6.73), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(6.1, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
