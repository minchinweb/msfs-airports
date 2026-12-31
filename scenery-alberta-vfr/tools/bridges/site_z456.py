"""Z456 CN over 127 Street: the CN yard over 127 Street (Alberta 75375-1, 1961)

Sourced (docs/edmonton-bridges/reference/Z456-cn-127-street NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Alberta Structure-Export.csv: four concrete spans of 8.8 m, concrete piers
  * Google Street View, May 2025: thin pale concrete deck on three wall piers along the street, railing with timber boards
Assumed (flagged): deck depth, pier thickness, four parallel tracks (switches join them on the bridge).
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z456", "CN over 127 Street"
DATUM = 666.00
F = "Z456-cn-127-street"
LAT0, LON0 = 53.5836, -113.5412
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z456-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z456_cn_127_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 130.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-37812035, 37809287, 37809281],
        far=24.0,
        rail=(9.2, 4.9, 0.1, -4.7),
        off=-9.2,
        app=(20.0, 20.0),
    ),
}
YH = {"under": [475081857, 1586158163]}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37809287, a0=3.6, spans=(8.8, 8.8, 8.8, 8.8), t=(-12.3, 12.3), wd=24.6, level=(8.8, 8.85), rail=(9.2, 4.9, 0.1, -4.7), lamps=0.0, lanes=1, ab='75375-1', skew=0.0, n=12, cols=[], gsw='CONC', dmax=0.7, clr=4.5, wall=(0.4, 0.4, 0.5)),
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
