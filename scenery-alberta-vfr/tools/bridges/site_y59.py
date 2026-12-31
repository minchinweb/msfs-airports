"""Y59 Highway 16 / Highway 779: Highway 779 over Highway 16, one two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Y59-highway-16-highway-779 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (81874-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y59", "Highway 16 / Highway 779"
DATUM = 698.00
F = "Y59-highway-16-highway-779"
LAT0, LON0 = 53.5697, -114.0003
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y59-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y59_highway_16_highway_779"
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
        ways=[662728861, 478862048, 23603755, 749062996, 478862039, 79434262],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[1044398677, 478862044, 478862051, 749062997, 478862050, 23603754],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [61419234, 1289302165]}
RAIL = []
DECKS = [
    dict(name='N', ab='81874-1', chain='N', way=23603755, ways=[23603755, 749062996], a0=8.7, skew=-0.21, spans=(40.9, 40.9), wd=10.59, t=(-6.0, 4.59), n=4, cols=[-4.2, 2.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='81874-1', chain='S', way=478862051, ways=[478862051, 749062997], twin='N', skew=-0.21, spans=(40.9, 40.9), wd=10.4, t=(-5.82, 4.58), n=4, cols=[-4.0, 2.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(3.95, 4.59, 0.16)], lamps=[(49.6, -1)]),
    "S": dict(strips=[(3.95, 4.58, 0.16)], lamps=[(52.1, -1)]),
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
