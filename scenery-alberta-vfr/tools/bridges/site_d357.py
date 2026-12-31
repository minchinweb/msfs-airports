"""D357 Highway 825 / Sturgeon River: Highway 825 over the Sturgeon River, a two-way three-span bridge

Sourced (docs/edmonton-bridges/reference/D357-highway-825-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (02301-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "D357", "Highway 825 / Sturgeon River"
DATUM = 609.00
F = "D357-highway-825-sturgeon-river"
LAT0, LON0 = 53.7872, -113.2233
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/d357-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_d357_highway_825_sturgeon_river"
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
    "B": dict(ways=[983147822, 31884802, -983147825], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [1113007803]}
RAIL = []
DECKS = [
    dict(name='B', ab='02301-2', chain='B', way=31884802, a0=12.3, skew=0.25, spans=(17.9, 17.9, 17.9), wd=13.0, t=(-5.9, 7.1), n=5, cols=[-4.1, 0.6, 5.3], cap_mid=True, r=0.5, gsw='RUST', dmax=1.0, clr=5.0, lamps=0.0, lanes=1, carriage=12.4),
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
