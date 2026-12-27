"""W387 45 Avenue footbridge over Whitemud Drive (1974): two arched concrete girder spans of 28 m with hoop screens, and a short span at each end.

Sourced (docs/edmonton-bridges/reference/W387-whitemud-45-avenue-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 0.5 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (77977-1): spans, type, width.
Assumed (flagged): girder depth, pier size and the two short end spans, read by eye from street photos.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "W387", "Whitemud / 45 Avenue footbridge"
DATUM = 667.00
F = "W387-whitemud-45-avenue-footbridge"
LAT0, LON0 = 53.4831, -113.5239
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w387-samples.json"
MODEL = "br_w387_whitemud_45_avenue_footbridge"

WAY = 23236692
T0 = -0.5
WD = 2.4
ENDS = (0.0, 74.0)
PIERS = [7.8, 35.8, 63.8]
KIND = 'girder'
TOP = 2.4
DEPTH = 1.1
FIT = (3, 71)
RAMPS = [(0, 23250733, 20), (1, 23250734, 25)]


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
