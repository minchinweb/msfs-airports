"""Z499 CN over the Little Paddle River, Mayerthorpe: the CN Sangudo Subdivision over the Little Paddle River at Mayerthorpe: the 2016 replacement of the burned timber trestle, earth fill with a steel bridge over the river

Sourced (docs/edmonton-bridges/reference/Z499-cn-little-paddle-river NOTES.md, geometry.json):
  * plan: OSM, moved 5 to 11 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * news reports of 2016: the trestle burned on 26 April 2016 and the line reopened in about three weeks on earth fill with a short steel bridge on piles of the old one
  * satellite view: the fill, and a bridge about 76 m long over the river; its shadow is that of a solid deck
  * 1 m LiDAR, flown before the fire: the ground under the fill, and the line and level of the old track, taken as those of the new one
Assumed (flagged): three spans, girder depth and colour, piers, fill slope. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z499", "CN over the Little Paddle River, Mayerthorpe"
DATUM = 690.00
F = "Z499-cn-little-paddle-river"
LAT0, LON0 = 53.9598, -115.1508
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z499-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z499_cn_little_paddle_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 330.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1448292935, 262282540, 1337334712],
        far=5.4,
        rail=(0.0,),
        off=(
            (0, -5.2),
            (50, -5.2),
            (100, -6.1),
            (150, -8.2),
            (200, -10.5),
            (250, -9.6),
            (349, -9.0),
        ),
        off_way=262282540,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262282540, a0=1.0, spans=(139.00, 20.00, 36.50, 20.00, 132.50,), t=(-2.4, 2.4), wd=4.8, level=(17.95, 17.85), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(178.0, 9.0)], kinds='fgggf', steel=dict(depth=2.2), bank=[(-6.0, 16.3), (9.0, 14.5), (24.0, 13.6), (39.0, 11.0), (54.0, 10.0), (69.0, 8.4), (84.0, 7.2), (99.0, 7.0), (114.0, 6.6), (129.0, 5.3), (144.0, 4.5), (204.0, 3.6), (219.0, 3.7), (234.0, 3.4), (249.0, 5.9), (264.0, 7.0), (294.0, 7.3), (309.0, 8.3), (324.0, 10.6), (339.0, 15.4), (354.0, 17.7)], draw=mixed, timber=dict()),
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
