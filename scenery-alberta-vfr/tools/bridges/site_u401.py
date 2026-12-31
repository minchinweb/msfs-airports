"""U401 Menzies south portal, Capital Line: a walled cut in the trees at the south end of R305 with a plain concrete head wall.

No street imagery; from the 2019 aerial and the 2018 LiDAR (cut floor 638.4 m, bank 643 to 645 m).  Rail level = R305's (638.28 m).
"""

from lrtlib import *


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        L1 = ln.gap(5) + 3.3
        for m in lod:
            top = profile([(0.0, 643.3 - ln.datum), (10.0, 645.0 - ln.datum)])
            for t, th in ((-3.3, -0.5), (L1, 0.5)):
                wall(m, ln.ax, [0.0, 10.0], t, ln.Y(0) - 1.2, top, th, CONCD)
            mouth(
                m,
                ln.ax,
                10.0,
                1,
                -3.3,
                L1,
                ln.Y(10),
                645.2 - ln.datum,
                CONCD,
                lid=6.0,
                lid_sw=GRASS,
            )
        extra += cut(ln, "U401", "Menzies south portal", 10.0, 14.0, -3.3, L1)

    return portal(
        "U401", "Menzies south portal", [(53, 0.0, 10.0, -3.3, lambda s: 7.9)], rest
    )
