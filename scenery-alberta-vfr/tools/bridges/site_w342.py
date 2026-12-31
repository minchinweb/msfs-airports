"""W342 Whitemud / 50 Street: 50 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W342-whitemud-50-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (80624-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W342", "Whitemud / 50 Street"
DATUM = 677.00
F = "W342-whitemud-50-street"
LAT0, LON0 = 53.4873, -113.4182
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w342-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w342_whitemud_50_street"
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
        ways=[26025956, 136339001, 98294677, 471509113, 471509111, 1112423200],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            1112423208,
            471509120,
            471509119,
            26026123,
            26025983,
            457922119,
            37888589,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [102756467, 1288309838]}
RAIL = []
DECKS = [
    dict(name='S', ab='80624-1', chain='S', way=98294677, a0=0.8, skew=-0.1, spans=(33.8, 35), wd=15.99, t=(-5.87, 10.12), n=6, cols=[-4.1, 2.1, 8.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='80624-1', chain='N', way=26026123, twin='S', skew=-0.1, spans=(33.8, 35), wd=18.81, t=(-8.68, 10.13), n=7, cols=[-6.9, -1.8, 3.3, 8.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 10.12, 0.16)]),
    "N": dict(strips=[(3.95, 10.13, 0.16), (-8.18, -6.0, 0.18)]),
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
