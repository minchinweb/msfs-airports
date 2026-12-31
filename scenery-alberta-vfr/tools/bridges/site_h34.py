"""H34 Henday / Lessard Road: Lessard Road over Henday Drive, one structure for both directions

Sourced (docs/edmonton-bridges/reference/H34-henday-lessard-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85011-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H34", "Henday / Lessard Road"
DATUM = 689.00
F = "H34-henday-lessard-road"
LAT0, LON0 = 53.48, -113.6584
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h34-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h34_henday_lessard_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = 0.3  # a patch of ground showed (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "E": dict(
        ways=[1278417098, 1293344248, 1278417095, 116716957, 471785891],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[1293344247, 116716942, 471785887, 1363968840, 471785886],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22903833, 51043411, 51043465, 966256777]}
RAIL = []
DECKS = [
    dict(name='E', ab='85011-1', chain='E', way=116716957, a0=11.2, skew=0.0, spans=(50, 50), wd=16.71, t=(-10.05, 6.66), n=6, cols=[-8.2, -1.7, 4.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-1.8),
    dict(name='W', ab='85011-1', chain='W', way=116716942, twin='E', skew=0.0, spans=(50, 50), wd=21.18, t=(-14.52, 6.66), n=8, cols=[-12.7, -6.9, -1.0, 4.9], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-1.8),
]  # fmt: skip
MARKS = {
    "E": dict(strips=[(5.75, 6.66, 0.16)], lamps=[(50.0, -1)]),
    "W": dict(strips=[(5.75, 6.66, 0.16), (-14.02, -9.14, 0.18)], lamps=[(50.0, -1)]),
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
