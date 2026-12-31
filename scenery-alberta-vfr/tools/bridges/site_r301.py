"""R301 Fort Edmonton Footbridge (2010): a three-span suspension footbridge with concrete-capped steel towers standing on round lookouts.

Sourced (docs/edmonton-bridges/reference/R301-fort-edmonton-footbridge NOTES.md):
  * plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it;
  * levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it;
  * Alberta Structure-Export.csv (85308-1): spans, type, year;
  * towers, caps, shelter plates, round platforms, cable line: photos on Commons, 2018 LiDAR (1.5 m cuts) and 2019 aerial.

Assumed (flagged): hanger spacing (3.45 m), pier thickness, size of the opening in the pier.
"""

import sys

from bridgelib import *
import riverfoot

CODE, TITLE = "R301", "Fort Edmonton Footbridge"
DATUM = 619.00
F = "R301-fort-edmonton-footbridge"
WAY = 87846855
LAT0, LON0 = 53.4953, -113.5904
MODEL = "br_r301_fort_edmonton_footbridge"

A, Z = (53.4955793, -113.5885704), (53.4950484, -113.5921894)
KIND = "suspension"
ENDS = (-0.5, 247.6)
PIERS = [54.0, 192.4]
WD = 6.3
DECK_SW, EDGE_SW, STEEL = CONC, CONC, DARK
LEVELS = [
    (-20, 629.55),
    (-8, 629.71),
    (1, 630.09),
    (9, 630.27),
    (17, 630.56),
    (25, 630.84),
    (33, 631.10),
    (41, 631.40),
    (49, 631.72),
    (54, 631.88),
    (65, 632.25),
    (73, 632.44),
    (81, 632.60),
    (89, 632.70),
    (97, 632.76),
    (113, 632.80),
    (129, 632.80),
    (145, 632.76),
    (153, 632.70),
    (161, 632.59),
    (169, 632.45),
    (177, 632.29),
    (185, 632.08),
    (192.4, 631.86),
    (201, 631.55),
    (209, 631.24),
    (217, 630.93),
    (225, 630.67),
    (233, 630.39),
    (241, 630.13),
    (249, 629.85),
    (258, 629.55),
    (267, 629.35),
]
GROUND = [
    (-20, 629.3),
    (-8, 628.0),
    (1, 625.6),
    (9, 623.3),
    (17, 619.2),
    (25, 619.0),
    (225, 619.0),
    (233, 622.1),
    (241, 625.4),
    (249, 626.6),
    (258, 628.3),
    (267, 629.2),
]  # bare earth along the deck
VIEWS = []
LAMPS = None
CAP, SHELTER, SAG = 648.1, 636.3, 0.5
LEGSIDE = (1, -1)  # the side of the tower leg that carries the shelter plate
ROUNDS = [(-12.6, 2.0, 7.3), (54.0, 1.9, 7.3), (192.4, -1.9, 7.3), (258.8, -2.0, 7.3)]
CUTS = [(48.4, 59.6), (186.8, 198.0)]  # the round platforms take over from the deck


def build():
    return riverfoot.build(sys.modules[__name__])
