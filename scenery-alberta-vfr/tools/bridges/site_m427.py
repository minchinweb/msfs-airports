"""M427 Highway 15 and CN over Beaverhill Creek: the CN Vegreville Subdivision timber trestle and the Highway 15 bridge beside it (Alberta 73772-1, 1998)

Sourced (docs/edmonton-bridges/reference/M427-beaverhill-creek NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 2018 LiDAR
  * Alberta Structure-Export.csv: one 14.0 m precast concrete span, 10 m clear roadway
  * Google Street View, June 2025: stations of the seven timber bents and both deck ends; brown posts and braces, black stringers, no handrail, two platforms beside the track; two-rail concrete railing on the highway bridge
Assumed (flagged): member sizes, highway girder depth and count, position of the 14 m span on the creek.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "M427", "Highway 15 and CN over Beaverhill Creek"
DATUM = 662.00
F = "M427-beaverhill-creek"
LAT0, LON0 = 53.6825, -112.585
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/m427-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_m427_beaverhill_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 150.0
APP_UNDER = 2.5  # the ends stood above the ground (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "T": dict(
        ways=[489006877, 305625243, 305625255],
        far=5.4,
        rail=(0.0,),
        off=0.2,
        app=(90.0, 90.0),
    ),
    "H": dict(ways=[424852753, 305625242, 305625240], far=12.0, app=(60.0, 60.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='T', ab='', chain='T', way=305625243, a0=-3.9, skew=0.0, spans=(5.0, 3.7, 3.4, 3.4, 3.4, 3.4, 3.4, 4.8), over=[(18.9, 3.0)], wd=4.9, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(6.25, 6.25), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict(post=RUST)),
    dict(name='H', ab='73772-1', chain='H', way=305625242, a0=20.0, skew=0.0, spans=(14.0,), over=[(27.4, 4.0)], wd=14.4, t=(-7.4, 7.0), n=8, cols=[], gsw='CONC', dmax=0.6, clr=1.0, lamps=0.0, level=(5.92, 5.92), lanes=2, carriage=11.6, inner=0, rail_sw=CONC),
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
