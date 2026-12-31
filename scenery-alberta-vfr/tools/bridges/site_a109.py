"""A109 Highway 16A over CN: Highway 16A over the CN railway, twin skewed three-span bridges

Sourced (docs/edmonton-bridges/reference/A109-highway-16a-railway NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75193-2, 75193-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "A109", "Highway 16A over CN"
DATUM = 700.00
F = "A109-highway-16a-railway"
LAT0, LON0 = 53.5434, -113.8347
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/a109-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_a109_highway_16a_railway"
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
    "W": dict(
        ways=[666394508, 932761117, 23427167, 932761118, 25164194],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "E": dict(
        ways=[514036678, 932761124, 23427173, 666394510], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": []}
RAIL = [97071345, 1101741981]
DECKS = [
    dict(name='W', ab='75193-2', chain='W', way=23427167, a0=1.4, skew=1.0, spans=(19.5, 19.5, 19.5), wd=13.17, t=(-6.3, 6.87), t1=(-7.02, 5.99), n=5, cols=[-4.5, 0.3, 5.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='E', ab='75193-1', chain='E', way=23427173, a0=-0.4, skew=1.0, spans=(19.5, 19.5, 19.5), wd=13.25, t=(-7.57, 5.68), t1=(-7.63, 5.31), n=5, cols=[-5.8, -0.9, 3.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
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
