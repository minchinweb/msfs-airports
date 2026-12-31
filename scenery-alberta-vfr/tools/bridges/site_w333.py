"""W333 Whitemud / 178 Street: 178 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W333-whitemud-178-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82066-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W333", "Whitemud / 178 Street"
DATUM = 669.00
F = "W333-whitemud-178-street"
LAT0, LON0 = 53.5121, -113.63
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w333-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w333_whitemud_178_street"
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
            930821611,
            930821608,
            471787822,
            471787821,
            106222104,
            471787828,
            471787827,
            930821607,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            930821614,
            930821604,
            471787833,
            471787832,
            22916309,
            471787824,
            471787823,
            930821613,
            930821603,
        ],
        far=12.0,
        app=(72.0, 90.0),
    ),
}
YH = {"under": [22892578, 22916689, 272706334, 272706347]}
RAIL = []
DECKS = [
    dict(name='S', ab='82066-1', chain='S', way=106222104, a0=3.5, skew=0.0, spans=(32, 30), wd=16.71, t=(-8.39, 8.32), n=6, cols=[-6.6, -0.0, 6.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='N', ab='82066-1', chain='N', way=22916309, twin='S', skew=0.0, spans=(32, 30), wd=12.89, t=(-4.57, 8.32), n=5, cols=[-2.8, 1.9, 6.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(5.75, 8.32, 0.16), (-7.89, -5.7, 0.18)]),
    "N": dict(strips=[(5.75, 8.32, 0.16)]),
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
