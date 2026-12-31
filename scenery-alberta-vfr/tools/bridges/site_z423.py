"""Z423 Range Road 224 over CN: a 1934 timber road bridge over the CN Wainwright Subdivision (Alberta 72009-1)

Sourced (docs/edmonton-bridges/reference/Z423-range-road-224-cn NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 2018 LiDAR
  * Alberta Structure-Export.csv: seven treated timber spans, 35.7 m, 7.3 m clear roadway, timber caps and piles
  * Google Street View, April 2026: plank deck, W-beam guardrails, humped road
Assumed (flagged): spans six and seven 5.2 m each, bracing, member sizes; drawn square (Alberta: 15 degrees of skew, direction not given).
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z423", "Range Road 224 over CN"
DATUM = 697.00
F = "Z423-range-road-224-cn"
LAT0, LON0 = 53.5555, -113.197
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z423-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z423_range_road_224_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 150.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[1434333497, 32835445, 1434333494], far=8.0, app=(70.0, 70.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='72009-1', chain='R', way=32835445, a0=0.3, skew=0.0, over=[(18.3, 3.0)], spans=(5.2, 5.2, 4.6, 4.6, 5.7, 5.2, 5.2), wd=8.4, t=(-4.3, 4.1), n=4, cols=[-2.0, 0.0, 2.0], gsw='BLACKST', dmax=1.0, clr=5.0, lamps=0.0, level=(8.75, 9.0, 8.85), lanes=2, draw=timber_deck, timber=dict(refuge=False, storey=9.0)),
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
