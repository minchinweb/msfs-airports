"""Z476 CN over the Sturgeon River, Gibbons: the CN Coronado Subdivision over the Sturgeon River at Gibbons, a timber trestle 326 m long with a girder span over the river

Sourced (docs/edmonton-bridges/reference/Z476-cn-sturgeon-river-gibbons NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 1 m LiDAR
  * satellite view: timber bents about 5.5 m apart, one girder span on two pale concrete piers over the river, pale railings on both sides, refuge platforms
Assumed (flagged): girder depth, pier shape, bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z476", "CN over the Sturgeon River, Gibbons"
DATUM = 622.00
F = "Z476-cn-sturgeon-river-gibbons"
LAT0, LON0 = 53.851, -113.3014
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z476-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z476_cn_sturgeon_river_gibbons"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 489.1467
SIM_LOW = (
    4.5,
    4.3,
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
        ways=[936893267, 97794242, -97792656],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(100.0, 100.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97794242, a0=0.5, spans=(*[5.2923] * 13, 21.00, *[5.4953] * 43,), t=(-2.75, 2.75), wd=5.5, level=(19.53, 19.57, 19.63), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(79.8, 8.0)], kinds='t' * 13 + 'g' + 't' * 43, steel=dict(depth=1.9), draw=mixed, timber=dict(rail=(1, -1))),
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
