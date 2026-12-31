"""R324 Highway 831, south of Waskatenau: Highway 831 over the North Saskatchewan River south of Waskatenau, a five-span bridge

Sourced (docs/edmonton-bridges/reference/R324-waskatenau-highway-831 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (13742-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R324", "Highway 831, south of Waskatenau"
DATUM = 575.00
F = "R324-waskatenau-highway-831"
LAT0, LON0 = 54.0588, -112.7802
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r324-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r324_waskatenau_highway_831"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
SIM_LOW = (
    1.6,
    0,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "B": dict(ways=[397501992, 26656907, 26656905], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [601135485]}
RAIL = []
DECKS = [
    dict(name='B', ab='13742-1', chain='B', way=26656907, a0=10.2, skew=0.13, spans=(49.7, 62.5, 62.5, 62.5, 49.7), wd=10.2, t=(-3.84, 6.36), t1=(-6.44, 3.55), n=4, cols=[-2.0, 4.6], cap_mid=True, r=0.5, gsw='RUST', dmax=3.0, clr=5.0, lamps=0.0, shafts=(0.9, [(-3.2, 3.2)]), lanes=1, carriage=9.6),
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
