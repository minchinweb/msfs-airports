"""Z429 CN bridge northwest of Camrose: a CN Camrose Subdivision timber trestle

Sourced (docs/edmonton-bridges/reference/Z429-cn-northwest-of-camrose NOTES.md, geometry.json):
  * plan: OSM, moved 2.2 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * a satellite view shows a dark opening about 14 m long
  * form: the CN trestle at Camrose Drive on the same line (Z433), photographed in August 2025
Assumed (flagged): bent count and spacing, every member size, no handrail. There is no Alberta record and no public photograph of the structure itself.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z429", "CN bridge northwest of Camrose"
DATUM = 735.00
F = "Z429-cn-northwest-of-camrose"
LAT0, LON0 = 53.0712, -112.8644
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z429-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z429_cn_northwest_of_camrose"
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
        ways=[98317764, 1374917292, 1374917291],
        far=5.4,
        rail=(0.0,),
        off=2.2,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=1374917292, a0=0.4, skew=0.0, spans=(3.60, 3.60, 3.60, 3.60,), over=[(7.6, 4.0)], wd=4.8, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(5.25, 5.25), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict({})),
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
