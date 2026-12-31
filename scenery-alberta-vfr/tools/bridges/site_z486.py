"""Z486 CN over the Sturgeon River, Gunn: the CN Sangudo Subdivision over the Sturgeon River beside Highway 43, steel beams on braced steel pile bents

Sourced (docs/edmonton-bridges/reference/Z486-cn-sturgeon-river-gunn NOTES.md, geometry.json):
  * plan: OSM, moved 2.2 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, May 2026: brown steel beams, concrete caps on dark steel pile bents, pairs of bents braced as towers, one refuge cage; bent spacing of the east half from this view
Assumed (flagged): the west half (outside the view) spaced like the east half, pile count, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z486", "CN over the Sturgeon River, Gunn"
DATUM = 715.00
F = "Z486-cn-sturgeon-river-gunn"
LAT0, LON0 = 53.7171, -114.2834
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z486-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z486_cn_sturgeon_river_gunn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 90.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[97069109, 97067048, 97071244],
        far=5.4,
        rail=(0.0,),
        off=2.2,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97067048, a0=-11.7, spans=(5.60, 5.80, 5.80, 5.60, 5.60, 5.30, 6.60, 4.20, 5.70,), t=(-2.2, 2.2), wd=4.4, level=(9.05, 9.07), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(13.4, 4.0)], draw=timber_deck, timber=dict(refuge=False, open=True, beam=RUST, post=BLACKST, cap=CONC)),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
