"""A110 Highway 16A / Highway 60: Highway 60 over Highway 16A, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/A110-highway-16a-highway-60 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (77521-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "A110", "Highway 16A / Highway 60"
DATUM = 710.00
F = "A110-highway-16a-highway-60"
LAT0, LON0 = 53.5413, -113.7626
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/a110-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_a110_highway_16a_highway_60"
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
        ways=[278419616, 479256469, 31682306, 479256478, 278419618],
        far=4.8,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[666394518, 666394512, 666394515, 666394516, 23603845],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [27127468, 735358834]}
RAIL = []
DECKS = [
    dict(name='N', ab='77521-1', chain='N', way=31682306, a0=4.5, skew=0.0, spans=(24.4, 32, 27.4, 24.4), wd=7.25, t=(-4.27, 2.98), n=3, cols=[-2.5, 1.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=3.6, t_c=0.0),
    dict(name='S', ab='77521-1', chain='S', way=666394515, twin='N', skew=0.0, spans=(24.4, 27.4, 32, 24.4), wd=11.35, t=(-8.37, 2.98), n=4, cols=[-6.6, -2.7, 1.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(2.15, 2.98, 0.16)], lamps=[(28.9, -1), (88.3, -1)]),
    "S": dict(lamps=[(28.4, -1), (87.8, -1)]),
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
