"""Z491 CN trestle west of Sangudo 1: the CN Sangudo Subdivision over a gully west of Sangudo, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z491-cn-sangudo-trestle-1 NOTES.md, geometry.json):
  * plan: OSM, moved 0.35 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: the shadow shows open bents in the middle, and a long low part at the west end
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z491", "CN trestle west of Sangudo 1"
DATUM = 674.00
F = "Z491-cn-sangudo-trestle-1"
LAT0, LON0 = 53.8874, -114.9277
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z491-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z491_cn_sangudo_trestle_1"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 157.5
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[262316062], far=5.4, rail=(0.0,), off=-0.35, app=(80.0, 80.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262316062, a0=285.5, spans=(*[4.3750] * 24,), t=(-2.15, 2.15), wd=4.3, level=(8.95, 8.7, 8.25), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(338.0, 4.0)], draw=timber_deck, timber=dict(refuge=True)),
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
