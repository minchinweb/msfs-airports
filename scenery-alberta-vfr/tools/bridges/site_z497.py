"""Z497 CN trestle east of Mayerthorpe: the CN Sangudo Subdivision over a valley east of Mayerthorpe, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z497-cn-mayerthorpe-east-trestle NOTES.md, geometry.json):
  * plan: OSM, moved 2 to 4 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: open timber bents about 4.4 m apart, a tall middle part and a low west end
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z497", "CN trestle east of Mayerthorpe"
DATUM = 680.00
F = "Z497-cn-mayerthorpe-east-trestle"
LAT0, LON0 = 53.9375, -115.0777
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z497-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z497_cn_mayerthorpe_east"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 304.0485
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[262282537, 262282538, 262282539],
        far=5.4,
        rail=(0.0,),
        off=((0, 4.25), (60, 3.75), (100, 3.4), (150, 2.75), (200, 2.2)),
        off_way=262282538,
        app=(80.0, 80.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262282538, a0=0.3, spans=(*[4.4065] * 46,), t=(-2.25, 2.25), wd=4.5, level=(21.75, 21.3, 20.85), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(101.6, 4.0)], draw=timber_deck, timber=dict(refuge=True)),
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
