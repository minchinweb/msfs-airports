"""R300 Terwillegar Park Footbridge (2016): a three-span stressed-ribbon footbridge with white folded canopies over its two river piers.

Sourced (docs/edmonton-bridges/reference/R300-terwillegar-park-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (85350-1): spans, type, year;
  * deck thickness 0.465 m, 86 precast panels 5.3 m wide: published descriptions (Structurae; construction papers);
  * canopies and plazas: 2018 LiDAR (2 m cuts) and 2019 aerial; photo from downstream on Commons.

Assumed (flagged): pier size, the masts and struts of the canopies (seen only from far off).
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R300", "Terwillegar Park Footbridge"
DATUM = 619.80
F = "R300-terwillegar-park-footbridge"
WAY = 417689181
LAT0, LON0 = 53.4812, -113.5982
MODEL = "br_r300_terwillegar_park_footbridge"

A, Z = (53.4801832, -113.5992205), (53.4822172, -113.5972201)
KIND = "ribbon"
ENDS = (4.0, 258.0)
PIERS = [75.6, 176.2]
WD = 5.3
DECK_SW, EDGE_SW, STEEL = GREY, CONC, RAILSTEEL
LEVELS = [
    (-22, 631.60),
    (1, 631.58),
    (9, 631.27),
    (17, 631.12),
    (25, 631.05),
    (33, 631.07),
    (41, 631.16),
    (49, 631.33),
    (57, 631.52),
    (65, 632.00),
    (71, 632.36),
    (75.6, 632.48),
    (80, 632.36),
    (89, 631.77),
    (97, 631.33),
    (105, 631.09),
    (113, 630.94),
    (121, 630.87),
    (129, 630.87),
    (137, 630.92),
    (145, 631.05),
    (153, 631.28),
    (161, 631.71),
    (170, 632.38),
    (176.2, 632.52),
    (182, 632.3),
    (193, 631.53),
    (201, 631.21),
    (209, 631.03),
    (217, 630.95),
    (225, 630.91),
    (233, 630.94),
    (241, 631.06),
    (249, 631.29),
    (257, 631.57),
    (262, 631.67),
    (282, 631.60),
]
GROUND = [
    (-22, 631.3),
    (-6, 628.7),
    (9, 625.7),
    (17, 623.1),
    (25, 620.3),
    (33, 619.8),
    (217, 619.8),
    (225, 621.7),
    (241, 623.0),
    (249, 626.5),
    (257, 627.9),
    (265, 628.8),
    (272, 630.5),
    (282, 631.4),
]  # bare earth along the deck
VIEWS = []
LAMPS = None
DEPTH = 0.465
# half length, inner and outer offsets of a canopy wing, level of its inner edge and of its outer tip
CANOPY = (8.6, 3.0, 7.9, 638.45, 636.8)
PLAZAS = [
    [
        (3.9, 2.7),
        (0.0, 6.5),
        (-16.0, 6.5),
        (-20.5, 2.6),
        (-20.5, -2.6),
        (-16.0, -6.5),
        (0.0, -6.5),
        (3.9, -2.7),
    ],
    [
        (258.1, 2.7),
        (262.0, 6.3),
        (277.0, 6.3),
        (281.5, 2.6),
        (281.5, -2.6),
        (277.0, -6.3),
        (262.0, -6.3),
        (258.1, -2.7),
    ],
]


def build():
    return riverfoot.build(sys.modules[__name__])
