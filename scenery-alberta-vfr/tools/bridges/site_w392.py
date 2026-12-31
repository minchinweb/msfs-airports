"""W392 Whitemud / 91 Street: 91 Street over Whitemud Drive, one bridge each way

Sourced (docs/edmonton-bridges/reference/W392-whitemud-91-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (80781-2, 80781-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W392", "Whitemud / 91 Street"
DATUM = 672.00
F = "W392-whitemud-91-street"
LAT0, LON0 = 53.4829, -113.4669
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w392-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w392_whitemud_91_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = 0.3  # a patch of ground showed (2026-12-29)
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
            471200056,
            471464696,
            471464694,
            22916369,
            471464699,
            471464698,
            471464745,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            1278146842,
            1278146844,
            471464683,
            471464681,
            666339846,
            22916371,
            471464687,
            471464685,
            471486656,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [1112423229, 297282287]}
RAIL = []
DECKS = [
    dict(name='S', ab='80781-2', chain='S', way=22916369, a0=0.9, skew=-0.23, spans=(35.5, 35.5), wd=20.1, t=(-6.5, 13.6), n=7, cols=[-4.7, 0.8, 6.3, 11.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), lanes=4, carriage=14.4, t_c=2.5),
    dict(name='N', ab='80781-1', chain='N', way=22916371, a0=-0.6, skew=-0.23, spans=(33.9, 33.9), wd=22.7, t=(-9.1, 13.6), n=8, cols=[-7.3, -2.5, 2.2, 7.0, 11.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), lanes=2, carriage=7.2, t_c=-2.9),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(10.2, 12.4, 0.16)]),
    "N": dict(strips=[(1.6, 4.6, 0.16), (-8.8, -7.0, 0.18)]),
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
