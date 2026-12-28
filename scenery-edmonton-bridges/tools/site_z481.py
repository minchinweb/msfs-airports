"""Z481 CN bridge near Bruderheim, east: the CN Vegreville Subdivision over a ditch beside Highway 15, a short timber trestle

Sourced (docs/edmonton-bridges/reference/Z481-cn-bruderheim-east NOTES.md, geometry.json):
  * plan: OSM, moved 1.2 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, May 2026: black timber stringers on pile bents, four short spans, the bents set at an angle to the track
Assumed (flagged): bents square to the track, bent spacing, five posts a bent, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z481", "CN bridge near Bruderheim, east"
DATUM = 645.00
F = "Z481-cn-bruderheim-east"
LAT0, LON0 = 53.7683, -112.814
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z481-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z481_cn_bruderheim_east"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 70.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[1309105180], far=5.4, rail=(0.0,), off=1.2, app=(60.0, 60.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1309105180, a0=387.2, spans=(*[3.8000] * 4,), t=(-2.4, 2.4), wd=4.8, level=(3.8, 3.8), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(394.8, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
