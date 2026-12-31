"""Z370 50 Street over CN and LRT: 50 Street over the CN railway and the Capital Line, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Z370-50-street-railway NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79645-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z370", "50 Street over CN and LRT"
DATUM = 652.00
F = "Z370-50-street-railway"
LAT0, LON0 = 53.6001, -113.4144
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z370-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z370_50_street_railway"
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
    "N": dict(
        ways=[459171631, 28585693, 28585697, 127497002], far=12.0, app=(90.0, 90.0)
    ),
    "S": dict(
        ways=[459171612, 22940777, 23603416, 1596596196, 459171627],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = [203612513, 424289642, 1308985566]
DECKS = [
    dict(name='N', ab='79645-1', chain='N', way=28585693, a0=6.3, skew=-0.403, spans=(18, 29, 20, 16.5), wd=18.91, t=(-12.3, 6.61), n=7, cols=[-10.5, -5.4, -0.3, 4.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.4, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='S', ab='79645-1', chain='S', way=23603416, twin='N', skew=-0.403, spans=(16.5, 20, 29, 18), wd=17.31, t=(-10.7, 6.61), n=6, cols=[-8.9, -4.3, 0.2, 4.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.4, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(-12.0, -9.7, 0.15)]),
    "S": dict(strips=[(-10.4, -9.2, 0.15)]),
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
