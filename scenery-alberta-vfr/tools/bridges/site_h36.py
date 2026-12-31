"""H36 Henday / Whitemud west: Henday Drive over Whitemud Drive, with the ramps beside it, and the braided ramp to 87 Avenue

Sourced (docs/edmonton-bridges/reference/H36-henday-whitemud-west NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85008-1, 85008-2, 85008-18, 85007-8): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, the 2022 east ramp bridge (NR) at the level of the northbound deck (it is newer than the LiDAR), the southbound widening of the same year on its west side to Alberta's 24 m.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H36", "Henday / Whitemud west"
DATUM = 682.00
F = "H36-henday-whitemud-west"
LAT0, LON0 = 53.5141, -113.6585
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h36-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h36_henday_whitemud_west"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 14.3
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[
            847002357,
            847002358,
            847002359,
            22916049,
            847002376,
            847002372,
            847002351,
        ],
        far=14.3,
        inner=True,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[279661274, 1293344917, 847002370, 1021626968],
        far=14.3,
        inner=True,
        app=(90.0, 90.0),
    ),
    "SR": dict(
        ways=[279661274, 1293344915, 847002371, 1293344916, 39356912],
        far=4.8,
        app=(90.0, 90.0),
    ),
    "NR": dict(ways=[1021626981, 847002360, 847002362], far=4.8, app=(90.0, 90.0)),
    "BR": dict(
        ways=[847002373, 847002374, 116716944, 135929335], far=4.8, app=(90.0, 90.0)
    ),
}
YH = {"under": [39356912, 103697943, 471782370, 847002318, 847002320]}
RAIL = []
DECKS = [
    dict(name='N', ab='85008-1', chain='N', way=22916049, ways=[22916049, 847002376], a0=12.6, skew=0.0, spans=(49, 46), wd=17.65, t=(-10.6, 7.05), n=6, cols=[-8.8, -4.1, 0.6, 5.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=2.4, clr=5.0, lamps=0.0, inner=1, lanes=1, carriage=17.05),
    dict(name='S', ab='85008-2', chain='S', way=847002370, a0=10.4, skew=0.0, spans=(49, 46), wd=13.5, t=(-6.6, 6.9), n=5, cols=[-4.8, 0.2, 5.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=2.4, clr=5.0, lamps=0.0, bare=(-1,), inner=1, lanes=1, carriage=12.9),
    dict(name='SR', ab='85008-2', chain='SR', way=847002371, twin='S', skew=0.0, spans=(49, 46), wd=10.49, t=(-7.6, 2.89), n=4, cols=[-5.8, 1.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=2.4, clr=5.0, lamps=0.0, bare=(1,), inner=0, level_of='S', lanes=1, carriage=9.89),
    dict(name='NR', ab='85008-18', chain='NR', way=847002360, twin='N', skew=0.0, spans=(49, 46), wd=8.3, t=(-4.15, 4.15), n=3, cols=[-2.4, 2.4], cap_mid=True, r=0.5, gsw='RUST', dmax=2.4, clr=5.0, lamps=0.0, inner=0, level_of='N', lanes=1, carriage=7.7),
    dict(name='BR', ab='85007-8', chain='BR', way=116716944, a0=21.8, skew=-0.485, spans=(25.211,), wd=15.51, t=(-5.47, 10.04), t1=(-6.26, 9.21), n=6, cols=[], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, inner=0, lanes=1, carriage=14.91),
]  # fmt: skip
MARKS = {
    "N": dict(
        yellow=[5.4], dash=[1.8, -1.8], solid=[-5.4], strips=[(-10.2, -9.7, 0.85)]
    ),
    "S": dict(yellow=[5.4], dash=[1.8, -1.8], solid=[-5.4]),
    "SR": dict(solid=[-2.2, 2.2], strips=[(-7.4, -6.9, 0.85)]),
    "NR": dict(
        yellow=[2.4], solid=[-2.4], strips=[(-3.95, -3.5, 0.85), (3.5, 3.95, 0.85)]
    ),
    "BR": dict(yellow=[2.6], solid=[-2.6]),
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
