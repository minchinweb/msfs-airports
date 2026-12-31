"""D356 Highway 643 / Sturgeon River: Highway 643 over the Sturgeon River, a two-way three-span bridge

Sourced (docs/edmonton-bridges/reference/D356-highway-643-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (08641-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "D356", "Highway 643 / Sturgeon River"
DATUM = 620.00
F = "D356-highway-643-sturgeon-river"
LAT0, LON0 = 53.8329, -113.283
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/d356-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_d356_highway_643_sturgeon_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
SIM_LOW = (
    2.5,
    2.9,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "B": dict(ways=[98314782401, 98314782402, 98314782403], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [1113007803]}
RAIL = []
DECKS = [
    dict(name='B', ab='08641-1', chain='B', way=98314782402, a0=15.9, skew=0.0, spans=(12.2, 25.9, 12.2), wd=11.52, t=(-6.77, 4.75), n=4, cols=[-5.0, -1.0, 3.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.1, clr=5.0, lamps=0.0, lanes=1, carriage=10.92),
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
