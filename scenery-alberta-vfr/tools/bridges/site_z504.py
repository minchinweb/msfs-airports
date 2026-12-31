"""Z504 CN bridge at Lakeshore Road: the CN Edson Subdivision over a small stream beside Lakeshore Road, a short timber bridge

Sourced (docs/edmonton-bridges/reference/Z504-cn-lakeshore-road NOTES.md, geometry.json):
  * plan: OSM, moved 2.5 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: a dark opening about 12 m long with timber corners, ballasted deck
Assumed (flagged): bent spacing, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z504", "CN bridge at Lakeshore Road"
DATUM = 724.00
F = "Z504-cn-lakeshore-road"
LAT0, LON0 = 53.573, -114.6193
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z504-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z504_cn_lakeshore_road"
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
    "R": dict(ways=[1308996476], far=5.4, rail=(0.0,), off=-2.5, app=(60.0, 60.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1308996476, a0=354.0, spans=(*[4.1333] * 3,), t=(-2.6, 2.6), wd=5.2, level=(4.9, 4.85), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(360.2, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
