"""D354 CN over Highway 28A: the CN railway over Highway 28A, a single track on a skewed bridge

Sourced (docs/edmonton-bridges/reference/D354-highway-28a-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76398-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, span order.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "D354", "CN over Highway 28A"
DATUM = 645.00
F = "D354-highway-28a-cn"
LAT0, LON0 = 53.8377, -113.3222
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/d354-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_d354_highway_28a_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_UNDER = 2.5  # the ends stood above the ground (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[97792922, 936893266, 936893267], far=7.4, rail=(0.0,), app=(90.0, 90.0)
    ),
}
YH = {"under": [625047948]}
RAIL = []
DECKS = [
    dict(name='R', ab='76398-1', chain='R', way=936893266, a0=5.0, skew=0.66, spans=(4.6, 17.7, 21.6, 19.5), wd=6.6, t=(-4.8, 1.8), n=3, cols=[-3.0, -0.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.5, clr=5.0, lamps=0.0, rail=(0.0,), lanes=1),
]  # fmt: skip
MARKS = {}

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
