"""Z367 CN over Victoria Trail: the CN railway over Victoria Trail, a single track on four spans

Sourced (docs/edmonton-bridges/reference/Z367-victoria-trail-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79232-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, nothing on the deck but the track.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z367", "CN over Victoria Trail"
DATUM = 643.00
F = "Z367-victoria-trail-cn"
LAT0, LON0 = 53.576, -113.3829
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z367-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z367_victoria_trail_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[23426590, 23426586, 23426585, -37835722],
        far=7.4,
        rail=(0.0,),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [61241723, 61241724, 928742016]}
RAIL = []
DECKS = [
    dict(name='R', ab='79232-1', chain='R', way=23426586, a0=9.2, skew=-0.14, spans=(12.5, 18, 18, 12.5), wd=6.3, t=(-3.2, 3.1), n=3, cols=[-1.4, 1.3], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, rail=(0.0,), lanes=1),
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
