"""Z459 Highway 770 over CN, Carvel: a two-lane highway over the two CN Edson Subdivision tracks (Alberta 76913-1, 1973)

Sourced (docs/edmonton-bridges/reference/Z459-highway-770-carvel NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 2018 LiDAR
  * Alberta Structure-Export.csv: 15.24 + 20.11 + 16.76 m, 25 degrees of skew, 10.1 m clear roadway, concrete caps on steel piles
  * Google Street View, June 2025: two lanes, W-beam guardrail on the approaches, low concrete curb with a metal railing
Assumed (flagged): span order, girder count and depth, pile count.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z459", "Highway 770 over CN, Carvel"
DATUM = 747.00
F = "Z459-highway-770-carvel"
LAT0, LON0 = 53.5298, -114.2193
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z459-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z459_highway_770_carvel"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 180.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[1375696662, 678924263, 678924264], far=11.5, app=(120.0, 120.0)),
}
YH = {"under": []}
RAIL = [97067413, 97071345]
DECKS = [
    dict(name='R', ab='76913-1', chain='R', way=678924263, a0=4.6, skew="road", spans=(15.24, 20.11, 16.76), t=(-5.9, 5.8), wd=11.7, n=8, cols=[-4.6, -2.8, -0.9, 0.9, 2.8, 4.6], r=0.2, gsw='CONC', dmax=0.9, clr=6.0, lamps=0.0, level=(10.8, 10.65, 10.35), lanes=2, carriage=10.1, inner=0),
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
