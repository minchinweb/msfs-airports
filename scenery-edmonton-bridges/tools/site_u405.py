"""U405 111 Street underpass, Capital Line: beige walled trenches with cross struts every 6 m, under the 111 Street and 61 Avenue corner.
Plan and struts: 2019 aerial; levels: 2018 LiDAR (its struts read as ground, so the floor is carried on at the visible grade); look:
Street View (2025).
"""

from lrtunder import *


def build():
    return underpass("U405", "111 Street underpass", [
        dict(rid=33, s0=0.0, s1=222.0, R=-2.8, L=7.8, mouth=0.0, top=[(0, 669.0), (222, 669.0)], right=(0.0, 222.0), left=(0.0, 222.0), struts=(4.6, 94.6, 6.0)),
        dict(rid=49, s0=0.0, s1=43.0, R=-3.4, L=7.8, mouth=0.0, top=[(0, 669.4), (22, 669.2), (43, 665.0)], right=(0.0, 43.0), left=(0.0, 43.0), struts=(1.0, 31.0, 6.0)),
    ], PIERBEIGE, coping=CONC)  # fmt: skip
