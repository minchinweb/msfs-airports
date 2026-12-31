"""Z374 CN over 82 Street: the CN yard over 82 Street, five tracks on four spans

Sourced (docs/edmonton-bridges/reference/Z374-82-street-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82240-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, nothing on the deck but the tracks.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z374", "CN over 82 Street"
DATUM = 661.00
F = "Z374-82-street-cn"
LAT0, LON0 = 53.5836, -113.4673
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z374-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z374_82_street_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 23.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-37813201, 37831901, 37831896],
        far=23.4,
        rail=(-4.65, 0.0, 4.7, 9.3, 13.6),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [472538993, 472538997]}
RAIL = []
DECKS = [
    dict(name='R', ab='82240-1', chain='R', way=37831901, a0=5.5, skew=0.0, spans=(8.8, 12.5, 12.5, 8.8), wd=24.3, t=(-8.6, 15.7), n=9, cols=[-6.8, -1.6, 3.5, 8.7, 13.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.0, clr=5.0, lamps=0.0, rail=(-4.65, 0.0, 4.7, 9.3, 13.6), lanes=1),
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
