"""W389 Whitemud / 106 Street: 106 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W389-whitemud-106-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82064-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W389", "Whitemud / 106 Street"
DATUM = 663.00
F = "W389-whitemud-106-street"
LAT0, LON0 = 53.4812, -113.5043
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w389-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w389_whitemud_106_street"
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
        ways=[
            1365892171,
            471464773,
            471464770,
            666334101,
            478819177,
            263671529,
            471464760,
            471464759,
            263671530,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            539246726,
            471464766,
            471464765,
            22916353,
            471464777,
            666334100,
            471464775,
            22916352,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [576869350, 576869355]}
RAIL = []
DECKS = [
    dict(name='S', ab='82064-1', chain='S', way=263671529, a0=0.8, skew=0.32, spans=(33, 26), wd=14.23, t=(-8.18, 6.05), n=5, cols=[-6.4, -1.1, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='82064-1', chain='N', way=22916353, twin='S', skew=0.32, spans=(33, 26), wd=14.17, t=(-8.13, 6.04), n=5, cols=[-6.3, -1.0, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 6.05, 0.16), (-7.68, -5.86, 0.18)]),
    "N": dict(strips=[(3.95, 6.04, 0.16), (-7.63, -5.89, 0.18)]),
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
