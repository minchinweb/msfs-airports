"""R332 Highway 17, south of Onion Lake: Highway 17 over the North Saskatchewan River at the Saskatchewan border, a six-span bridge

Sourced (docs/edmonton-bridges/reference/R332-onion-lake-highway-17 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (70789-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid shaft per pier; the sixth span (70 m) is the published total less the other five.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R332", "Highway 17, south of Onion Lake"
DATUM = 498.00
F = "R332-onion-lake-highway-17"
LAT0, LON0 = 53.6037, -110.011
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r332-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r332_onion_lake_highway_17"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
SIM_LOW = (
    2.7,
    1.9,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "B": dict(ways=[165472461, 32363997, 32376712], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [606520514]}
RAIL = []
DECKS = [
    dict(name='B', ab='70789-1', chain='B', way=32363997, a0=12.0, skew=-0.07, spans=(49, 63, 84, 84, 84, 70), wd=10.57, t=(-4.74, 5.49), t1=(-4.86, 5.71), n=4, cols=[-3.1, 3.9], cap_mid=True, r=0.5, gsw='RUST', dmax=3.6, clr=5.0, lamps=0.0, shafts=(0.9, [(-3.2, 3.6)]), lanes=1, carriage=9.97),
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
