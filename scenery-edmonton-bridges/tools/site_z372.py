"""Z372 CN over the Capital Line: the CN railway's East Junction line over the Capital Line LRT, one three-span bridge

Sourced (docs/edmonton-bridges/reference/Z372-cn-over-lrt NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82223-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, square joints, steel colour, girder depth below the track; the LRT's overhead line is not drawn.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z372", "CN over the Capital Line"
DATUM = 649.00
F = "Z372-cn-over-lrt"
LAT0, LON0 = 53.5849, -113.438
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z372-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z372_cn_over_lrt"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[27139918, 27139920, 27139930, -424299287],
        far=7.4,
        rail=(0.85,),
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = [22976053, 1097639228]
DECKS = [
    dict(name='R', ab='82223-1', chain='R', way=27139920, a0=1.0, skew=0.0, spans=(15.7, 25.6, 17.2), wd=5.9, t=(-2.1, 3.8), n=3, cols=[0.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.3, clr=5.0, lamps=0.0, level=(8.42999999999995, 8.299999999999955), through=0.6, rail=(0.85,), lanes=1),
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
