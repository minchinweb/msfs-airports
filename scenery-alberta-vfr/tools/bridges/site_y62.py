"""Y62 Highway 16 / Highway 44: Highway 44 over Highway 16, one skewed two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Y62-highway-16-highway-44 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (80965-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y62", "Highway 16 / Highway 44"
DATUM = 666.00
F = "Y62-highway-16-highway-44"
LAT0, LON0 = 53.5703, -113.8091
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y62-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y62_highway_16_highway_44"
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
        ways=[256452317, 23603660, 23603658, 764529421, 479253351, 479253352],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[764529430, 764529423, 764529427, 764529426, 764529432],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [1288247428, 1289581020]}
RAIL = []
DECKS = [
    dict(name='N', ab='80965-1', chain='N', way=23603658, ways=[23603658, 764529421], a0=0.8, skew=0.39, spans=(42, 42), wd=10.68, t=(-5.9, 4.78), n=4, cols=[-4.1, 3.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='80965-1', chain='S', way=764529427, twin='N', skew=0.39, spans=(42, 42), wd=10.58, t=(-5.8, 4.78), n=4, cols=[-4.0, 3.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), level=(9.13, 9.72), lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(lamps=[(42.8, -1)]),
    "S": dict(lamps=[(42.7, -1)]),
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
