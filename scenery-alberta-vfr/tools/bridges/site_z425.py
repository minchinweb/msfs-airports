"""Z425 CN bridge east of Fort Saskatchewan: the CN Vegreville Subdivision timber trestle over Astotin Creek

Sourced (docs/edmonton-bridges/reference/Z425-cn-east-of-fort-saskatchewan NOTES.md, geometry.json):
  * plan: OSM, moved 0.15 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Google Street View, May 2026: dark timber pile bents, stations of the bents and the deck ends, no handrail
Assumed (flagged): member sizes, bracing. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z425", "CN bridge east of Fort Saskatchewan"
DATUM = 625.00
F = "Z425-cn-east-of-fort-saskatchewan"
LAT0, LON0 = 53.7659, -113.073
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z425-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z425_cn_astotin_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 120.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-378258639, 378258635, 42848337],
        far=5.4,
        rail=(0.0,),
        off=0.15,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=378258635, a0=1.0, skew=0.0, spans=(3.5, 3.7, 3.4, 3.4, 4.5), over=[(9.5, 4.0)], wd=4.7, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(5.33, 5.27), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict(refuge=False)),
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
