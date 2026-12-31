"""B266 Houses on the east side of 84 Street NW, 101 to 104 Avenue.  Data and look: houses84.py; builder: houses85.py."""

from houses84 import *


def build():
    return street(
        "b266e",
        "Houses, 84 Street east side, 101 to 104 Avenue",
        [n for n in EAST84 if 1100 < PLACE[n][1] < 1670],
        road="84_street",
    )
