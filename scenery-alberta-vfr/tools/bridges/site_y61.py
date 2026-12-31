"""Y61 Highway 16 / Century Road: Century Road over Highway 16, one two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Y61-highway-16-century-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (78360-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y61", "Highway 16 / Century Road"
DATUM = 668.00
F = "Y61-highway-16-century-road"
LAT0, LON0 = 53.5697, -113.8854
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y61-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y61_highway_16_century_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_UNDER = 2.5  # the ends stood above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[
            675739344,
            479255486,
            479255485,
            23603740,
            573006363,
            31682270,
            263663928,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[675739356, 31687971, 573006358, 31677749, 31673704, 479255480, 31689286],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [313691994, 316172896]}
RAIL = []
DECKS = [
    dict(name='N', ab='78360-1', chain='N', way=23603740, ways=[23603740, 573006363], a0=11.9, skew=0.0, spans=(40, 40), wd=10.1, t=(-4.6, 5.5), n=4, cols=[-2.8, 3.7], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='78360-1', chain='S', way=573006358, ways=[573006358, 31677749], twin='N', skew=0.0, spans=(40, 40), wd=11.8, t=(-6.29, 5.51), n=4, cols=[-4.5, -0.4, 3.7], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, level=(9.33, 9.28), lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(3.95, 5.5, 0.16)], lamps=[(51.9, -1)]),
    "S": dict(lamps=[(49.1, -1)]),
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
