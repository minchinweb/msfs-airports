"""Q96 QE2 / Airport Road: Airport Road over the QE2 (Highway 2) at Edmonton International, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q96-qe2-airport-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75066-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps every 45 m on the north side (street photos show them on the bridge, not their exact places) and the median barrier.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q96", "QE2 / Airport Road"
DATUM = 718.00
F = "Q96-qe2-airport-road"
LAT0, LON0 = 53.3088, -113.5489
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q96-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q96_qe2_airport_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "W": dict(
        ways=[764285857, 475820018, 31708961, 1275498153, 479687403, 479687400],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "E": dict(
        ways=[
            475818528,
            764285839,
            103596617,
            475820019,
            537266146,
            479687408,
            764285879,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [23191812, 174974165, 297609618, 537266145]}
RAIL = []
DECKS = [
    dict(name='W', ab='75066-1', chain='W', way=31708961, a0=6.0, skew=0.0, spans=(45.1, 45.1, 45.1, 45.1), wd=9.46, t=(-4.91, 4.55), n=3, cols=[-1.0], cap_mid=True, r=0.9, gsw='CONCD', dmax=2.0, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=8.86),
    dict(name='E', ab='75066-1', chain='E', way=103596617, twin='W', skew=0.0, spans=(45.1, 45.1, 45.1, 45.1), wd=10.93, t=(-6.38, 4.55), n=4, cols=[-1.0], cap_mid=True, r=0.9, gsw='CONCD', dmax=2.0, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=1, carriage=10.33),
]  # fmt: skip
MARKS = {
    "W": dict(
        dash=[0.0],
        solid=[-3.6],
        yellow=[3.6],
        lamps=[(29.5, -1), (74.6, -1), (119.7, -1), (164.8, -1)],
        strips=[(3.9, 4.55, 0.6)],
    ),
    "E": dict(dash=[0.0], solid=[-3.6], yellow=[3.6], strips=[(3.9, 4.55, 0.6)]),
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
