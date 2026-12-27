"""W380 Arrowhead footbridge over Whitemud Drive (1986): two box-truss spans of 53 m.

Sourced (docs/edmonton-bridges/reference/W380-whitemud-arrowhead-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 1.1 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (82158-1): spans, type, width.
Assumed (flagged): truss depth, panels and colour (no photo; Alberta says through truss), the pier bent.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "W380", "Whitemud / Arrowhead footbridge"
DATUM = 671.00
F = "W380-whitemud-arrowhead-footbridge"
LAT0, LON0 = 53.5121, -113.621
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w380-samples.json"
MODEL = "br_w380_whitemud_arrowhead_footbridge"

WAY = 50855233
T0 = 1.1
WD = 2.4
ENDS = (0.0, 106.1)
PIERS = [53.1]
KIND = 'through'
TOP = 3.1
DEPTH = 3.4
BELOW = 0.4
PANEL = 3.3
RAMPS = [(0, 50855141, 25), (1, 50855234, 25)]
STEEL = RUST


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
