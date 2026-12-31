"""Q360 Footbridge over St. Albert Trail (1971): a 38.8 m concrete girder span with hoop screens, and long ramps that turn back on themselves.

Sourced (docs/edmonton-bridges/reference/Q360-st-albert-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 1.6 m onto the deck in the LiDAR; levels: 2018 LiDAR, less the railings and hoops;
  * Alberta Structure-Export.csv (85296-1): spans, type, width.
Assumed (flagged): pier stations on the ramps (the record gives 12 spans, most of 11 m), girder depths, deck height below the LiDAR tops.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "Q360", "Footbridge over St. Albert Trail"
DATUM = 656.00
F = "Q360-st-albert-footbridge"
LAT0, LON0 = 53.6425, -113.6256
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q360-samples.json"
MODEL = "br_q360_st_albert_footbridge"

WAY = 236855764
T0 = 0.0
SHIFT = (1.3, -1.0)
WD = 2.2
ENDS = (2.0, 165.0)
PIERS = [10.0, 21.0, 32.0, 45.0, 58.3, 97.1, 108.0, 119.0, 130.0, 141.0, 152.0]
KIND = "girder"
TOP = 2.4
LEVELS = [
    (2, 659.0),
    (12, 660.4),
    (24, 661.6),
    (36, 663.1),
    (57, 665.4),
    (99, 665.4),
    (112, 664.4),
    (120, 663.1),
    (132, 661.9),
    (144, 661.1),
    (156, 659.9),
    (165, 659.1),
]
HOOPS = (57.5, 98.0)
RAMPS = []


def DEPTH(s):
    return 1.2 if 54 < s + ENDS[0] < 101 else 0.55


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
