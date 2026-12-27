"""W341 Whitemud / 66 Street, with the Valley Line bridge (T128): 66 Street over Whitemud Drive, with the Valley Line LRT bridge (T128) beside it

Sourced (docs/edmonton-bridges/reference/W341-whitemud-66-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82069-1, T128): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, the LRT bridge (built after the LiDAR) at the level of the northbound road, with the road bridge's spans.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W341", "Whitemud / 66 Street, with the Valley Line bridge (T128)"
DATUM = 686.00
F = "W341-whitemud-66-street"
LAT0, LON0 = 53.4852, -113.4426
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w341-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w341_whitemud_66_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 19.2
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[
            1291073863,
            1291073864,
            471492869,
            471492868,
            136433690,
            55275121,
            471492873,
            136339031,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            1291095522,
            471492881,
            136339062,
            55275124,
            471492871,
            471492870,
            55275123,
        ],
        far=19.2,
        app=(90.0, 90.0),
    ),
    "LRT": dict(
        ways=[1223971662, 362811430, 362811431],
        far=11.4,
        rail=(0.0, 4.5),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [62051135, 1112423219]}
RAIL = []
DECKS = [
    dict(name='S', ab='82069-1', chain='S', way=136433690, a0=1.8, skew=0.0, spans=(33.4, 32.2), wd=17.51, t=(-6.4, 11.11), n=6, cols=[-4.6, 0.0, 4.7, 9.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='N', ab='82069-1', chain='N', way=55275124, twin='S', skew=0.0, spans=(33.4, 32.2), wd=20.69, t=(-9.57, 11.12), n=7, cols=[-7.8, -2.1, 3.6, 9.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=5, carriage=18.0, t_c=0.0),
    dict(name='LRT', ab='T128', chain='LRT', way=362811430, a0=0.8, skew=0.0, spans=(33.4, 32.2), wd=11.0, t=(-2.9, 8.1), n=4, cols=[-1.1, 6.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, level_of='N', rail=(0.0, 4.5), lanes=1),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(7.55, 11.11, 0.16)]),
    "N": dict(strips=[(9.35, 11.12, 0.16)]),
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
