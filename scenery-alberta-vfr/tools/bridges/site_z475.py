"""Z475 CN industrial spur bridge, Fort Saskatchewan: the CN Fort Saskatchewan Industrial Spur over a creek beside 99 Avenue, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z475-cn-fort-saskatchewan-spur NOTES.md, geometry.json):
  * plan: OSM, moved 0.1 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, June 2026: black timber trestle on pile bents, handrail on the south side
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z475", "CN industrial spur bridge, Fort Saskatchewan"
DATUM = 618.00
F = "Z475-cn-fort-saskatchewan-spur"
LAT0, LON0 = 53.7164, -113.1891
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z475-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z475_cn_fort_saskatchewan_spur"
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
        ways=[378258636, 709083013, 709083012],
        far=5.4,
        rail=(0.0,),
        off=-0.1,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=709083013, a0=1.4, spans=(*[4.0000] * 5,), t=(-3.1, 3.1), wd=6.2, level=(6.72, 6.8), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(11.4, 4.0)], draw=timber_deck, timber=dict(refuge=False, rail=(-1,))),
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
