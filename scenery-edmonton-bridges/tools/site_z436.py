"""Z436 CN over Stoney Creek, Camrose 3: a CN Camrose Subdivision timber trestle

Sourced (docs/edmonton-bridges/reference/Z436-cn-camrose-creek-3 NOTES.md, geometry.json):
  * plan: OSM, moved 1.1 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * satellite view: the shadow shows closely spaced braced bents
  * form: the CN trestle at Camrose Drive on the same line (Z433), photographed in August 2025
Assumed (flagged): bent count and spacing, every member size, no handrail. There is no Alberta record and no public photograph of the structure itself.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z436", "CN over Stoney Creek, Camrose 3"
DATUM = 695.00
F = "Z436-cn-camrose-creek-3"
LAT0, LON0 = 52.9718, -112.8499
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z436-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z436_cn_stoney_creek_3"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 158.4
SIM_LOW = (
    4.5,
    0.6,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[287217938, 287217935, 287217936],
        far=5.4,
        rail=(0.0,),
        off=1.1,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=287217935, a0=-0.5, skew=0.0, spans=(4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17, 4.17,), over=[(39.1, 4.0)], wd=5.0, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(14.95, 15.45), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict({})),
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
