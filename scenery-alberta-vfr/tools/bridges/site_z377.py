"""Z377 CN over 137 Avenue: the CN railway over 137 Avenue, a single track on two spans

Sourced (docs/edmonton-bridges/reference/Z377-137-avenue-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85307-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, nothing on the deck but the track.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z377", "CN over 137 Avenue"
DATUM = 676.00
F = "Z377-137-avenue-cn"
LAT0, LON0 = 53.5994, -113.5654
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z377-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z377_137_avenue_cn"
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
        ways=[1337644640, 118508806, 118508782, -37806760],
        far=7.4,
        rail=(0.0,),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [118508797, 118508815]}
RAIL = []
DECKS = [
    dict(name='R', ab='85307-1', chain='R', way=118508806, a0=0.0, skew=0.0, spans=(24.8, 20.8), wd=14.6, t=(-5.85, 8.75), n=5, cols=[-4.0, 1.5, 7.0], cap_mid=True, r=0.5, gsw='RUST', dmax=2.0, clr=5.0, lamps=0.0, rail=(0.0,), lanes=1),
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
