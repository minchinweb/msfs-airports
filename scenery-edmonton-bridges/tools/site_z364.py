"""Z364 Berrymore footbridge over the Sturgeon River, St. Albert (1982): three concrete girder spans of 22, 20 and 22 m.

Sourced (docs/edmonton-bridges/reference/Z364-berrymore-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 0.5 m onto the deck in the LiDAR; levels: 2018 LiDAR;
  * Alberta Structure-Export.csv (85292-1): spans, type, width.
Assumed (flagged): railing height (1.25 m), girder depth, pier size: no photo was found.
"""

import sys

import footbridge
from bridgelib import *

CODE, TITLE = "Z364", "Berrymore footbridge"
DATUM = 651.00
F = "Z364-berrymore-footbridge"
LAT0, LON0 = 53.6416, -113.6199
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z364-samples.json"
MODEL = "br_z364_berrymore_footbridge"

WAY = 161602423
T0 = -0.5
WD = 2.8
ENDS = (2.7, 67.2)
PIERS = [24.9, 45.0]
KIND = "girder"
TOP = 1.25
DEPTH = 0.9
FIT = (2, 62)
HOOPS = None
RAMPS = []


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
