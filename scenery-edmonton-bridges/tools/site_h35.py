"""H35 Henday / Callingwood Road (62 Avenue): Callingwood Road (62 Avenue) over Henday Drive, one three-span structure for both directions

Sourced (docs/edmonton-bridges/reference/H35-henday-callingwood-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85010-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H35", "Henday / Callingwood Road (62 Avenue)"
DATUM = 690.00
F = "H35-henday-callingwood-road"
LAT0, LON0 = 53.4943, -113.6591
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h35-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h35_henday_callingwood_road"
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
    "E": dict(
        ways=[
            221139491,
            471785904,
            471785903,
            130086437,
            471785895,
            471785893,
            471785894,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[
            930821615,
            1293344249,
            1293344250,
            130086438,
            471785898,
            471785897,
            130086434,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22916045, 847002355, 966253643]}
RAIL = []
DECKS = [
    dict(name='E', ab='85010-1', chain='E', way=130086437, a0=10.4, skew=0.16, spans=(44.008, 45.808, 32.906), wd=16.47, t=(-9.82, 6.65), n=6, cols=[-8.0, -1.6, 4.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-1.8),
    dict(name='W', ab='85010-1', chain='W', way=130086438, twin='E', skew=0.16, spans=(32.906, 45.808, 44.008), wd=16.14, t=(-9.49, 6.65), n=6, cols=[-7.7, -1.4, 4.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-1.8),
]  # fmt: skip
MARKS = {
    "E": dict(strips=[(5.75, 6.65, 0.16)], lamps=[(44.0, -1), (89.8, -1)]),
    "W": dict(
        strips=[(5.75, 6.65, 0.16), (-8.99, -6.49, 0.18)],
        lamps=[(32.9, -1), (78.7, -1)],
    ),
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
