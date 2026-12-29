"""Z498 CN over Range Road 83, Mayerthorpe: the CN Sangudo Subdivision over Range Road 83, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z498-cn-range-road-83 NOTES.md, geometry.json):
  * plan: OSM, moved 2.8 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: timber bents beside the road, pale railings on both sides
Assumed (flagged): the wider bay over the road, bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z498", "CN over Range Road 83, Mayerthorpe"
DATUM = 698.00
F = "Z498-cn-range-road-83"
LAT0, LON0 = 53.9476, -115.1175
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z498-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z498_cn_range_road_83"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 104.24969999999999
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[262282539, 1448292936, 1448292935],
        far=5.4,
        rail=(0.0,),
        off=-2.8,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1448292936, a0=-1.5, spans=(*[4.2222] * 9, 8.40, *[4.6200] * 5,), t=(-2.35, 2.35), wd=4.7, level=(9.0, 9.0, 8.9), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(40.7, 3.4)], draw=timber_deck, timber=dict(refuge=False, rail=(1, -1), deep=[(38.0, 46.4, 0.7)])),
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
