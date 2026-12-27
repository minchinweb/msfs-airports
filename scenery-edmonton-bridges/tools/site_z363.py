"""Z363 Children's Bridge over the Sturgeon River, St. Albert (1980): a cable-stayed steel footbridge of 13.3 and 40.3 m with one mast.

Sourced (docs/edmonton-bridges/reference/Z363-childrens-bridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck level, mast height and stay slope: 2018 LiDAR;
  * Alberta Structure-Export.csv (78065-1): spans, type, width.
Assumed (flagged): mast shape (two legs with a crossbeam), one stay each way on each side, white steel, deck depth: no photo was found.
"""

import sys

import footbridge
from bridgelib import *

CODE, TITLE = "Z363", "Children's Bridge"
DATUM = 651.00
F = "Z363-childrens-bridge"
LAT0, LON0 = 53.6322, -113.6317
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z363-samples.json"
MODEL = "br_z363_childrens_bridge"

WAY = 168103478
T0 = -0.3
WD = 3.0
ENDS = (3.5, 57.1)
PIERS = [43.8]
KIND = "girder"
TOP = 1.25
DEPTH = 0.7
LEVELS = [(3.5, 654.1), (16, 654.6), (30, 654.7), (57.1, 654.6)]
HOOPS = None
MAST = (43.8, 665.7, 19.0, 55.5)
STEEL = WHITE
RAMPS = []


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
