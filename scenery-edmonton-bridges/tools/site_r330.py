"""R330 Highway 893, south of Heinsburg: Highway 893 over the North Saskatchewan River south of Heinsburg, a five-span bridge

Sourced (docs/edmonton-bridges/reference/R330-heinsburg-highway-893 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75315-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid shaft per pier.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R330", "Highway 893, south of Heinsburg"
DATUM = 507.00
F = "R330-heinsburg-highway-893"
LAT0, LON0 = 53.7714, -110.5333
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r330-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r330_heinsburg_highway_893"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
SIM_LOW = (
    1.8,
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
    "B": dict(
        ways=[87327594, 65592828, 65594426, 1063129274], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": [606519428]}
RAIL = []
DECKS = [
    dict(name='B', ab='75315-1', chain='B', way=65592828, a0=15.1, skew=0.09, spans=(72.2, 79.2, 85.3, 79.2, 72.2), wd=10.26, t=(-6.51, 3.42), t1=(-5.65, 4.61), n=4, cols=[-4.9, 1.8], cap_mid=True, r=0.5, gsw='RUST', dmax=3.6, clr=5.0, lamps=0.0, level=(20.08, 24.93, 28.6), shafts=(0.9, [(-4.2, 2.7)]), lanes=1, carriage=9.66),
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
