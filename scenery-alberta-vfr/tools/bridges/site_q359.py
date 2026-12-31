"""Q359 St. Albert Trail / Sir Winston Churchill Avenue: St. Albert Trail over Sir Winston Churchill Avenue, one three-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q359-st-albert-trail-churchill NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75215-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q359", "St. Albert Trail / Sir Winston Churchill Avenue"
DATUM = 663.00
F = "Q359-st-albert-trail-churchill"
LAT0, LON0 = 53.6321, -113.6224
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q359-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q359_st_albert_trail_churchill"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = 0.3  # the sim's road showed through (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(ways=[60111959, 52431039, 458252447], far=12.0, app=(90.0, 90.0)),
    "S": dict(ways=[458252443, 52431038, 438492287], far=12.0, app=(90.0, 90.0)),
}
YH = {"under": [692143491, 1360832758]}
RAIL = []
DECKS = [
    dict(name='N', ab='75215-1', chain='N', way=52431039, a0=5.4, skew=-0.085, spans=(13.5, 23.1, 12.1), wd=15.54, t=(-9.45, 6.09), n=6, cols=[-7.6, -1.7, 4.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='S', ab='75215-1', chain='S', way=52431038, twin='N', skew=-0.085, spans=(12.1, 23.1, 13.5), wd=16.03, t=(-9.95, 6.08), n=6, cols=[-8.2, -1.9, 4.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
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
