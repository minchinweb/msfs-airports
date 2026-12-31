"""Z493 CN bridge west of Sangudo 3: the CN Sangudo Subdivision over a stream west of Sangudo, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z493-cn-sangudo-bridge-3 NOTES.md, geometry.json):
  * plan: OSM, moved 0.6 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: pale deck about 28 m long over a wooded stream
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z493", "CN bridge west of Sangudo 3"
DATUM = 680.00
F = "Z493-cn-sangudo-bridge-3"
LAT0, LON0 = 53.8876, -114.9486
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z493-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z493_cn_sangudo_3"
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
        ways=[262316060, 262316061, 262316062],
        far=5.4,
        rail=(0.0,),
        off=-0.6,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262316061, a0=8.0, spans=(*[4.6667] * 6,), t=(-2.1, 2.1), wd=4.2, level=(9.8, 9.67), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(22.0, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
