"""W382 163 Street footbridge over Whitemud Drive (1978): two arched concrete girder spans with hoop screens.

Sourced (docs/edmonton-bridges/reference/W382-whitemud-163-street-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 1.0 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (82144-1): spans, type, width.
Assumed (flagged): girder depth and pier size, read by eye from a street photo.
"""

import sys

from bridgelib import *
import footbridge

CODE, TITLE = "W382", "Whitemud / 163 Street footbridge"
DATUM = 668.00
F = "W382-whitemud-163-street-footbridge"
LAT0, LON0 = 53.512, -113.6036
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w382-samples.json"
MODEL = "br_w382_whitemud_163_street_footbridge"

WAY = 25748766
T0 = 1.0
WD = 2.4
ENDS = (0.0, 62.0)
PIERS = [31.1]
KIND = 'girder'
TOP = 2.4
DEPTH = 1.1
FIT = (2, 59)
RAMPS = [(0, 25748816, 18), (1, 25748804, 25)]


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
