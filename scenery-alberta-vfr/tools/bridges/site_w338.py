"""W338 Whitemud / 53 Avenue: 53 Avenue over Whitemud Drive, south of the Quesnell Bridge

Sourced (docs/edmonton-bridges/reference/W338-whitemud-53-avenue NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (78531-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W338", "Whitemud / 53 Avenue"
DATUM = 663.00
F = "W338-whitemud-53-avenue"
LAT0, LON0 = 53.4904, -113.572
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w338-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w338_whitemud_53_avenue"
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
    "W": dict(
        ways=[
            1494538189,
            471795505,
            471795504,
            53272020,
            471795508,
            471795506,
            31709894,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "E": dict(
        ways=[31709201, 471795518, 471795516, 53272021, 471795522, 471795520, 27258932],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [537301827, 1275486047]}
RAIL = []
DECKS = [
    dict(name='W', ab='78531-1', chain='W', way=53272020, a0=0.1, skew=0.0, spans=(32, 32), wd=15.54, t=(-7.88, 7.66), n=6, cols=[-6.1, -0.1, 5.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='E', ab='78531-1', chain='E', way=53272021, twin='W', skew=0.0, spans=(32, 32), wd=14.79, t=(-7.13, 7.66), n=5, cols=[-5.3, 0.3, 5.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "W": dict(strips=[(5.75, 7.66, 0.16), (-7.38, -5.7, 0.18)]),
    "E": dict(strips=[(5.75, 7.66, 0.16), (-6.63, -5.7, 0.18)]),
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
