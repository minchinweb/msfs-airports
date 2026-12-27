"""W334 Whitemud / 170 Street: 170 Street over Whitemud Drive, one bridge each way

Sourced (docs/edmonton-bridges/reference/W334-whitemud-170-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82068-2, 82068-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W334", "Whitemud / 170 Street"
DATUM = 665.00
F = "W334-whitemud-170-street"
LAT0, LON0 = 53.5122, -113.6153
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w334-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w334_whitemud_170_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 15.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[
            474361906,
            930880556,
            471789677,
            471789676,
            22916316,
            20982667,
            471789695,
            471789681,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[22916819, 931898911, 471789687, 136340674, 22916313, 471789678, 22916812],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22916687, 263671539, 272706334, 272706347]}
RAIL = []
DECKS = [
    dict(name='S', ab='82068-2', chain='S', way=22916316, a0=13.9, skew=-0.33, spans=(39.5, 41), wd=18.27, t=(-6.39, 11.53), t1=(-6.67, 11.6), n=7, cols=[-4.8, 0.1, 5.0, 9.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='N', ab='82068-1', chain='N', way=22916313, a0=12.5, skew=0.0, spans=(33, 38), wd=14.33, t=(-5.57, 8.69), t1=(-4.67, 9.66), n=5, cols=[-3.8, 1.6, 6.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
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
