"""Z467 CN bridge in St. Albert: the CN Sangudo Subdivision over a ravine in St. Albert, drawn as a timber trestle like the one on the same line at Villeneuve (Z466)

Sourced (docs/edmonton-bridges/reference/Z467-cn-st-albert-path NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * satellite view: deck 30 m long and about 5 m wide with pale walks on both sides
Assumed (flagged): the structure type, bent count and spacing, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z467", "CN bridge in St. Albert"
DATUM = 663.00
F = "Z467-cn-st-albert-path"
LAT0, LON0 = 53.6128, -113.6422
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z467-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z467_cn_st_albert"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 100.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[37689095, 37689092, -37689093],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37689092, a0=-0.3, spans=(4.46, 4.46, 4.46, 4.46, 4.46, 4.46, 4.46,), t=(-2.3, 2.3), wd=4.6, level=(8.75, 8.85), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, draw=timber_deck, timber=dict(refuge=False), over=[(15.3, 4.0)]),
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
