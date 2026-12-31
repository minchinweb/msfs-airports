"""U399 95 Street portal, Capital Line: a short walled trench west of 95 Street, then the tunnel's long concrete lid standing above ground.

Street View (2025): a wide black rectangular mouth under a concrete lid over 100 m long.  Lid outline: 2019 aerial (147 m, 10.2 m wide);
its height: 2018 DSM (5 m above the ground at the mouth, down to grade at the west end).  Rail: the 2018 LiDAR trench floor.
"""

from lrtlib import *
from lrtlib import _T

S0, S1 = 2700.0, 2728.0
R, L = -2.2, 7.8


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        g = 664.4 - ln.datum
        for m in lod:
            us = grid(S0, S1, 7.0) if m is not lod[2] else [S0, S1]
            for t, th in ((R, -0.4), (L, 0.4)):
                wall(m, ln.ax, us, t, g - 2.0, g + 0.5, th, CONCD)
            top = 669.4 - ln.datum
            mouth(m, ln.ax, S1, 1, R, L, ln.Y(S1), top, CONCD, clear=4.9, lid=4.0)
        for t in (R - 0.2, L + 0.2):
            pipe_rail(lod[0], ln.ax, S0, S1, t, g + 0.5)
        lid = ln.fr.axis(_T[152]["points"])
        h = [
            (4.0, 14.5, 669.4, 669.4),
            (14.5, 30.0, 670.3, 670.3),
            (30.0, 147.0, 668.6, 664.9),
        ]
        for a, b, y0, y1 in h:
            f = profile([(a, y0 - ln.datum), (b, y1 - ln.datum)])
            q = grid(a, b, 12.0)
            for m in lod:
                u = q if m is not lod[2] else [a, b]
                loft(m, lid, u, lambda k: [(R - 0.5, g - 1.0), (R - 0.5, f(u[k])), (L + 0.5, f(u[k])), (L + 0.5, g - 1.0)], [CONCD, CONC, CONCD])  # fmt: skip

    return portal("U399", "95 Street portal", [(41, S0, S1, R, L)], rest)
