"""B266 Houses on the west side of 85 Street NW, 92 to 95 Avenue (9206 to 9360, and 9502 92 Avenue on the corner).  Data and builder: houses85.py."""

from houses85 import *


def build():
    return street(
        "b266b",
        "Houses, 85 Street west side, 92 to 95 Avenue",
        [n for n in WEST if n < "9400" or n == "9502"],
    )
