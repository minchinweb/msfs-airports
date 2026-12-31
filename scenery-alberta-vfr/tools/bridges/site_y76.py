"""Y76 Yellowhead / 82 Street: Alberta 41170, a single-point interchange on one wide slab over the walled Yellowhead trench (1988).

Sourced (docs/edmonton-bridges/reference/Y76-yellowhead-82-street NOTES.md, HANDOFF-T2.md):
  * Alberta Structure-Export.csv: one span of 34.2 m, theoretical clearance 5.2 m, precast concrete deck;
  * plan of the trench walls (31 m between faces) and the curved deck edges: City of Edmonton 2019 aerial;
  * heights: 2018 LiDAR, deck and streets about 665.2 m, Yellowhead about 658.0 m under the deck;
  * flat soffit, no centre pier, wall pilasters, median barrier: street photos mly-157999896279882 and mly-1134779473655751.
Assumed (flagged): slab depth 2.0 m (from the clearance), pilaster size and spacing, parapet height, wall length modelled (40 m past the
deck each way), the lane lines; the left-turn paths, traffic islands, signals and wall texture are left out.
"""

import sys

from bridgelib import *
import trench_slab

CODE, TITLE = "Y76", "Yellowhead / 82 Street"
DATUM = 657.50
F = "Y76-yellowhead-82-street"
STREET = 472538991  # 82 Street northbound deck way
TRENCH = [  # trench centre line, west to east (2019 aerial)
    (53.5821552, -113.4684315),
    (53.5821950, -113.4679167),
    (53.5822429, -113.4666873),
    (53.5822574, -113.4660141),
]
LAT0, LON0 = 53.5822221, -113.4673175
HALF = 15.5  # half the distance between the wall faces
UW, UE = -26.7, 26.7  # deck edges at mid-span, off the centre point
BOW = (13.1, 15.1)  # how much further out the west and east edges are at the walls
TOP, DEPTH = 7.78, 2.0  # deck top 665.28 m, just clear of the street terrain
WALL_OUT = 40.0  # walls past the deck ends
PARAPET = 0.8
CARRIAGE = (
    -6.5,
    18.3,
)  # 82 Street asphalt, both directions, left (west) of the northbound way positive
MODEL = "br_y76_yellowhead_82_street"
VIEWS = [("a", 250.0, 25.0), ("b", 120.0, 20.0), ("c", 185.0, 60.0)]
LANES = 7
RIM = [(-80.0, 7.3), (-45.0, 7.35), (0.0, 7.6), (45.0, 7.35), (85.0, 7.2)]  # LiDAR
FOOT = [  # just below the road
    (-80.0, 0.6),
    (-60.0, 0.2),
    (-45.0, 0.05),
    (-30.0, 0.05),
    (30.0, 0.5),
    (45.0, 0.9),
    (60.0, 1.5),
    (85.0, 2.5),
]

THIS = sys.modules[__name__]


def build():
    return trench_slab.build(THIS)
