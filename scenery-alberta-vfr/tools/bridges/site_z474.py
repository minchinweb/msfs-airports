"""Z474 CPKC over Ross Creek: the CPKC Scotford Subdivision over Ross Creek, a ballasted deck

Sourced (docs/edmonton-bridges/reference/Z474-cpkc-ross-creek NOTES.md, geometry.json):
  * plan: OSM, moved 0.2 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * satellite view: ballasted deck about 7 m wide; pier caps about 18 and 22 m from the west end
Assumed (flagged): concrete girders on two concrete piers, girder count and depth, pier columns. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z474", "CPKC over Ross Creek"
DATUM = 634.00
F = "Z474-cpkc-ross-creek"
LAT0, LON0 = 53.6768, -113.1313
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z474-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z474_cpkc_ross_creek"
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
        ways=[1346148418, 23427012, 42627155],
        far=5.4,
        rail=(0.0,),
        off=-0.2,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=23427012, a0=5.8, spans=(12.50, 4.00, 14.70,), t=(-3.4, 3.4), wd=6.8, level=(8.87, 8.9), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=4, cols=[-2.4, 0.0, 2.4], gsw='CONC', dmax=1.3, clr=0.5, over=[(21.4, 4.0)], r=0.45),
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
