"""Q97 QE2 / Highway 19: Highway 19 over the QE2 (Highway 2) at Nisku, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q97-qe2-highway-19 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76845-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q97", "QE2 / Highway 19"
DATUM = 713.00
F = "Q97-qe2-highway-19"
LAT0, LON0 = 53.3379, -113.5489
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q97-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q97_qe2_highway_19"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 7.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "W": dict(
        ways=[
            478850026,
            1293972591,
            243567688,
            31711188,
            475819808,
            475819807,
            1055133538,
        ],
        far=7.0,
        app=(90.0, 90.0),
    ),
    "E": dict(
        ways=[
            1055133539,
            475819805,
            23245703,
            1595645542,
            23245704,
            478868161,
            478850022,
        ],
        far=7.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [23191759, 537266147, 1383438607, 1595645544]}
RAIL = []
DECKS = [
    dict(name='W', ab='76845-1', chain='W', way=31711188, a0=10.5, skew=0.0, spans=(45.3, 45, 45, 45.3), wd=10.55, t=(-5.3, 5.25), n=4, cols=[2.0], cap_mid=True, r=1.2, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=3.6, t_c=0.0),
    dict(name='E', ab='76845-1', chain='E', way=23245703, twin='W', skew=0.0, spans=(45.3, 45, 45, 45.3), wd=9.84, t=(-4.59, 5.25), n=3, cols=[2.0], cap_mid=True, r=1.2, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=3.6, t_c=0.0),
]  # fmt: skip
MARKS = {
    "W": dict(strips=[(2.15, 5.25, 0.16)]),
    "E": dict(strips=[(2.15, 5.25, 0.16)], lamps=[(45.3, -1), (90.3, -1), (135.3, -1)]),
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
