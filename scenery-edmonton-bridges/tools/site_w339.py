"""W339 Whitemud / Rainbow Valley: Whitemud Drive over Whitemud Creek and Rainbow Valley Road, with the Rainbow Valley Road creek bridge

Sourced (docs/edmonton-bridges/reference/W339-whitemud-rainbow-valley NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (78818-2, 78818-1, 00435-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W339", "Whitemud / Rainbow Valley"
DATUM = 624.00
F = "W339-whitemud-rainbow-valley"
LAT0, LON0 = 53.4827, -113.5547
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w339-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w339_whitemud_rainbow_valley"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 17.9
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "E": dict(ways=[246568258, 22916338, 1112423222], far=14.3, app=(90.0, 90.0)),
    "W": dict(
        ways=[1112423225, 1569625316, 25507891, 1289313681], far=17.9, app=(90.0, 90.0)
    ),
    "RV": dict(
        ways=[-643010109, 643010108, 693873021, 25475935, 25475936],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [693873011, 693873018, 835116756]}
RAIL = []
DECKS = [
    dict(name='E', ab='78818-2', chain='E', way=22916338, a0=30.5, skew=0.0, spans=(42.7, 51.8, 51.8, 42.7), wd=16.66, t=(-10.72, 5.94), t1=(-10.76, 5.39), n=6, cols=[-8.9, -2.4, 4.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='W', ab='78818-1', chain='W', way=25507891, a0=12.4, skew=0.0, spans=(42.7, 51.8, 51.8, 42.7), wd=15.39, t=(-7.41, 7.6), t1=(-7.65, 7.74), n=6, cols=[-5.8, 0.1, 6.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='RV', ab='00435-1', chain='RV', way=25475935, a0=3.9, skew=0.0, spans=(16.7, 16.8, 13.6), wd=14.32, t=(-8.33, 5.99), t1=(-7.65, 3.63), n=5, cols=[-6.5, -1.2, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=13.72),
]  # fmt: skip
MARKS = {
    "RV": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6], strips=[(-7.49, -4.89, 0.18)]),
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
