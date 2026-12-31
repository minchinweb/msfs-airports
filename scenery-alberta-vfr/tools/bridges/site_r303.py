"""R303 Hawrelak / Buena Vista Footbridge (1996): a five-span box-truss footbridge whose trusses rise to a peak over the middle span.

Sourced (docs/edmonton-bridges/reference/R303-hawrelak-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (82235-1): spans, type, year;
  * trusses, lookout, pier ends beside the chords: 2019 aerial, 2018 LiDAR, photos on Commons.

Assumed (flagged): panel length (about 5 m), how far the tall trusses lean in, the depth of the piers' foot.
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R303", "Hawrelak / Buena Vista Footbridge"
DATUM = 617.30
F = "R303-hawrelak-footbridge"
WAY = 23236383
LAT0, LON0 = 53.5227, -113.5469
MODEL = "br_r303_hawrelak_footbridge"

A, Z = (53.5216162, -113.5480505), (53.5237831, -113.5457603)
KIND = "through"
ENDS = (4.2, 281.5)
PIERS = [54.2, 113.9, 179.7, 240.7]
WD = 4.8
DECK_SW, EDGE_SW, STEEL = CONC, CONCD, RUST
LEVELS = [
    (0, 627.55),
    (4.2, 627.75),
    (20, 628.4),
    (41, 628.75),
    (70, 629.1),
    (105, 629.5),
    (141, 629.75),
    (209, 630.0),
    (260, 629.9),
    (281, 629.45),
    (290, 629.15),
]
GROUND = [
    (0, 627.5),
    (4, 626.4),
    (9, 624.4),
    (25, 623.8),
    (33, 623.7),
    (41, 620.6),
    (49, 618.0),
    (57, 617.3),
    (249, 617.3),
    (257, 621.2),
    (265, 626.3),
    (273, 627.9),
    (281, 628.9),
    (290, 629.1),
]  # bare earth along the deck
VIEWS = [(142.0, 153.5, -4.6, 4.6)]
LAMPS = None
PANEL, LEAN, INCLINED = 5.0, 0.16, False
TOPS = [
    (0, 4.4),
    (110, 4.6),
    (113.9, 5.2),
    (121, 6.3),
    (129, 8.2),
    (137, 9.5),
    (145, 10.1),
    (152, 10.3),
    (161, 8.8),
    (169, 6.7),
    (177, 5.1),
    (181, 4.7),
    (290, 4.7),
]
PIER = (0.7, 4.6, 4.0)


def build():
    return riverfoot.build(sys.modules[__name__])
