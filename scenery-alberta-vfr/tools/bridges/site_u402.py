"""U402 University south portal, Capital Line: the trench north of Health Sciences, on the west side of 114 Street.

Beige concrete walls with square pilasters and a dark pipe rail (Street View, 2025).  Plan: 2019 aerial; the west (left) track enters its
own opening 23 m before the east one.  Floor: 2018 LiDAR.
"""

from lrtlib import *

S0, SW, S1 = 1425.0, 1532.0, 1555.0
R = -3.0
L = lambda s: 13.6 - 4.0 * (s - S0) / (S1 - S0)
MID = 4.2


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        ax = ln.ax
        tr = profile([(S0, 673.0 - ln.datum), (S1, 673.6 - ln.datum)])
        for m in lod:
            far = m is lod[2]
            us = grid(S0, S1, 8.0) if not far else [S0, S1]
            wall(
                m,
                ax,
                us,
                R,
                lambda s: ln.Y(s) - 1.0,
                lambda s: tr(s) + 0.5,
                -0.5,
                PIERBEIGE,
            )
            us = grid(S0, SW, 8.0) if not far else [S0, SW]
            wall(
                m,
                ax,
                us,
                L,
                lambda s: ln.Y(s) - 1.0,
                lambda s: tr(s) + 0.5,
                0.5,
                PIERBEIGE,
            )
            mouth(m, ax, SW, 1, MID + 0.5, L(SW), ln.Y(SW), tr(SW), PIERBEIGE, clear=5.0, lid=S1 - SW + 6.0, lid_sw=CONC)  # fmt: skip
            wall(
                m, ax, [SW + 0.6, S1], MID, lambda s: ln.Y(s) - 1.0, tr, 0.48, PIERBEIGE
            )
            mouth(
                m,
                ax,
                S1,
                1,
                R,
                MID - 0.05,
                ln.Y(S1),
                tr(S1),
                PIERBEIGE,
                clear=5.0,
                th=0.45,
                lid_sw=CONC,
            )
        for s in grid(S0 + 2, S1 - 2, 6.0):
            for t in (R + 0.0, L(s)) if s < SW else (R,):
                o = 0.12 if t < 0 else -0.12
                ribbon(
                    lod[0],
                    ax,
                    s - 0.3,
                    s + 0.3,
                    min(t, t + o),
                    max(t, t + o),
                    ln.Y(s) - 0.5,
                    tr(s) + 0.4,
                    PIERBEIGE,
                )
        pipe_rail(lod[0], ax, S0, S1, R - 0.25, lambda s: tr(s) + 0.5, DARK)
        wx = Axis([ax.en(s, L(s) + 0.25) for s in grid(S0, SW, 10.0)])
        pipe_rail(lod[0], wx, 0.0, wx.L, 0.0, lambda u: tr(S0 + u) + 0.5, DARK)
        extra += cut(ln, "U402", "University south portal", S1, S1 + 4.0, R, MID)

    return portal(
        "U402",
        "University south portal",
        [(51, S0, SW, R, L), (51, SW, S1, R, MID)],
        rest,
    )
