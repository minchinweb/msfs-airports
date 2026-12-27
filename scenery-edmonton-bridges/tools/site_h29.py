"""H29 Henday / 111 Street: 111 Street over Henday Drive, one structure for both directions

Sourced (docs/edmonton-bridges/reference/H29-henday-111-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85019-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H29", "Henday / 111 Street"
DATUM = 684.00
F = "H29-henday-111-street"
LAT0, LON0 = 53.4347, -113.5195
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h29-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h29_henday_111_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[
            1276313022,
            542172230,
            1293344243,
            25500106,
            472497490,
            472497491,
            1275488357,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[
            1596485639,
            472497489,
            472497492,
            25500123,
            470226439,
            470226438,
            470226426,
            470226425,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22892471, 25477512, 115754669, 542172229]}
RAIL = []
DECKS = [
    dict(name='N', ab='85019-1', chain='N', way=25500106, a0=0.8, skew=0.0, spans=(55, 51), wd=13.94, t=(-7.23, 6.71), n=5, cols=[-5.4, -0.3, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=1.0),
    dict(name='S', ab='85019-1', chain='S', way=25500123, twin='N', skew=0.0, spans=(51, 55), wd=11.36, t=(-4.66, 6.7), n=4, cols=[-2.9, 1.0, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(-8.1, -4.9, 0.18)], lamps=[(16.0, -1), (91.0, -1)]),
    "S": dict(strips=[(3.95, 6.7, 0.16)], lamps=[(53.0, -1)]),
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
