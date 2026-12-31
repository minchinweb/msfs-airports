"""Z500 CN bridge northwest of Mayerthorpe: the CN Sangudo Subdivision over a creek north of Mayerthorpe, a timber trestle

Sourced (docs/edmonton-bridges/reference/Z500-cn-sangudo-subdivision-north NOTES.md, geometry.json):
  * plan: OSM, moved 2.3 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: pale ballasted deck about 78 m long over a winding creek
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z500", "CN bridge northwest of Mayerthorpe"
DATUM = 724.00
F = "Z500-cn-sangudo-subdivision-north"
LAT0, LON0 = 54.0213, -115.2477
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z500-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z500_cn_sangudo_subdivision_north"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 117.90090000000001
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1312110538, 1312110539, 262285214],
        far=5.4,
        rail=(0.0,),
        off=-2.3,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1312110539, a0=-0.6, spans=(*[4.3667] * 18,), t=(-2.1, 2.1), wd=4.2, level=(7.45, 7.35, 7.18), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(38.7, 4.0)], draw=timber_deck, timber=dict(refuge=True)),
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
