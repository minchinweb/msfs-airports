"""Y75 Yellowhead / 97 Street: Alberta 79365-1, a single-point interchange on one wide slab over the walled Yellowhead trench (1982).

Sourced (docs/edmonton-bridges/reference/Y75-yellowhead-97-street NOTES.md, HANDOFF-T2.md):
  * Alberta Structure-Export.csv: one span of 27.9 m, gross deck width 64 m, clear roadway 29.3 m, precast concrete deck;
  * plan of the trench walls and the curved deck edges: City of Edmonton 2019 aerial;
  * heights: 2018 LiDAR, deck and streets about 667.0 m, Yellowhead about 660.7 m under the deck, trench rim 666.4 m at 120 m;
  * flat soffit, no centre pier, wall pilasters, median barrier: street photo mly-745235496167468.
Assumed (flagged): slab depth 1.0 m (leaves about 5.3 m clear), pilaster size and spacing, parapet height, wall length modelled (45 m
past the deck each way), the lane lines; the left-turn paths, traffic islands, signals and sign gantries are left out.
"""

import sys

from bridgelib import *
import trench_slab

CODE, TITLE = "Y75", "Yellowhead / 97 Street"
DATUM = 660.00
F = "Y75-yellowhead-97-street"
STREET = 472577432  # 97 Street deck way
TRENCH = [  # trench centre line, west to east (2019 aerial)
    (53.5814391, -113.4931790),
    (53.5814117, -113.4910653),
]
LAT0, LON0 = 53.5814254, -113.4921222
HALF = 13.95  # half the 27.9 m span: the wall faces
UW, UE = -26.2, 25.8  # deck edges at mid-span, off the trench centre point
BOW = (12.3, 12.3)  # how much further out the edges are at the walls (half ellipse)
TOP, DEPTH = 7.08, 1.0  # deck top 667.08 m, just clear of the street terrain
WALL_OUT = 45.0  # walls past the deck ends
PARAPET = 0.8
CARRIAGE = (-16.0, 12.5)  # 97 Street asphalt, right of way 472577432 negative
MODEL = "br_y75_yellowhead_97_street"
VIEWS = [("a", 250.0, 25.0), ("b", 120.0, 20.0), ("c", 185.0, 60.0)]
LANES = 8
RIM = [(-90.0, 6.65), (-30.0, 6.95), (30.0, 6.95), (90.0, 6.65)]  # LiDAR
FOOT = [(-90.0, 1.29), (-45.0, 0.3), (45.0, 0.3), (90.0, 1.29)]  # just below the road

THIS = sys.modules[__name__]


def build():
    return trench_slab.build(THIS)
