"""Z502 CN bridge east of Entwistle: the CN Edson Subdivision over a creek east of Entwistle, steel girders on four steel towers

Sourced (docs/edmonton-bridges/reference/Z502-cn-east-of-entwistle NOTES.md, geometry.json):
  * plan: OSM, moved 3.9 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: the shadow shows a deck on lattice towers; the feet of the two towers beside the creek give their stations; pale walks and railings on both sides
Assumed (flagged): the two outer towers, girder depth and colour, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z502", "CN bridge east of Entwistle"
DATUM = 761.00
F = "Z502-cn-east-of-entwistle"
LAT0, LON0 = 53.5996, -114.9561
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z502-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z502_cn_east_of_entwistle"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 190.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[370659484, 407473805, 407473804],
        far=5.4,
        rail=(0.0,),
        off=-3.9,
        app=(100.0, 100.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=407473805, a0=-1.0, spans=(19.00, 15.00, 21.00, 15.00, 21.00, 15.00, 21.00, 15.00, 18.00,), t=(-2.1, 2.1), wd=4.2, level=(19.95, 20.25, 20.45), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(79.5, 10.0)], kinds='gwgwgwgwg', steel=dict(depth=1.9), draw=mixed, timber=dict()),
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
