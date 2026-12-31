"""Z365 Braeside Ravine footbridge, St. Albert (1974): a low concrete footbridge of four short spans under trees.

Sourced (docs/edmonton-bridges/reference/Z365-braeside-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; spans: Alberta; width: OSM;
  * Alberta Structure-Export.csv (85293-1): spans, type, width.
Assumed (flagged): deck level (trees hide the deck in the LiDAR, so it runs straight between the banks), span order, railings: no photo was found.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "Z365", "Braeside Ravine footbridge"
DATUM = 665.00
F = "Z365-braeside-footbridge"
LAT0, LON0 = 53.642, -113.6092
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z365-samples.json"
MODEL = "br_z365_braeside_footbridge"

WAY = 1255178994
T0 = 0.0
WD = 1.8
ENDS = (0.0, 36.0)
PIERS = [10.3, 20.6, 30.9]
KIND = "girder"
TOP = 1.25
DEPTH = 0.5
LEVELS = [(0, 669.25), (36, 669.4)]
HOOPS = None
RAMPS = []


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
