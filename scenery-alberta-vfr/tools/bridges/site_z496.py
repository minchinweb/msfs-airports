"""Z496 Rochfort Bridge: the CN Sangudo Subdivision over the Paddle River valley and Highway 43 at Rochfort Bridge: a timber trestle 798 m long with steel girder spans over the highway and the river (Alberta 74270-1, 1954)

Sourced (docs/edmonton-bridges/reference/Z496-cn-rochfort-bridge NOTES.md, geometry.json):
  * plan: OSM, moved 0.85 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Alberta Structure-Export.csv: girder and trestle spans, 849.2 m, one span of 22.6 m, treated timber bents
  * Google Street View, June 2025: dark timber trestle with storeys of girts and braces, three rust-brown girder spans on concrete piers over the two carriageways of Highway 43
  * satellite view: the timber bents stop at the Paddle River for about 40 m; refuge platforms
Assumed (flagged): stations of the highway piers good to about 2 m, the two river spans and their piers, girder depth, bent spacing, five posts a bent, every member size. The length is the one OSM and the LiDAR show, 50 m less than the Alberta record.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z496", "Rochfort Bridge"
DATUM = 663.00
F = "Z496-cn-rochfort-bridge"
LAT0, LON0 = 53.9039, -115.0205
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z496-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z496_cn_rochfort_bridge"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-262282537, 256797738, 262316056],
        far=5.4,
        rail=(0.0,),
        off=-0.85,
        app=(100.0, 100.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=256797738, a0=0.2, spans=(*[4.4714] * 7, 22.80, 14.10, 22.60, *[4.4107] * 56, 13.00, 26.00, *[4.4316] * 95,), t=(-2.15, 2.15), wd=4.3, level=(28.95, 30.65, 33.05), rail=(0.0,), lamps=0.0, lanes=1, ab='74270-1', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(42.1, 6.0), (82.4, 6.0), (357.0, 5.0)], kinds='t' * 7 + 'ggg' + 't' * 56 + 'gg' + 't' * 95, steel=dict(sw=RUST, depth=2.0), draw=mixed, timber=dict(refuge=True, storey=5.0)),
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
