"""W381 167 Street footbridge over Whitemud Drive (1985): two half-through steel truss spans with hoop screens.

Sourced (docs/edmonton-bridges/reference/W381-whitemud-167-street-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 1.0 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (77796-1): spans, type, width.
Assumed (flagged): how far the deck lies below the top chord, the ramps (from OSM and the bare earth).
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "W381", "Whitemud / 167 Street footbridge"
DATUM = 670.00
F = "W381-whitemud-167-street-footbridge"
LAT0, LON0 = 53.5121, -113.6104
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w381-samples.json"
MODEL = "br_w381_whitemud_167_street_footbridge"

WAY = 134926894
T0 = 1.0
WD = 2.4
ENDS = (0.0, 89.5)
PIERS = [48.2]
KIND = 'half'
TOP = 2.3
DEPTH = 3.1
BELOW = 1.9
PANEL = 3.0
RAMPS = [(0, 134926899, 50), (1, 134926895, 80)]
STEEL = RUST


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
