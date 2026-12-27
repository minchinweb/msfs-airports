"""L355 Highway 21 over CPKC: Highway 21 over the CPKC railway, twin skewed three-span bridges

Sourced (docs/edmonton-bridges/reference/L355-highway-21-railway NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79441-1, 79441-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "L355", "Highway 21 over CPKC"
DATUM = 652.00
F = "L355-highway-21-railway"
LAT0, LON0 = 53.6045, -113.2457
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/l355-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_l355_highway_21_railway"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[1460683919, 1460683918, 32835299, 42901354], far=8.4, app=(90.0, 90.0)
    ),
    "S": dict(ways=[446140602, 32830137, 1460683915], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": []}
RAIL = [1308985572]
DECKS = [
    dict(name='N', ab='79441-1', chain='N', way=32835299, a0=6.9, skew=-1.31, spans=(25, 31, 25), wd=13.39, t=(-6.8, 5.8), t1=(-6.32, 7.07), n=5, cols=[-5.4, -0.5, 4.4], cap_mid=True, r=0.5, gsw='RUST', dmax=1.4, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='79441-2', chain='S', way=32830137, a0=6.6, skew=-1.3, spans=(25, 31, 25), wd=13.03, t=(-7.01, 6.02), t1=(-6.24, 6.74), n=5, cols=[-5.2, -0.5, 4.2], cap_mid=True, r=0.5, gsw='RUST', dmax=1.4, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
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
