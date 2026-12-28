"""Z488 CN bridge west of Onoway: the CN Sangudo Subdivision over a small creek, a short timber trestle

Sourced (docs/edmonton-bridges/reference/Z488-cn-onoway NOTES.md, geometry.json):
  * plan: OSM, moved 3.4 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: a short dark opening under the track
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z488", "CN bridge west of Onoway"
DATUM = 712.00
F = "Z488-cn-onoway"
LAT0, LON0 = 53.704, -114.2421
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z488-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z488_cn_onoway_west"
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
    "R": dict(ways=[97067641], far=5.4, rail=(0.0,), off=-3.4, app=(60.0, 60.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97067641, a0=348.0, spans=(*[4.8000] * 3,), t=(-2.2, 2.2), wd=4.4, level=(4.95, 5.05), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(355.2, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
