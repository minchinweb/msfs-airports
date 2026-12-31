"""Z465 Highway 759 over CN, Seba Beach: a two-lane highway over the two CN Edson Subdivision tracks (Alberta 76128-1, 1968)

Sourced (docs/edmonton-bridges/reference/Z465-highway-759-seba-beach NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 2018 LiDAR
  * Alberta Structure-Export.csv: 13.7 + 15.2 + 13.7 m, 8 degrees of skew, 11.0 m clear roadway, concrete caps on steel piles
  * Google Street View, May 2026: two lanes with shoulders, metal railing
Assumed (flagged): span order, girder count and depth, pile count.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z465", "Highway 759 over CN, Seba Beach"
DATUM = 750.00
F = "Z465-highway-759-seba-beach"
LAT0, LON0 = 53.5777, -114.7386
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z465-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z465_highway_759_seba_beach"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 180.0
SIM_LOW = (
    3.6,
    3.8,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[877550967, 297818404, 297818405], far=11.5, app=(120.0, 120.0)),
}
YH = {"under": []}
RAIL = [407479639, 1309007392]
DECKS = [
    dict(name='R', ab='76128-1', chain='R', way=297818404, a0=0.7, skew="road", spans=(13.7, 15.2, 13.7), t=(-6.0, 6.5), wd=12.5, n=8, cols=[-4.6, -2.8, -0.9, 0.9, 2.8, 4.6], r=0.2, gsw='CONC', dmax=0.9, clr=6.0, lamps=0.0, level=(10.8, 10.9, 10.75), lanes=2, carriage=11.0, inner=0),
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
