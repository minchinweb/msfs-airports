"""Z371 CN over Fort Road: the CN railway over Fort Road, two through plate girder bridges

Sourced (docs/edmonton-bridges/reference/Z371-fort-road-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79673-1, 79673-2): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, the span over the second carriageway (35 m, through girders like the first).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z371", "CN over Fort Road"
DATUM = 654.00
F = "Z371-fort-road-cn"
LAT0, LON0 = 53.5835, -113.4469
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z371-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z371_fort_road_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = DECK_LIFT = 0.3  # the sim's ground showed through a deck (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[23426579, 23426573, 23427513, 1101741962, 1309971665],
        far=7.4,
        rail=(0.0,),
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[148391305, 1101741966, 38454304, 38454305],
        far=7.4,
        rail=(0.0,),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [755541395, 1213422025]}
RAIL = []
DECKS = [
    dict(name='N', ab='79673-1', chain='N', way=23426573, a0=2.6, skew=1.24, spans=(31.1, 35), wd=6.0, t=(-3.0, 3.0), n=3, cols=[0.0], cap_mid=True, r=0.5, gsw='RUST', dmax=0.5, clr=5.0, lamps=0.0, level=(6.6, 6.6), through=1.6, cut=2.2, rail=(0.0,), lanes=1),
    dict(name='S', ab='79673-2', chain='S', way=38454304, a0=-0.4, skew=1.24, spans=(35, 31.1), wd=6.0, t=(-3.6, 2.4), n=3, cols=[-0.6], cap_mid=True, r=0.5, gsw='RUST', dmax=0.5, clr=5.0, lamps=0.0, through=1.6, cut=2.2, rail=(0.0,), lanes=1),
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
