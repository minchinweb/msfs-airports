"""Z472 CN over the Sturgeon River, Trestle Ridge: the CN Westlock Subdivision over the Sturgeon River below Trestle Ridge, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z472-cn-sturgeon-river-trestle-ridge NOTES.md, geometry.json):
  * plan: OSM, moved 0.75 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: timber bents about 4.4 m apart in the river and on both banks, pale railings on both sides, refuge platforms
Assumed (flagged): the curve of the track is drawn straight across the bridge; bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z472", "CN over the Sturgeon River, Trestle Ridge"
DATUM = 648.00
F = "Z472-cn-sturgeon-river-trestle-ridge"
LAT0, LON0 = 53.7014, -113.5367
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z472-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z472_cn_sturgeon_river_trestle_ridge"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 146.7015
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[37808341, 27209500, 27209502],
        far=5.4,
        rail=(0.0,),
        off=-0.75,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=27209500, a0=2.7, spans=(*[4.4455] * 22,), t=(-2.55, 2.55), wd=5.1, level=(16.0, 16.05, 16.0), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(51.6, 4.0)], draw=timber_deck, timber=dict(rail=(1, -1))),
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
