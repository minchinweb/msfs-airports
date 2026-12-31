"""Z480 CN Athabasca Spur bridge: the CN Athabasca Spur over a stream, a short ballasted timber trestle

Sourced (docs/edmonton-bridges/reference/Z480-cn-athabasca-spur NOTES.md, geometry.json):
  * plan: OSM, moved 0.75 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: ballasted deck with pale edges, a support near the middle
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z480", "CN Athabasca Spur bridge"
DATUM = 696.00
F = "Z480-cn-athabasca-spur"
LAT0, LON0 = 53.8739, -113.6384
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z480-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z480_cn_athabasca_spur"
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
        ways=[588119500, 374453111, 374453103],
        far=5.4,
        rail=(0.0,),
        off=-0.75,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=374453111, a0=-1.0, spans=(*[3.9000] * 5,), t=(-2.3, 2.3), wd=4.6, level=(5.53, 5.53), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(8.8, 4.0)], draw=timber_deck, timber=dict(refuge=False)),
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
