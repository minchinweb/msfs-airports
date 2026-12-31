"""Z366 Otter Crescent footbridge over the Sturgeon River, St. Albert (1998): one 39.7 m concrete girder span.

Sourced (docs/edmonton-bridges/reference/Z366-otter-crescent-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 0.6 m onto the deck in the LiDAR; levels: 2018 LiDAR;
  * Alberta Structure-Export.csv (85295-1): spans, type, width.
Assumed (flagged): railing height (1.25 m) and girder depth: no photo was found.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "Z366", "Otter Crescent footbridge"
DATUM = 651.00
F = "Z366-otter-crescent-footbridge"
LAT0, LON0 = 53.6518, -113.6043
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z366-samples.json"
MODEL = "br_z366_otter_crescent_footbridge"

WAY = 162157888
T0 = 0.6
WD = 2.55
ENDS = (2.2, 41.9)
PIERS = []
KIND = "girder"
TOP = 1.25
DEPTH = 1.2
FIT = (2, 38)
HOOPS = None
RAMPS = []


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
