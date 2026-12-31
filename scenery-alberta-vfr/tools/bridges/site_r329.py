"""R329 Highway 41, south of Elk Point: Highway 41 over the North Saskatchewan River south of Elk Point, a five-span bridge

Sourced (docs/edmonton-bridges/reference/R329-elk-point-highway-41 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (70318-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R329", "Highway 41, south of Elk Point"
DATUM = 522.00
F = "R329-elk-point-highway-41"
LAT0, LON0 = 53.8615, -110.898
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r329-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r329_elk_point_highway_41"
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
    "B": dict(
        ways=[-285304098, 26639050, -26654678], far=8.4, app=(90.0, 90.0), off=-3.7
    ),
}
YH = {"under": [397811008]}
RAIL = []
DECKS = [
    dict(name='B', ab='70318-1', chain='B', way=26639050, a0=-0.8, skew=0.21, spans=(61, 75, 75, 75, 61), wd=12.42, t=(-6.44, 5.98), t1=(-6.06, 5.54), n=4, cols=[-4.6, -0.2, 4.2], cap_mid=True, r=0.5, gsw='RUST', dmax=3.2, clr=5.0, lamps=0.0, shafts=(0.9, [(-3.8, 3.4)]), lanes=1, carriage=11.82),
]  # fmt: skip
MARKS = {
    "B": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6]),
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
