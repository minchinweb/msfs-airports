"""B266 Houses on the west side of 85 Street NW, 95 to 98 Avenue (9510 to 9662).  Data and builder: houses85.py."""

from houses85 import *


def build():
    return street(
        "b266",
        "Houses, 85 Street west side, 95 to 98 Avenue",
        [n for n in WEST if n > "9502"],
    )
