"""W390 Whitemud / 99 Street: 99 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W390-whitemud-99-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82062-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W390", "Whitemud / 99 Street"
DATUM = 665.00
F = "W390-whitemud-99-street"
LAT0, LON0 = 53.4804, -113.4861
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w390-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w390_whitemud_99_street"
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
            127359428,
            653813485,
            471464729,
            471464726,
            22916361,
            22916362,
            1290324190,
            -127359419,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            127359419,
            127359415,
            471464721,
            471464720,
            127359422,
            471464733,
            471464731,
            127359409,
            478811733,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [62049776, 653813488]}
RAIL = []
DECKS = [
    dict(name='S', ab='82062-1', chain='S', way=22916361, a0=3.6, skew=0.0, spans=(21, 19.6), wd=16.78, t=(-10.03, 6.75), n=6, cols=[-8.2, -3.8, 0.6, 5.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='82062-1', chain='N', way=127359422, twin='S', skew=0.0, spans=(21, 19.6), wd=14.62, t=(-7.87, 6.75), n=5, cols=[-6.1, -0.6, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 6.75, 0.16), (-9.53, -8.22, 0.18)]),
    "N": dict(strips=[(3.95, 6.75, 0.16), (-7.37, -5.9, 0.18)]),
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
