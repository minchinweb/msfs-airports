"""W391 Whitemud / 97 Street: 97 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W391-whitemud-97-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79367-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W391", "Whitemud / 97 Street"
DATUM = 670.00
F = "W391-whitemud-97-street"
LAT0, LON0 = 53.4809, -113.4794
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w391-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w391_whitemud_97_street"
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
    "N": dict(ways=[22916364, 22916365, 126748948], far=8.4, app=(71.0, 90.0)),
}
YH = {"under": [653813487, 653813489, 653813491, 653813492]}
RAIL = []
DECKS = [
    dict(name='N', ab='79367-1', chain='N', way=22916365, a0=8.8, skew=-0.19, spans=(36.7, 40.5), wd=17.11, t=(-9.87, 7.24), n=6, cols=[-8.1, -3.6, 0.9, 5.4], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=16.51),
]  # fmt: skip
MARKS = {
    "N": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6], strips=[(-9.36, -6.32, 0.18)]),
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
