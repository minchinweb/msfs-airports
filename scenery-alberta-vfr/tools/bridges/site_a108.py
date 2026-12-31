"""A108 Highway 16A / Highway 779: Highway 779 over Highway 16A, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/A108-highway-16a-highway-779 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (77254-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "A108", "Highway 16A / Highway 779"
DATUM = 701.00
F = "A108-highway-16a-highway-779"
LAT0, LON0 = 53.5412, -114.0019
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/a108-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_a108_highway_16a_highway_779"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_UNDER = 2.5  # the ends stood above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[478987494, 31629795, 749113404, 256453996], far=4.8, app=(90.0, 90.0)
    ),
    "S": dict(
        ways=[478987501, 256454005, 478987499, 256454003, 660857812, 660857811],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [23603764, 23603779, 660857806, 660857808]}
RAIL = []
DECKS = [
    dict(name='N', ab='77254-1', chain='N', way=31629795, a0=9.1, skew=0.0, spans=(13.7, 35.1, 35.1, 13.7), wd=7.66, t=(-4.06, 3.6), n=3, cols=[-2.3, 1.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.5, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=3.6, t_c=0.0),
    dict(name='S', ab='77254-1', chain='S', way=256454003, twin='N', skew=0.0, spans=(13.7, 35.1, 35.1, 13.7), wd=9.14, t=(-5.54, 3.6), n=3, cols=[-3.7, 1.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.5, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(2.15, 3.6, 0.16)], lamps=[(57.9, -1)]),
    "S": dict(lamps=[(56.8, -1)]),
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
