"""W379 184 Street footbridge over Whitemud Drive (1974): two arched concrete girder spans with hoop screens.

Sourced (docs/edmonton-bridges/reference/W379-whitemud-184-street-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 0.3 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (82157-1): spans, type, width.
Assumed (flagged): its form (no photo; the same type and size as W387), pier, girder depth.
"""

import sys

import footbridge
from bridgelib import *

CODE, TITLE = "W379", "Whitemud / 184 Street footbridge"
DATUM = 679.00
F = "W379-whitemud-184-street-footbridge"
LAT0, LON0 = 53.5122, -113.6392
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w379-samples.json"
MODEL = "br_w379_whitemud_184_street_footbridge"

WAY = 37551945
T0 = -0.3
WD = 2.0
ENDS = (3.2, 59.0)
PIERS = [31.1]
KIND = 'girder'
TOP = 2.4
DEPTH = 1.1
RAMPS = [(0, 37551786, 12), (1, 37551944, 12)]


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
