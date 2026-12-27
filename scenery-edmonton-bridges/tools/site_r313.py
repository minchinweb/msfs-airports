"""R313 Capilano Footbridge (1977): a five-span deck-truss footbridge with a plank deck and two lookouts.

Sourced (docs/edmonton-bridges/reference/R313-capilano-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (82186-1): spans, type, year;
  * truss depth (2.0 m) and lamp posts: their shadows on the river in the 2019 aerial, scaled by the deck width.

Assumed (flagged): panel length, pier size, sides the lamps stand on.
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R313", "Capilano Footbridge"
DATUM = 611.50
F = "R313-capilano-footbridge"
WAY = 23236445
LAT0, LON0 = 53.5633, -113.4193
MODEL = "br_r313_capilano_footbridge"

A, Z = (53.5645626, -113.4193077), (53.5617841, -113.4193121)
KIND = "deck"
ENDS = (17.4, 293.2)
PIERS = [78.9, 140.4, 201.9, 263.2]
WD = 4.9
DECK_SW, EDGE_SW, STEEL = PIERBEIGE, RUST, RUST
LEVELS = [
    (0, 632.6),
    (9, 632.4),
    (17.4, 632.27),
    (41, 631.82),
    (73, 631.28),
    (105, 630.76),
    (137, 630.22),
    (169, 629.69),
    (201, 629.16),
    (233, 628.66),
    (265, 628.10),
    (293, 627.62),
    (304, 627.3),
]
GROUND = [
    (0, 632.4),
    (9, 631.3),
    (17, 627.4),
    (25, 624.8),
    (33, 621.5),
    (41, 616.2),
    (49, 611.5),
    (233, 611.5),
    (241, 613.5),
    (257, 615.3),
    (273, 617.9),
    (289, 622.1),
    (297, 625.3),
    (304, 627.0),
]  # bare earth along the deck
VIEWS = [(133.2, 139.4, -5.0, 5.0), (203.2, 209.4, -5.0, 5.0)]
LAMPS = (27.0, 283.0, 17, 1)
PANEL, DEPTH = 6.1, 2.0
PIER = (0.7, 4.2, 3.4)
APPROACH = [(3.0, 17.3), (293.3, 304.0)]


def build():
    return riverfoot.build(sys.modules[__name__])
