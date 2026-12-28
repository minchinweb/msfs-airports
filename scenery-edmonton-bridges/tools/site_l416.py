"""L416 CN over Highway 21: the CN Wainwright Subdivision over Highway 21, a single track on a wide concrete deck (1980)

Sourced (docs/edmonton-bridges/reference/L416-cn-highway-21 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; track level, deck edges: 2018 LiDAR;
  * Alberta Structure-Export.csv (77780-1): spans, deck width, 37 degree skew;
  * Google Street View, July 2026: order of the spans (long ones over the carriageways), two round columns and a cap per pier, concrete girders, steel handrails.
Assumed (flagged): girder count and depth, column size, 4:1 slopes.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "L416", "CN over Highway 21"
DATUM = 676.00
F = "L416-cn-highway-21"
LAT0, LON0 = 53.5655, -113.2468
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/l416-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_l416_cn_highway_21"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the deck, off-centre on its OSM line
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[23661609, 23426612, 23426613], far=7.4, rail=(0.0,), app=(90.0, 90.0)
    ),
}
YH = {"under": [45074371, 1278901803]}
RAIL = []
DECKS = [
    dict(name='R', ab='77780-1', chain='R', way=23426612, a0=2.5, skew=-0.754, spans=(13.716, 23.317, 23.317, 13.716), wd=10.7, t=(-7.8, 2.9), n=5, cols=[-4.6, -0.3], cap_mid=True, r=0.6, gsw='CONCD', dmax=1.3, clr=5.0, lamps=0.0, rail=(0.0,), lanes=1),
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
