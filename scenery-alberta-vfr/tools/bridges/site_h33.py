"""H33 Henday / Wedgewood Creek: Henday Drive over Wedgewood Creek, twin three-span bridges

Sourced (docs/edmonton-bridges/reference/H33-henday-wedgewood-creek NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85012-1, 85012-2): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps (the photos show a few on the barriers).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H33", "Henday / Wedgewood Creek"
DATUM = 656.00
F = "H33-henday-wedgewood-creek"
LAT0, LON0 = 53.4709, -113.6472
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h33-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h33_henday_wedgewood_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 14.3
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "W": dict(
        ways=[1363968844, 91963688, 1289843116], far=14.3, inner=True, app=(90.0, 90.0)
    ),
    "E": dict(
        ways=[966256776, 91963699, 1287320453], far=14.3, inner=True, app=(90.0, 90.0)
    ),
}
YH = {"under": [478343182]}
RAIL = []
DECKS = [
    dict(name='W', ab='85012-1', chain='W', way=91963688, a0=13.1, skew=0.0, spans=(41.5, 52, 41.5), wd=15.42, t=(-7.85, 7.57), t1=(-7.44, 7.5), n=6, cols=[-6.0, -0.1, 5.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=2.4, clr=5.0, lamps=0.0, inner=1, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='E', ab='85012-2', chain='E', way=91963699, a0=10.2, skew=0.0, spans=(41.5, 52, 41.5), wd=15.0, t=(-7.08, 7.92), n=5, cols=[-5.3, 0.4, 6.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=2.4, clr=5.0, lamps=0.0, inner=1, lanes=3, carriage=10.8, t_c=0.0),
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
