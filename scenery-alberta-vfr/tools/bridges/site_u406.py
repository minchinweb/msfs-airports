"""U406 Belgravia underpass, Capital Line under Belgravia Road: walled trenches at both ends.
Plan: 2019 aerial; levels: 2018 LiDAR; look: Street View (2025), beige concrete.
"""

from lrtunder import *


def build():
    return underpass("U406", "Belgravia underpass", [
        dict(rid=49, s0=1638.0, s1=1748.0, R=-5.2, L=6.4, mouth=1748.0, top=[(1638, 665.5), (1748, 665.3)], right=(1638.0, 1748.0), left=(1713.0, 1748.0)),
        dict(rid=51, s0=0.0, s1=18.0, R=-5.2, L=6.4, mouth=0.0, top=[(0, 665.5), (8, 665.0), (18, 662.8)], right=(0.0, 18.0), left=(0.0, 18.0)),
    ], PIERBEIGE, coping=CONC)  # fmt: skip
