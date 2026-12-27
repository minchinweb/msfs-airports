"""Q100 Calgary Trail / Ellerslie Road: Ellerslie Road over Calgary Trail and Gateway Boulevard, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q100-ellerslie-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85040-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q100", "Calgary Trail / Ellerslie Road"
DATUM = 681.00
F = "Q100-ellerslie-road"
LAT0, LON0 = 53.4248, -113.4931
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q100-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q100_ellerslie_road"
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
    "E": dict(
        ways=[
            25477683,
            1431812493,
            1290113790,
            428656828,
            470243670,
            470243669,
            22917141,
            470241054,
            470241053,
            469458666,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[
            473547351,
            469458634,
            469458632,
            55208042,
            469458625,
            469458623,
            55208050,
            1290113787,
            1290113788,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22928843, 52431017, 428798590, 1290187871]}
RAIL = []
DECKS = [
    dict(name='E', ab='85040-1', chain='E', way=22917141, a0=6.4, skew=0.0, spans=(29.5, 33.5, 33.5, 29.5), wd=12.49, t=(-6.42, 6.07), n=4, cols=[-4.6, -0.2, 4.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.5),
    dict(name='W', ab='85040-1', chain='W', way=55208042, twin='E', skew=0.0, spans=(29.5, 33.5, 33.5, 29.5), wd=13.36, t=(-7.29, 6.07), n=5, cols=[-5.5, -0.6, 4.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-0.8),
]  # fmt: skip
MARKS = {
    "E": dict(
        strips=[(-5.92, -5.7, 0.18)],
        lamps=[(13.7, -1), (47.0, -1), (80.5, -1), (114.0, -1)],
    ),
    "W": dict(lamps=[(13.7, -1), (47.0, -1), (80.5, -1), (114.0, -1)]),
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
