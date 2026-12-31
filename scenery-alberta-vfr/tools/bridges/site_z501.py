"""Z501 CN trestle over Highway 16, Magnolia: the CN Edson Subdivision over Highway 16, the Sturgeon River and Highway 757 near Magnolia, rust-brown steel girders on steel towers (Alberta 74420-1, 1961)

Sourced (docs/edmonton-bridges/reference/Z501-cn-magnolia NOTES.md, geometry.json):
  * plan: OSM, moved 0 to 1 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Alberta Structure-Export.csv: steel girders, concrete piers, 417.3 m, spans of 22.6 and 22.9 m over the highway
  * Google Street View, June and August 2026: rust-brown plate girders about 2.4 m deep, lattice steel towers with battered legs on concrete pedestals, three concrete piers beside Highway 16, dark open deck with pipe railings
Assumed (flagged): the number and spacing of the towers (read roughly off the photographs), girder depth, every member size. The skew of 13 degrees in the Alberta record is not drawn.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z501", "CN trestle over Highway 16, Magnolia"
DATUM = 731.00
F = "Z501-cn-magnolia"
LAT0, LON0 = 53.592, -114.8585
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z501-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z501_cn_magnolia"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 330.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-1309007392, 77857735, 370659484],
        far=5.4,
        rail=(0.0,),
        off=((0, 0.3), (200, 0.4), (300, 0.7), (400, 1.2)),
        off_way=77857735,
        app=(100.0, 100.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=77857735, a0=0.0, spans=(16.50, 22.90, 22.60, 14.70, 10.70, 14.70, 10.70, 14.70, 10.70, 14.70, 10.70, 14.70, 10.70, 14.70, 10.70, 14.70, 10.70, 22.20, 10.70, 11.70, 10.70, 20.50, 10.70, 14.50, 10.70, 14.50, 10.70, 14.50, 10.70, 14.10,), t=(-2.5, 2.5), wd=5.0, level=(23.55, 24.6, 25.5), rail=(0.0,), lamps=0.0, lanes=1, ab='74420-1', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(26.5, 6.0), (54.2, 6.0), (257.0, 4.0), (305.9, 5.0)], kinds='ggg' + 'gw' * 9 + 'gw' + 'gw' * 3 + 'g', steel=dict(sw=RUST, depth=2.3), draw=mixed, timber=dict()),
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
