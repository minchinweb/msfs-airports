"""Z368 Victoria Trail / Kennedale Ravine: Victoria Trail over the Kennedale Ravine, one two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Z368-victoria-trail-kennedale NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79326-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z368", "Victoria Trail / Kennedale Ravine"
DATUM = 620.00
F = "Z368-victoria-trail-kennedale"
LAT0, LON0 = 53.5859, -113.3845
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z368-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z368_victoria_trail_kennedale"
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
    "N": dict(ways=[459316977, 25793025, 1341453719], far=8.4, app=(90.0, 90.0)),
    "S": dict(
        ways=[611328649, 28587234, 459316975, 459316973], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": [75609769]}
RAIL = []
DECKS = [
    dict(name='N', ab='79326-1', chain='N', way=25793025, a0=10.9, skew=0.0, spans=(51.5, 51.5), wd=14.2, t=(-7.99, 6.21), n=5, cols=[-6.2, -0.9, 4.4], cap_mid=True, r=0.5, gsw='RUST', dmax=2.6, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='79326-1', chain='S', way=28587234, twin='N', skew=0.0, spans=(51.5, 51.5), wd=11.0, t=(-4.79, 6.21), n=4, cols=[-3.0, 4.4], cap_mid=True, r=0.5, gsw='RUST', dmax=2.6, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(3.95, 6.21, 0.16), (-7.49, -5.7, 0.18)]),
    "S": dict(strips=[(3.95, 6.21, 0.16)], lamps=[(36.6, -1), (72.2, -1), (107.0, -1)]),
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
