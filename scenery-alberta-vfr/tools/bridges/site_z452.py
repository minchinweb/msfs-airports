"""Z452 CPKC bridge west of Calmar: the CPKC Breton Subdivision, drawn as a timber trestle

Sourced (docs/edmonton-bridges/reference/Z452-cpkc-west-of-calmar NOTES.md, geometry.json):
  * plan: OSM, moved 1.4 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * satellite view: the shadow shows open bents
Assumed (flagged): the structure type, bent count and spacing, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z452", "CPKC bridge west of Calmar"
DATUM = 723.00
F = "Z452-cpkc-west-of-calmar"
LAT0, LON0 = 53.2575, -113.8361
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z452-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z452_cpkc_west_of_calmar"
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
        ways=[98108378, 1316298406, 1316298405],
        far=5.4,
        rail=(0.0,),
        off=1.4,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1316298406, a0=0.7, spans=(4.40, 4.40, 4.40, 4.40, 4.40,), t=(-2.1, 2.1), wd=4.2, level=(6.15, 5.95), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, draw=timber_deck, timber=dict(refuge=False), over=[(11.7, 4.0)]),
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
