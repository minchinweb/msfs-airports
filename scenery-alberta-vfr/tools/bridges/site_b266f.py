"""B266 Houses on the east side of 84 Street NW, 104 to 106 Avenue.  Data and look: houses84.py; builder: houses85.py."""

from houses84 import *


def build():
    return street(
        "b266f",
        "Houses, 84 Street east side, 104 to 106 Avenue",
        [n for n in EAST84 if 1670 < PLACE[n][1] < 2100],
        road="84_street",
    )
