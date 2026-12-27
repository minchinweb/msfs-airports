"""R314 Ainsworth Dyer Footbridge (1977): a five-span box-truss footbridge with a plank deck and two lookouts.

Sourced (docs/edmonton-bridges/reference/R314-ainsworth-dyer-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (82190-1): spans, type, year;
  * trusses, lookouts, piers: 2019 aerial, 2018 LiDAR, panorama on Commons; the Alberta record lists four of the five spans.

Assumed (flagged): deck level: the roof bracing hides the deck in the LiDAR, so it is the lowest returns (0.3 m or so); the half-round notch in each pier top is left out.
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R314", "Ainsworth Dyer Footbridge"
DATUM = 611.10
F = "R314-ainsworth-dyer-footbridge"
WAY = 23236448
LAT0, LON0 = 53.555, -113.3983
MODEL = "br_r314_ainsworth_dyer_footbridge"

A, Z = (53.5557014, -113.3966328), (53.5543242, -113.3999165)
KIND = "through"
ENDS = (4.8, 265.5)
PIERS = [53.2, 101.4, 170.2, 217.8]
WD = 4.4
DECK_SW, EDGE_SW, STEEL = PIERBEIGE, RUST, RUST
LEVELS = [
    (0, 627.25),
    (4.8, 627.4),
    (17, 627.35),
    (41, 627.1),
    (65, 626.75),
    (97, 626.3),
    (130, 625.9),
    (161, 625.35),
    (201, 624.5),
    (225, 623.8),
    (250, 623.25),
    (265.5, 622.75),
    (276, 622.4),
]
GROUND = [
    (0, 627.2),
    (4.8, 626.7),
    (9, 625.0),
    (17, 618.8),
    (25, 613.9),
    (33, 611.1),
    (249, 611.2),
    (257, 614.6),
    (265, 619.4),
    (270, 621.9),
    (276, 622.3),
]  # bare earth along the deck
VIEWS = [(94.6, 107.8, -4.7, 0), (163.2, 176.8, 0, 4.7)]
LAMPS = None
PANEL, LEAN, INCLINED = 6.9, 0.0, False
TOPS = [(0, 4.4), (290, 4.5)]
PIER = (0.7, 4.2, 3.7)
APPROACH = [(265.6, 276.0)]


def build():
    return riverfoot.build(sys.modules[__name__])
