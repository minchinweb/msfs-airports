"""W336 Whitemud / 156 Street: 156 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W336-whitemud-156-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76681-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W336", "Whitemud / 156 Street"
DATUM = 665.00
F = "W336-whitemud-156-street"
LAT0, LON0 = 53.512, -113.5904
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w336-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w336_whitemud_156_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[-22916326, 262625851, 694338429, 25748734], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": [930880509, 930880554]}
RAIL = []
DECKS = [
    dict(name='S', ab='76681-1', chain='S', way=262625851, ways=[262625851, 694338429], a0=1.5, skew=0.0, spans=(12.3, 22.9, 23.8, 11.4), wd=21.62, t=(-10.78, 9.99), t1=(-11.39, 10.23), n=8, cols=[-9.4, -3.4, 2.6, 8.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=21.02),
]  # fmt: skip
MARKS = {
    "S": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6]),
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
