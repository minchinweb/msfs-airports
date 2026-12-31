"""Y64 Highway 16 / Winterburn Road: Winterburn Road over Highway 16, one two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Y64-highway-16-winterburn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85048-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y64", "Highway 16 / Winterburn Road"
DATUM = 696.00
F = "Y64-highway-16-winterburn"
LAT0, LON0 = 53.5703, -113.6891
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y64-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y64_highway_16_winterburn"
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
        ways=[
            458267110,
            472623377,
            472623379,
            23603946,
            472623375,
            472623376,
            23603947,
            1419044654,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[
            458267115,
            472623381,
            472623382,
            458267108,
            472623378,
            472623380,
            1097525881,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [61422178, 641937835]}
RAIL = []
DECKS = [
    dict(name='N', ab='85048-1', chain='N', way=23603946, a0=8.1, skew=-0.165, spans=(39, 39), wd=12.31, t=(-7.03, 5.28), n=4, cols=[-5.2, -0.9, 3.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='85048-1', chain='S', way=458267108, twin='N', skew=-0.165, spans=(39, 39), wd=10.89, t=(-5.6, 5.29), n=4, cols=[-3.8, 3.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(3.95, 5.28, 0.16)], lamps=[(49.0, -1)]),
    "S": dict(strips=[(3.95, 5.29, 0.16)], lamps=[(47.0, -1)]),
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
