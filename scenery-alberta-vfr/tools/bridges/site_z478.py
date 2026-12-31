"""Z478 CN over the Redwater River, south: the CN Coronado Subdivision along and over the Redwater River, a low timber trestle

Sourced (docs/edmonton-bridges/reference/Z478-cn-redwater-river-south NOTES.md, geometry.json):
  * plan: OSM, moved 0.4 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: low ballasted deck with pale edges, timber beside the bents
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z478", "CN over the Redwater River, south"
DATUM = 601.00
F = "Z478-cn-redwater-river-south"
LAT0, LON0 = 53.9775, -113.1223
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z478-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z478_cn_redwater_river_south"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 159.4512
SIM_LOW = (
    2.0,
    0,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[97794371, 97795208, 97791881],
        far=5.4,
        rail=(0.0,),
        off=0.4,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97795208, a0=20.2, spans=(*[4.4292] * 24,), t=(-2.4, 2.4), wd=4.8, level=(6.4, 6.63, 6.88), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(73.4, 4.0)], draw=timber_deck, timber=dict()),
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
