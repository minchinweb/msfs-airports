"""Z369 137 Avenue over CN and LRT: 137 Avenue over the CN railway and the Capital Line, one three-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Z369-137-avenue-railway NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79482-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z369", "137 Avenue over CN and LRT"
DATUM = 651.00
F = "Z369-137-avenue-railway"
LAT0, LON0 = 53.5978, -113.4179
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z369-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z369_137_avenue_railway"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "E": dict(
        ways=[
            459171546,
            459171548,
            459171544,
            23603402,
            1595505104,
            1595505105,
            459171540,
            1595505107,
            1595505108,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[459171539, 1595505112, 28586557, 1595517067, 459171549, 1595517068],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = [203612512, 424299070, 424299291, 1308985566]
DECKS = [
    dict(name='E', ab='79482-1', chain='E', way=23603402, a0=1.7, skew=0.318, spans=(18.5, 33, 16.5), wd=19.02, t=(-12.3, 6.72), n=7, cols=[-10.5, -5.4, -0.2, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.5, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='W', ab='79482-1', chain='W', way=28586557, twin='E', skew=0.318, spans=(16.5, 33, 18.5), wd=20.02, t=(-13.3, 6.72), n=7, cols=[-11.5, -6.0, -0.6, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.5, clr=5.0, lamps=0.0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "E": dict(strips=[(-12.0, -9.2, 0.15)]),
    "W": dict(strips=[(-13.0, -10.2, 0.15)]),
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
