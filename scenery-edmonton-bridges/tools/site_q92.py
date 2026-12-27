"""Q92 Highway 2 / Township Road 490: Township Road 490 over Highway 2, a two-way four-span bridge

Sourced (docs/edmonton-bridges/reference/Q92-highway-2-township-490 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75677-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q92", "Highway 2 / Township Road 490"
DATUM = 748.00
F = "Q92-highway-2-township-490"
LAT0, LON0 = 53.1922, -113.5982
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q92-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q92_highway_2_township_490"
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
    "B": dict(
        ways=[
            478851115,
            478851114,
            478851111,
            478851110,
            31709907,
            478853397,
            478853396,
            478853395,
            478853394,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [31707101, 179391746, 323125532, 1304521332]}
RAIL = []
DECKS = [
    dict(name='B', ab='75677-1', chain='B', way=31709907, a0=-2.6, skew=0.113, spans=(13.1, 30, 30.8, 13.1), wd=11.94, t=(-5.78, 6.16), t1=(-6.11, 5.75), n=4, cols=[-1.9, 1.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.2, clr=5.0, lamps=0.0, lanes=1, carriage=11.34),
]  # fmt: skip
MARKS = {
    "B": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6]),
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
