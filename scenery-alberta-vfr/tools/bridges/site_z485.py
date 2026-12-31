"""Z485 CN over Kilini Creek: the CN Sangudo Subdivision over Kilini Creek, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z485-cn-kilini-creek NOTES.md, geometry.json):
  * plan: OSM, moved 0.8 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: pale ballasted deck about 33 m long over open water
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z485", "CN over Kilini Creek"
DATUM = 684.00
F = "Z485-cn-kilini-creek"
LAT0, LON0 = 53.6994, -114.1233
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z485-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z485_cn_kilini_creek"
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
        ways=[97067641, 97073340, 97068714],
        far=5.4,
        rail=(0.0,),
        off=0.8,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97073340, a0=2.4, spans=(*[4.2500] * 8,), t=(-2.1, 2.1), wd=4.2, level=(7.53, 7.45), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(19.4, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
