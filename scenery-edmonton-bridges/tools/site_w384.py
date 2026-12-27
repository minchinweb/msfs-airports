"""W384 Laurier footbridge over Whitemud Drive (1959): a three-span steel deck truss, deeper at the piers, painted pink, with hoop screens.

Sourced (docs/edmonton-bridges/reference/W384-whitemud-laurier-footbridge NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM, moved 0.3 m sideways onto the deck in the LiDAR; levels: 2018 LiDAR (footbridge.py);
  * Alberta Structure-Export.csv (81976-1): spans, type, width.
Assumed (flagged): truss depth and panels, read by eye from street photos, and the west end, which trees hide (the deck runs 8 m past the OSM line to the hillside, where the steps start).
"""

import sys

import footbridge
from bridgelib import *

CODE, TITLE = "W384", "Whitemud / Laurier footbridge"
DATUM = 646.00
F = "W384-whitemud-laurier-footbridge"
LAT0, LON0 = 53.5106, -113.5688
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w384-samples.json"
MODEL = "br_w384_whitemud_laurier_footbridge"

WAY = 25748696
T0 = 0.3
WD = 2.0
ENDS = (0.0, 103.0)
PIERS = [24.8, 65.0]
KIND = 'deck'
TOP = 2.4
DEPTH = 2.2
HAUNCH = 4.4
PANEL = 2.9
LEVELS = [(0.0, 661.3), (12.0, 660.8), (30.0, 659.6), (103.0, 659.6)]
RAMPS = [(0, 25748648, 14)]
STEEL = MAUVE


def build():
    return footbridge.build(sys.modules[__name__])


if __name__ == "__main__":
    footbridge.main(sys.modules[__name__])
