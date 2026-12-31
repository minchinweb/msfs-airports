"""Q358 St. Albert Trail / Sturgeon River: St. Albert Trail over the Sturgeon River, one three-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q358-st-albert-trail-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (72954-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q358", "St. Albert Trail / Sturgeon River"
DATUM = 651.00
F = "Q358-st-albert-trail-sturgeon-river"
LAT0, LON0 = 53.6368, -113.6239
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q358-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q358_st_albert_trail_sturgeon_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = 0.3  # the sim's road showed through (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 19.2
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[
            1379099748,
            52431037,
            458252444,
            458254295,
            458252435,
            52431041,
            458233881,
            692323872,
            692141418,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[
            52431042,
            1507717157,
            52431043,
            52431036,
            458254299,
            458252445,
            458254309,
            458252443,
        ],
        far=19.2,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [27145270]}
RAIL = []
DECKS = [
    dict(name='N', ab='72954-1', chain='N', way=52431041, a0=1.3, skew=0.0, spans=(12.8, 12.5, 12.8), wd=19.27, t=(-13.24, 6.03), n=7, cols=[-11.4, -6.2, -1.0, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=0.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='S', ab='72954-1', chain='S', way=52431043, twin='N', skew=0.0, spans=(12.8, 12.5, 12.8), wd=18.6, t=(-12.57, 6.03), n=7, cols=[-10.8, -5.8, -0.8, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=0.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=5, carriage=18.0, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(-12.74, -11.44, 0.18)]),
    "S": dict(strips=[(-12.07, -10.68, 0.18)]),
}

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
