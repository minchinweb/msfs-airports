"""Q99 QE2 / 41 Avenue SW: 41 Avenue SW over the QE2, the CPKC railway and Blackmud Creek

Sourced (docs/edmonton-bridges/reference/Q99-qe2-41-avenue-sw NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85160-1, 85161-1, 85161-2, 00984-2): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q99", "QE2 / 41 Avenue SW"
DATUM = 686.00
F = "Q99-qe2-41-avenue-sw"
LAT0, LON0 = 53.3964, -113.5102
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q99-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q99_qe2_41_avenue_sw"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1200.0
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
            381449214,
            381449215,
            381449216,
            543327374,
            381449208,
            980519342,
            381449219,
            469430385,
            381449220,
            1278385252,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[
            543404095,
            293592069,
            293592074,
            980519341,
            1597329993,
            103584441,
            980519338,
            276815469,
            459391559,
            103583654,
            1275979078,
            25477960,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "RR": dict(ways=[381271389, 381271390, 381271397], far=4.8, app=(90.0, 90.0)),
}
YH = {"under": [422533830, 543327373, 610941861, 980519339, 1417273333]}
RAIL = [373808513, 488355641, 488355646]
DECKS = [
    dict(name='E', ab='85160-1', chain='E', way=381449208, ways=[381449208, 980519342], a0=3.6, skew=0.67, spans=(61, 52, 52, 70), wd=14.46, t=(-9.15, 5.31), n=5, cols=[-7.4, -1.9, 3.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='W', ab='85160-1', chain='W', way=1597329993, ways=[1597329993, 103584441, 980519338], twin='E', skew=0.67, spans=(70, 52, 52, 61), wd=19.42, t=(-14.1, 5.32), n=7, cols=[-12.3, -7.0, -1.8, 3.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='ER', ab='85161-1', chain='E', way=381449220, a0=-2.4, skew=0.36, spans=(53,), wd=14.27, t=(-8.52, 5.75), n=5, cols=[-6.7, -1.4, 4.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='WR', ab='85161-1', chain='W', way=293592069, twin='ER', skew=0.36, spans=(53,), wd=16.96, t=(-11.2, 5.76), n=6, cols=[-9.4, -4.9, -0.5, 4.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='RR', ab='85161-2', chain='RR', way=381271390, a0=2.5, skew=-0.38, spans=(51.5, 37.685), wd=10.78, t=(-5.27, 5.09), t1=(-5.23, 5.55), n=4, cols=[-3.7, 3.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=3.6, t_c=0.0),
    dict(name='EC', ab='00984-2', chain='E', way=381449215, a0=8.7, skew=0.0, spans=(48.5,), wd=16.75, t=(-10.05, 6.7), n=6, cols=[-8.2, -1.7, 4.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='WC', ab='00984-2', chain='W', way=103583654, twin='EC', skew=0.0, spans=(48.5,), wd=28.17, t=(-21.47, 6.7), n=10, cols=[-19.7, -14.8, -9.8, -4.9, -0.0, 4.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "ER": dict(strips=[(3.95, 5.75, 0.16)]),
    "WR": dict(strips=[(3.95, 5.76, 0.16), (-10.7, -7.54, 0.18)]),
    "WC": dict(strips=[(3.95, 6.7, 0.16), (-20.97, -19.79, 0.18)]),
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
