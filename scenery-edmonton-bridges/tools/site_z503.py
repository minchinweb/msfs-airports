"""Z503 CN over the Pembina River, Entwistle: the CN Edson Subdivision over the Pembina River gorge at Entwistle: black steel deck trusses on steel towers, 64 m above the river (Alberta 02031-1, 1910)

Sourced (docs/edmonton-bridges/reference/Z503-cn-pembina-river-entwistle NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 1 m LiDAR
  * Alberta Structure-Export.csv: deck truss, about 300 m
  * Google Street View, August 2026, from the Highway 16 bridge beside it: black deck trusses about 8 m deep, the middle one over the river, on lattice towers about 13.5 m long; the tower stations are bearings from this view
Assumed (flagged): the end spans as plate girders (trees hide them), panel count, tower bracing, every member size.
"""

import sys

from bridgelib import *
import interchange
from railspan import mixed

CODE, TITLE = "Z503", "CN over the Pembina River, Entwistle"
DATUM = 713.00
F = "Z503-cn-pembina-river-entwistle"
LAT0, LON0 = 53.5929, -115.0022
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z503-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z503_cn_pembina_river_entwistle"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 310.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[407473804, 221154788, 221154787],
        far=5.4,
        rail=(0.0,),
        off=-4.3,  # onto the track in the sim's photo (2026-12-29)
        app=(80.0, 80.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=221154788, a0=1.2, spans=(33.30, 13.50, 49.00, 13.60, 52.50, 13.70, 49.30, 13.50, 41.00,), t=(-2.55, 2.55), wd=5.1, level=(67.95, 68.23, 67.95), rail=(0.0,), lamps=0.0, lanes=1, ab='02031-1', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(137.0, 20.0)], kinds='gwxwxwxwg', steel=dict(depth=2.4, truss=8.0), draw=mixed, timber=dict()),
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
