"""Y72 Yellowhead / Wayne Gretzky Drive (Fort Road): Alberta 82246-1, a single-point interchange on one wide slab over the walled
Yellowhead trench (1995).

Sourced (docs/edmonton-bridges/reference/Y72-yellowhead-wayne-gretzky-drive HANDOFF-T2.md):
  * Alberta Structure-Export.csv: one span of 35.5 m, precast concrete deck, the same span code (CXP) as Y71;
  * plan of the trench walls and the curved deck edges: City of Edmonton 2019 aerial;
  * heights: 2018 LiDAR, deck about 662.5 m at the middle and 662.2 m near its ends, Yellowhead about 654.5 to 655.5 m under it.
Assumed (flagged): slab depth 2.0 m, flat soffit, wall pilasters and median barrier as at Y71; parapet height, wall length modelled
(40 m past the deck each way), the lane lines; the left-turn paths, traffic islands and signals are left out.
"""

import sys

from bridgelib import *
import trench_slab

CODE, TITLE = "Y72", "Yellowhead / Wayne Gretzky Drive"
DATUM = 654.00
F = "Y72-yellowhead-wayne-gretzky-drive"
STREET = 472604804  # northbound way over the slab
TRENCH = [  # trench centre line, north-west to south-east (2019 aerial)
    (53.5811221, -113.4536994),
    (53.5808804, -113.4534074),
    (53.5802316, -113.4525529),
    (53.5798077, -113.4519320),
]
LAT0, LON0 = 53.5805550, -113.4529784
HALF = 16.2  # half the distance between the wall faces
UW, UE = -32.0, 32.4  # deck edges at mid-span, off the centre point
BOW = (13.5, 13.5)  # how much further out the edges are at the walls
TOP, DEPTH = 8.50, 2.0  # deck top 662.50 m
WALL_OUT = 40.0  # walls past the deck ends
PARAPET = 0.8
CARRIAGE = (
    -9.0,
    22.0,
)  # street asphalt, both directions, left (north-west) of the northbound way positive
MODEL = "br_y72_yellowhead_gretzky"
VIEWS = [("a", 250.0, 25.0), ("b", 160.0, 20.0), ("c", 185.0, 60.0)]
LANES = 8
RIM = [  # LiDAR
    (-90.0, 7.5),
    (-60.0, 7.85),
    (-30.0, 8.15),
    (30.0, 8.15),
    (60.0, 7.85),
    (90.0, 7.4),
]
FOOT = [  # just below the road
    (-90.0, 1.3),
    (-60.0, 0.45),
    (-45.0, 0.15),
    (-30.0, 0.15),
    (45.0, 0.85),
    (60.0, 1.4),
    (90.0, 2.65),
]

THIS = sys.modules[__name__]


def build():
    return trench_slab.build(THIS)
