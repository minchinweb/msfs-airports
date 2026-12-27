"""R315 Rundle Park Footbridge (1977): a six-span deck-truss footbridge with a plank deck and two lookouts.

Sourced (docs/edmonton-bridges/reference/R315-rundle-park-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (82188-1): spans, type, year;
  * truss depth (2.0 m) and lamp posts: their shadows on the river in the 2019 aerial, scaled by the deck width; the same type as R313.

Assumed (flagged): panel length, pier size, sides the lamps stand on.
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R315", "Rundle Park Footbridge"
DATUM = 610.30
F = "R315-rundle-park-footbridge"
WAY = 23236461
LAT0, LON0 = 53.5631, -113.3794
MODEL = "br_r315_rundle_park_footbridge"

A, Z = (53.5632552, -113.3819564), (53.5629578, -113.3768152)
KIND = "deck"
ENDS = (8.0, 343.0)
PIERS = [36.0, 97.8, 159.3, 220.8, 282.0]
WD = 4.9
DECK_SW, EDGE_SW, STEEL = PIERBEIGE, RUST, RUST
LEVELS = [
    (0, 625.42),
    (9, 625.72),
    (41, 626.10),
    (73, 626.50),
    (105, 626.90),
    (137, 627.30),
    (169, 627.69),
    (201, 628.09),
    (233, 628.50),
    (265, 628.93),
    (297, 629.31),
    (337, 629.81),
    (343, 629.9),
    (350, 630.1),
]
GROUND = [
    (0, 625.2),
    (9, 621.2),
    (17, 618.8),
    (33, 616.8),
    (41, 614.6),
    (65, 613.1),
    (81, 610.4),
    (289, 610.3),
    (297, 613.0),
    (313, 614.6),
    (321, 617.2),
    (329, 621.1),
    (337, 623.6),
    (345, 627.0),
    (350, 629.5),
]  # bare earth along the deck
VIEWS = [(152.4, 158.4, -5.0, 5.0), (222.0, 228.2, -5.0, 5.0)]
LAMPS = (12.0, 334.0, 22, 1)
PANEL, DEPTH = 6.1, 2.0
PIER = (0.7, 4.2, 3.4)
APPROACH = [(0.0, 7.9), (343.1, 350.0)]


def build():
    return riverfoot.build(sys.modules[__name__])
