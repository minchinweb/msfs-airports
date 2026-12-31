"""Z430 CN bridge north of Camrose: a CN Camrose Subdivision timber trestle

Sourced (docs/edmonton-bridges/reference/Z430-cn-north-of-camrose NOTES.md, geometry.json):
  * plan: OSM, moved 1.4 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * the satellite view shows only a train on the bridge
  * form: the CN trestle at Camrose Drive on the same line (Z433), photographed in August 2025
Assumed (flagged): bent count and spacing, every member size, no handrail. There is no Alberta record and no public photograph of the structure itself.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z430", "CN bridge north of Camrose"
DATUM = 730.00
F = "Z430-cn-north-of-camrose"
LAT0, LON0 = 53.0604, -112.8363
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z430-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z430_cn_north_of_camrose"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 120.0
APP_UNDER = 2.5  # the ends stood above the ground (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1374917291, 1374917289, 1374917288],
        far=5.4,
        rail=(0.0,),
        off=1.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=1374917289, a0=0.3, skew=0.0, spans=(3.50, 3.50, 3.50, 3.50, 3.50, 3.50, 3.50,), over=[(12.6, 4.0)], wd=4.8, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(3.9, 3.85), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict({})),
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
