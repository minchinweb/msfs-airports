"""Q101 Calgary Trail / 23 Avenue: 23 Avenue over Calgary Trail, Gateway Boulevard and the CN railway, two bridges each way

Sourced (docs/edmonton-bridges/reference/Q101-23-avenue NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85249-2, 85249-1, 85249-4, 85249-3): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q101", "Calgary Trail / 23 Avenue"
DATUM = 678.00
F = "Q101-23-avenue"
LAT0, LON0 = 53.4539, -113.4921
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q101-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q101_23_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 15.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "E": dict(
        ways=[
            1597089924,
            470686685,
            666327943,
            40711311,
            666327942,
            666327946,
            40711331,
            617225325,
            1280479683,
            1280479682,
            470686676,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[
            474372480,
            40710415,
            617225316,
            666327948,
            666327947,
            536759070,
            617225320,
            470686680,
            470686679,
            449971290,
            1597087833,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [83027913, 513666085, 513666088, 513666090, 513666093]}
RAIL = [1377311995]
DECKS = [
    dict(name='E', ab='85249-2', chain='E', way=40711311, a0=3.4, skew=0.0, spans=(23.7, 22.7), wd=22.77, t=(-9.86, 12.91), t1=(-10.22, 12.23), n=8, cols=[-8.1, -3.3, 1.5, 6.3, 11.1], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=1.0),
    dict(name='W', ab='85249-1', chain='W', way=536759070, a0=0.1, skew=0.0, spans=(26.1, 22.7), wd=22.73, t=(-12.94, 9.79), t1=(-12.69, 9.77), n=8, cols=[-11.1, -6.4, -1.6, 3.2, 8.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=-0.5),
    dict(name='ER', ab='85249-4', chain='E', way=40711331, a0=2.4, skew=0.0, spans=(22.5,), wd=25.24, t=(-15.9, 9.34), t1=(-11.97, 8.93), n=9, cols=[-14.1, -8.7, -3.3, 2.1, 7.5], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, level=(10.8, 10.4), lanes=3, carriage=10.8, t_c=0.0),
    dict(name='WR', ab='85249-3', chain='W', way=617225316, a0=-1.6, skew=0.0, spans=(22.5,), wd=29.96, t=(-14.95, 8.25), t1=(-20.86, 9.1), n=11, cols=[-16.5, -11.3, -6.0, -0.7, 4.6, 9.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, level=(10.4, 10.7), lanes=5, carriage=18.0, t_c=0.0),
]  # fmt: skip
MARKS = {
    "E": dict(strips=[(-9.54, -7.5, 0.18)]),
    "W": dict(strips=[(-12.32, -10.47, 0.18)]),
    "ER": dict(strips=[(-13.44, -8.48, 0.18)]),
    "WR": dict(strips=[(-17.41, -15.52, 0.18)]),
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
