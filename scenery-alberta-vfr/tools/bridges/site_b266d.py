"""B266 Houses on the east side of 84 Street NW, 98 to 101 Avenue.  Data and look: houses84.py; builder: houses85.py."""

from houses84 import *


def build():
    return street(
        "b266d",
        "Houses, 84 Street east side, 98 to 101 Avenue",
        [n for n in EAST84 if 0 < PLACE[n][1] < 1100],
        road="84_street",
    )
