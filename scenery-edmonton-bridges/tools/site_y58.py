"""Y58 Highway 16 / Highway 43: Highway 16 over Highway 43, twin skewed three-span bridges

Sourced (docs/edmonton-bridges/reference/Y58-highway-16-highway-43 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75195-1, 75195-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps on the decks.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y58", "Highway 16 / Highway 43"
DATUM = 724.00
F = "Y58-highway-16-highway-43"
LAT0, LON0 = 53.5702, -114.2214
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y58-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y58_highway_16_highway_43"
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
    "E": dict(
        ways=[61428863, 61324014, 936972309, 61133230], far=8.4, app=(90.0, 90.0)
    ),
    "W": dict(
        ways=[641949627, 61429933, 936972337, 61429924, 936972334, 936972333],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [313691978, 641949625]}
RAIL = []
DECKS = [
    dict(name='E', ab='75195-1', chain='E', way=61324014, a0=-0.6, skew=-0.795, spans=(14, 24.4, 17.1), wd=13.71, t=(-7.34, 6.37), n=5, cols=[-5.5, -0.5, 4.6], cap_mid=True, r=0.5, gsw='BLUEWALK', dmax=1.1, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='W', ab='75195-2', chain='W', way=61429933, a0=-0.3, skew=-0.735, spans=(17.1, 24.4, 14), wd=13.69, t=(-7.89, 5.8), n=5, cols=[-6.1, -1.0, 4.0], cap_mid=True, r=0.5, gsw='BLUEWALK', dmax=1.1, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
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
