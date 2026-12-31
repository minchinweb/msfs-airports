"""M352 CN over Highway 15: the CN railway over Highway 15, a single track on steel girders

Sourced (docs/edmonton-bridges/reference/M352-highway-15-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76701-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, the two spans added for the highway twinning (14.2 m each, from the 78 m bridge in OSM less the 1967 spans), girder colour.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "M352", "CN over Highway 15"
DATUM = 618.00
F = "M352-highway-15-cn"
LAT0, LON0 = 53.7106, -113.2425
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/m352-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_m352_highway_15_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1309105184, 37837448, -37837447], far=7.4, rail=(0.0,), app=(90.0, 90.0)
    ),
}
YH = {"under": [776655667, 1028947678]}
RAIL = []
DECKS = [
    dict(name='R', ab='76701-1', chain='R', way=37837448, a0=0.0, skew=0.0, spans=(14.2, 14.2, 15.5, 15.5, 15.5, 3.4), wd=4.8, t=(-2.4, 2.4), n=3, cols=[0.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.5, clr=5.0, lamps=0.0, cut=1.5, rail=(0.0,), lanes=1),
]  # fmt: skip
MARKS = {}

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
