"""Z457 CN over St. Albert Trail: the CN main line and yard over St. Albert Trail (Alberta 76225-1, 1965)

Sourced (docs/edmonton-bridges/reference/Z457-cn-st-albert-trail NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Alberta Structure-Export.csv: 10.6 + 17.7 + 17.7 + 10.6 m, concrete piers
  * Google Street View, viewed 2026-12-27: red-brown steel girders under a pale concrete edge, rows of square columns under a beam, steel railing; the pier stations agree with the published spans
Assumed (flagged): girder count and depth, column spacing.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z457", "CN over St. Albert Trail"
DATUM = 668.00
F = "Z457-cn-st-albert-trail"
LAT0, LON0 = 53.5836, -113.5589
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z457-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z457_cn_st_albert_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 160.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[148377855, 37805638, 37805639],
        far=19.6,
        rail=(6.75, 1.45, -2.75, -6.95),
        off=-6.75,
        app=(25.0, 25.0),
    ),
}
YH = {"under": [1457623551, 1457623552]}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37805638, a0=9.8, spans=(10.6, 17.7, 17.7, 10.6), t=(-10.05, 10.05), wd=20.1, level=(9.7, 9.85), rail=(6.75, 1.45, -2.75, -6.95), lamps=0.0, lanes=1, ab='76225-1', skew="road", n=10, cols=[-8.4, -4.2, 0.0, 4.2, 8.4], gsw='RUST', dmax=1.0, clr=4.5, r=0.5),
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
