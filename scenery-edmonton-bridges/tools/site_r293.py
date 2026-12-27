"""R293 Highway 11A, Rocky Mountain House: Highway 11A over the North Saskatchewan River at Rocky Mountain House, a three-span bridge

Sourced (docs/edmonton-bridges/reference/R293-rocky-mountain-house-highway-11a NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (09847-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; the path (OSM) shares the deck; one solid pier shaft, as on most Alberta river bridges.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R293", "Highway 11A, Rocky Mountain House"
DATUM = 954.00
F = "R293-rocky-mountain-house-highway-11a"
LAT0, LON0 = 52.3764, -114.9399
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r293-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r293_rocky_mountain_house_highway_11a"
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
    "B": dict(ways=[-64238341, 31917258, -1043689451], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [50593759]}
RAIL = []
DECKS = [
    dict(name='B', ab='09847-2', chain='B', way=31917258, a0=9.0, skew=0.0, spans=(53, 67, 53), wd=13.26, t=(-8.88, 4.38), n=5, cols=[-7.1, -2.2, 2.6], cap_mid=True, r=0.5, gsw='RUST', dmax=2.8, clr=5.0, lamps=0.0, shafts=(0.9, [(-6.6, 2.2)]), lanes=1, carriage=12.66),
]  # fmt: skip
MARKS = {
    "B": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6], strips=[(-8.9, -6.2, 0.15)]),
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
