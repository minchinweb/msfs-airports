"""Y63 Highway 16 / Highway 60: Highway 60 over Highway 16, two three-span bridges

Sourced (docs/edmonton-bridges/reference/Y63-highway-16-highway-60 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (78802-1, 78802-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y63", "Highway 16 / Highway 60"
DATUM = 675.00
F = "Y63-highway-16-highway-60"
LAT0, LON0 = 53.5698, -113.7633
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y63-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y63_highway_16_highway_60"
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
        ways=[666394503, 25420859, 25420858, 666394502, 755543258],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[263728589, 666394501, 25420857, 666394504], far=8.4, app=(90.0, 90.0)
    ),
}
YH = {"under": [23603579, 61132571, 279472324]}
RAIL = []
DECKS = [
    dict(name='N', ab='78802-1', chain='N', way=25420859, a0=6.0, skew=0.0, spans=(34, 34, 28), wd=9.4, t=(-4.57, 4.83), t1=(-5.02, 3.97), n=3, cols=[-2.8, 3.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='78802-2', chain='S', way=25420857, a0=8.1, skew=0.0, spans=(28, 34, 34), wd=12.05, t=(-6.88, 5.17), t1=(-6.59, 5.17), n=4, cols=[-5.1, -0.9, 3.4], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(lamps=[(40.0, -1)]),
    "S": dict(lamps=[(36.0, -1)]),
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
