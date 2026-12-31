"""W394 Whitemud / 34 Street: 34 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W394-whitemud-34-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85137-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W394", "Whitemud / 34 Street"
DATUM = 689.00
F = "W394-whitemud-34-street"
LAT0, LON0 = 53.4872, -113.3938
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w394-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w394_whitemud_34_street"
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
    "S": dict(
        ways=[
            1248735306,
            79454515,
            457922105,
            39368500,
            471723302,
            186036023,
            1152801546,
        ],
        far=8.4,
        app=(27.0, 90.0),
    ),
    "N": dict(
        ways=[
            1277758804,
            1277758805,
            1267648033,
            471723307,
            22916394,
            31849204,
            457922103,
            707120566,
            589077206,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [521144222, 521144225]}
RAIL = []
DECKS = [
    dict(name='S', ab='85137-1', chain='S', way=39368500, a0=5.2, skew=0.215, spans=(33.5, 31.5), wd=20.35, t=(-9.98, 10.37), n=7, cols=[-8.2, -2.6, 3.0, 8.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='85137-1', chain='N', way=22916394, twin='S', skew=0.215, spans=(33.5, 31.5), wd=17.12, t=(-6.76, 10.36), n=6, cols=[-5.0, -0.5, 4.1, 8.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 10.37, 0.16), (-9.48, -7.42, 0.18)]),
    "N": dict(strips=[(3.95, 10.36, 0.16)]),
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
