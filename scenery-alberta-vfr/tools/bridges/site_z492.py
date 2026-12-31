"""Z492 CN trestle west of Sangudo 2: the CN Sangudo Subdivision over a second gully west of Sangudo, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z492-cn-sangudo-trestle-2 NOTES.md, geometry.json):
  * plan: OSM, moved 0.6 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: dark deck about 120 m long, the shadow shows open bents
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z492", "CN trestle west of Sangudo 2"
DATUM = 673.00
F = "Z492-cn-sangudo-trestle-2"
LAT0, LON0 = 53.888, -114.9355
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z492-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z492_cn_sangudo_trestle_2"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 186.0012
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[262316062], far=5.4, rail=(0.0,), off=-0.6, app=(80.0, 80.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262316062, a0=271.5, spans=(*[4.4286] * 28,), t=(-2.15, 2.15), wd=4.3, level=(12.8, 12.45, 12.1), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(333.5, 4.0)], draw=timber_deck, timber=dict(refuge=True)),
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
