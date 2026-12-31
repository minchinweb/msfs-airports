"""Z446 CPKC over Pipestone Creek, Millet: the CPKC Leduc Subdivision over Pipestone Creek at Millet

Sourced (docs/edmonton-bridges/reference/Z446-cpkc-pipestone-creek-millet NOTES.md, geometry.json):
  * plan: OSM, moved 2.1 m sideways to the line the LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Google Street View, May 2026: one dark plate girder span with an open timber deck, concrete abutments with wing walls, pipe handrails
Assumed (flagged): girder spacing. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from railspan import open_girders

CODE, TITLE = "Z446", "CPKC over Pipestone Creek, Millet"
DATUM = 738.00
F = "Z446-cpkc-pipestone-creek-millet"
LAT0, LON0 = 53.0792, -113.4655
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z446-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z446_cpkc_pipestone_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 90.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-98548222, 98547698, -98595901],
        far=5.4,
        rail=(0.0,),
        off=-2.1,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=98547698, a0=-2.2, spans=(21.5,), t=(-2.9, 2.6), wd=5.5, level=(8.35, 8.2), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=1.0, draw=open_girders, steel=dict(depth=1.9), over=[(9.0, 4.0)]),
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
