"""Z479 CN over the Redwater River, north: the CN Coronado Subdivision over an arm of the Redwater River, a low open-deck timber trestle

Sourced (docs/edmonton-bridges/reference/Z479-cn-redwater-river-north NOTES.md, geometry.json):
  * plan: OSM, moved 0.45 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: dark deck of open ties about 33 m long over the water
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z479", "CN over the Redwater River, north"
DATUM = 601.00
F = "Z479-cn-redwater-river-north"
LAT0, LON0 = 53.9802, -113.1229
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z479-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z479_cn_redwater_river_north"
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
        ways=[-97642620, 97792777, 97794371],
        far=5.4,
        rail=(0.0,),
        off=0.45,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97792777, a0=0.8, spans=(*[4.1875] * 8,), t=(-2.15, 2.15), wd=4.3, level=(6.55, 6.37), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(17.6, 4.0)], draw=timber_deck, timber=dict(refuge=False, open=True)),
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
