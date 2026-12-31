"""Q94 QE2 / 50 Avenue and Black Gold Drive, Leduc: the QE2 through Leduc, twin bridges over 50 Avenue and twin bridges over Black Gold Drive and the CPKC railway

Sourced (docs/edmonton-bridges/reference/Q94-qe2-leduc NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (75055-2, 75055-1, 75058-2, 75058-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q94", "QE2 / 50 Avenue and Black Gold Drive, Leduc"
DATUM = 729.00
F = "Q94-qe2-leduc"
LAT0, LON0 = 53.2613, -113.5628
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q94-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q94_qe2_leduc"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1000.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 10.7
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S1": dict(ways=[27127286, 39605246, 324613948], far=10.7, app=(90.0, 90.0)),
    "N1": dict(ways=[43525131, 42461236, 42461234], far=10.7, app=(90.0, 90.0)),
    "S2": dict(
        ways=[324613948, 43525146, 1290184424, 43421427], far=10.7, app=(90.0, 90.0)
    ),
    "N2": dict(ways=[297609632, 173803384, 1289625709], far=10.7, app=(90.0, 90.0)),
}
YH = {"under": [324613942, 478998301, 543327432]}
RAIL = [27007107]
DECKS = [
    dict(name='S1', ab='75055-2', chain='S1', way=39605246, a0=1.2, skew=0.0, spans=(13.7, 15.8, 13.7), wd=13.1, t=(-7.5, 5.6), n=5, cols=[-5.7, -1.0, 3.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=0.9, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N1', ab='75055-1', chain='N1', way=42461236, a0=1.8, skew=0.0, spans=(13.7, 15.8, 13.7), wd=13.1, t=(-7.1, 6.0), n=5, cols=[-5.3, -0.5, 4.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=0.9, clr=5.0, lamps=0.0, level=(6.3, 6.35), lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S2', ab='75058-2', chain='S2', way=43525146, a0=5.0, skew=0.0, spans=(14.6, 20.1, 20.1, 14.6), wd=13.1, t=(-8.41, 4.69), n=5, cols=[-6.6, -1.9, 2.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N2', ab='75058-1', chain='N2', way=173803384, a0=1.3, skew=0.0, spans=(14.6, 20.1, 20.1, 14.6), wd=13.28, t=(-6.41, 6.51), t1=(-6.25, 7.03), n=5, cols=[-4.8, 0.0, 4.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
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
