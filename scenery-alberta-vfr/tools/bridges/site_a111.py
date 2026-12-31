"""A111 Highway 16A / Winterburn Road: Winterburn Road over Highway 16A, one three-span structure for both directions

Sourced (docs/edmonton-bridges/reference/A111-highway-16a-winterburn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (72705-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "A111", "Highway 16A / Winterburn Road"
DATUM = 696.00
F = "A111-highway-16a-winterburn"
LAT0, LON0 = 53.5412, -113.6887
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/a111-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_a111_highway_16a_winterburn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[937887475, 937887469, 937887478, 23603951, 1340971558, 61331058],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[327360305, 327360309, 937887477, 327360308], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": [23427163, 613253391, 660854469, 937887472]}
RAIL = []
DECKS = [
    dict(name='N', ab='72705-1', chain='N', way=23603951, a0=0.1, skew=0.0, spans=(30.5, 51.8, 30.5), wd=8.74, t=(-4.47, 4.27), n=3, cols=[-2.7, 2.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='72705-1', chain='S', way=327360309, twin='N', skew=0.0, spans=(30.5, 51.8, 30.5), wd=9.56, t=(-5.29, 4.27), n=3, cols=[-3.5, 2.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(lamps=[(4.2, -1), (40.0, -1), (73.0, -1), (108.0, -1)]),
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
