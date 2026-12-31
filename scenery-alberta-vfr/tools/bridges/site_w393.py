"""W393 Whitemud / 86 Street: 86 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W393-whitemud-86-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79368-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W393", "Whitemud / 86 Street"
DATUM = 683.00
F = "W393-whitemud-86-street"
LAT0, LON0 = 53.4849, -113.4533
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w393-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w393_whitemud_86_street"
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
        ways=[1295605842, 632482582, 693125361, 22916385, 176680448],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[27275978, 27275982, 27276008, 1349649269, 632482578],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [1286175459, 1286990527]}
RAIL = []
DECKS = [
    dict(name='S', ab='79368-1', chain='S', way=22916385, a0=-0.5, skew=0.0, spans=(33.3, 34.2), wd=12.56, t=(-6.1, 6.46), n=4, cols=[-4.3, 0.2, 4.7], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='79368-1', chain='N', way=27275982, twin='S', skew=0.0, spans=(33.3, 34.2), wd=14.53, t=(-8.07, 6.46), n=5, cols=[-6.3, -0.8, 4.7], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 6.46, 0.16)]),
    "N": dict(strips=[(3.95, 6.46, 0.16), (-7.57, -5.73, 0.18)]),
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
