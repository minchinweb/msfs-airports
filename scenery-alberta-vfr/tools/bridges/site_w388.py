"""W388 Whitemud / 111 Street, with the Capital Line bridge (T129): 111 Street over Whitemud Drive, with the Capital Line LRT bridge (T129) between the road bridges

Sourced (docs/edmonton-bridges/reference/W388-whitemud-111-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82065-2, 82065-1, 82065-3): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W388", "Whitemud / 111 Street, with the Capital Line bridge (T129)"
DATUM = 664.00
F = "W388-whitemud-111-street"
LAT0, LON0 = 53.4828, -113.5167
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w388-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w388_whitemud_111_street"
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
    "S": dict(
        ways=[
            303669798,
            303669797,
            459515365,
            22916348,
            459520163,
            459520162,
            1594557609,
            1594557610,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            438755091,
            1280801614,
            1280801613,
            459520169,
            459520168,
            22916350,
            22916349,
            537317023,
            1594552845,
        ],
        far=15.6,
        app=(90.0, 90.0),
    ),
    "LRT": dict(
        ways=[1096452661, 25500019, 25500021],
        far=11.4,
        rail=(0.0, 5.7),
        app=(18.0, 90.0),
    ),
}
YH = {"under": [576869318, 576869324, 576869329, 576869336, 576869338, 576869343]}
RAIL = []
DECKS = [
    dict(name='S', ab='82065-2', chain='S', way=22916348, a0=0.7, skew=0.235, spans=(33, 33), wd=21.37, t=(-12.47, 8.76), t1=(-13.05, 8.32), n=8, cols=[-10.7, -4.8, 1.1, 7.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='N', ab='82065-1', chain='N', way=22916350, a0=14.1, skew=0.29, spans=(33, 33), wd=21.45, t=(-12.93, 8.22), t1=(-12.57, 8.88), n=8, cols=[-11.3, -5.3, 0.6, 6.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=4, carriage=14.4, t_c=0.0),
    dict(name='LRT', ab='82065-3', chain='LRT', way=25500019, a0=6.9, skew=0.29, spans=(32.8, 32.8), wd=12.0, t=(-3.2, 8.8), n=4, cols=[-1.4, 2.8, 7.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, rail=(0.0, 5.7), lanes=1),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(-12.26, -9.18, 0.18)]),
    "N": dict(strips=[(-12.25, -7.99, 0.18)]),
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
