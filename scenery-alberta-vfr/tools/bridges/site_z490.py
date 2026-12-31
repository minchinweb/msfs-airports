"""Z490 CN over the Pembina River, Sangudo: the CN Sangudo Subdivision over the Pembina River at Sangudo: three steel deck trusses between timber trestles

Sourced (docs/edmonton-bridges/reference/Z490-cn-pembina-river-sangudo NOTES.md, geometry.json):
  * plan: OSM, moved 4 to 6 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: timber bents about 4.6 m apart on both banks, a wider bay over the road on the west bank, shadows of deck trusses between piers beside the river
Assumed (flagged): truss depth 5.5 m and panels, pier shape, stations of the four river piers good to about 3 m, bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z490", "CN over the Pembina River, Sangudo"
DATUM = 656.00
F = "Z490-cn-pembina-river-sangudo"
LAT0, LON0 = 53.8882, -114.9159
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z490-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z490_cn_pembina_river_sangudo"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 445.5018
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[262316062, 262316063, 262316064],
        far=5.4,
        rail=(0.0,),
        # the LiDAR's line, and 2 m (west) to 6 m (east) further north, onto the track in the sim's photo (2026-12-29)
        off=(
            (-100, 0.5),
            (0, -1.9),
            (100, -1.6),
            (215, -1.6),
            (300, -1.0),
            (340, 3.5),
            (385, 9.5),
        ),
        off_way=262316063,
        app=(100.0, 100.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=262316063, a0=2.0, spans=(*[4.6429] * 14, 9.00, *[4.2000] * 5, 40.00, 37.00, 41.00, *[4.6667] * 18,), t=(-2.35, 2.35), wd=4.7, level=(22.6, 22.85, 22.65), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(152.0, 40.0)], kinds='t' * 20 + 'xxx' + 't' * 18, steel=dict(truss=5.5), draw=mixed, timber=dict(refuge=True, deep=[(65.0, 74.0, 0.8)])),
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
