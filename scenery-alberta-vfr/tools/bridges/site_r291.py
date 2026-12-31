"""R291 Highway 11, Rocky Mountain House: Highway 11 over the North Saskatchewan River at Rocky Mountain House, a five-span bridge

Sourced (docs/edmonton-bridges/reference/R291-rocky-mountain-house-highway-11 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (77177-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R291", "Highway 11, Rocky Mountain House"
DATUM = 946.00
F = "R291-rocky-mountain-house-highway-11"
LAT0, LON0 = 52.41, -114.9542
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r291-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r291_rocky_mountain_house_highway_11"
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
    "B": dict(ways=[68516074, 63939663, 63939681], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [50593759]}
RAIL = []
DECKS = [
    dict(name='B', ab='77177-1', chain='B', way=63939663, a0=5.2, skew=0.0, spans=(33.5, 33.5, 33.5, 33.5, 33.5), wd=13.78, t=(-6.39, 7.22), t1=(-6.16, 7.62), n=5, cols=[-4.7, 0.4, 5.5], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.7, clr=5.0, lamps=0.0, shafts=(0.6, [(-4.2, 5.0)]), lanes=1, carriage=13.18),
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
