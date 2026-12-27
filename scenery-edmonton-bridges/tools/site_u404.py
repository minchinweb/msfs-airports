"""U404 Yellowhead underpass, Capital Line under the CN yard tracks: a walled trench south of it, a head wall in an open cut north of it.
Plan: 2019 aerial; levels: 2018 LiDAR; look: Street View (2025), plain concrete.
"""

from lrtunder import *


def build():
    return underpass("U404", "Yellowhead underpass", [
        dict(rid=44, s0=0.0, s1=106.0, R=-2.6, L=8.0, mouth=0.0, top=[(0, 657.9), (106, 657.8)], right=(0.0, 106.0), left=(0.0, 106.0)),
        dict(rid=35, s0=0.0, s1=8.0, R=-3.0, L=8.0, mouth=0.0, top=[(0, 657.0), (8, 653.2)], right=(0.0, 8.0), left=(0.0, 8.0)),
    ], CONCD)  # fmt: skip
