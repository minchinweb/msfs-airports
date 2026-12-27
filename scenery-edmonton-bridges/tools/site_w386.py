"""W386 Whitemud / 122 Street and 119 Street: 122 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W386-whitemud-122-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82067-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W386", "Whitemud / 122 Street and 119 Street"
DATUM = 658.00
F = "W386-whitemud-122-street"
LAT0, LON0 = 53.4831, -113.5412
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w386-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w386_whitemud_122_street"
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
    "S": dict(
        ways=[
            31709093,
            1112423227,
            459579454,
            459579453,
            49737199,
            31708132,
            459579448,
            459579447,
            31710635,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            1278167598,
            1278167599,
            1278167595,
            459579446,
            459579445,
            22916344,
            459579456,
            459579455,
            1112423221,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [37691556, 297282304]}
RAIL = []
DECKS = [
    dict(name='S', ab='82067-1', chain='S', way=49737199, a0=3.0, skew=0.0, spans=(29.5, 30.5), wd=16.99, t=(-9.2, 7.79), n=6, cols=[-7.4, -2.9, 1.5, 6.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='82067-1', chain='N', way=22916344, twin='S', skew=0.0, spans=(29.5, 30.5), wd=13.81, t=(-6.02, 7.79), n=5, cols=[-4.2, 0.9, 6.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 7.79, 0.16), (-8.7, -6.89, 0.18)]),
    "N": dict(strips=[(5.75, 7.79, 0.16)]),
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
