"""U400 Menzies north portal, Capital Line: the tunnel mouth at the north end of R305, a curved concrete head wall in the river bank.

Street View (2025).  Rail level = R305's (638.28 m).  Bank heights: 2018 LiDAR (638 m at the bridge end, 645 m 10 m behind the face).
"""

from lrtlib import *


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        ax = ln.ax
        L1 = ln.gap(16)
        top = 646.0 - ln.datum
        for m in lod:
            mouth(
                m,
                ax,
                16.0,
                1,
                -3.4,
                L1 + 3.4,
                ln.Y(16),
                top,
                CONC,
                lid=6.0,
                lid_sw=GRASS,
            )
            # wing walls curving back into the bank
            for t0, sg in ((-3.9, -1), (L1 + 3.9, 1)):
                w = [(0.0, 0.0), (0.6, 2.5), (2.0, 5.0), (4.2, 7.2)]
                if m is lod[2]:
                    w = [w[0], w[-1]]
                for (d0, a0), (d1, a1) in zip(w, w[1:]):
                    p, q = ax.en(16.3 + d0, t0 + sg * a0), ax.en(
                        16.3 + d1, t0 + sg * a1
                    )
                    h0, h1 = top + 0.35 - a0 * 0.25, top + 0.35 - a1 * 0.25
                    lo = ln.Y(16) - 1.0
                    wx = Axis([p, q])
                    loft(m, wx, [0.0, wx.L], lambda k: [(-0.25, lo), (-0.25, (h0, h1)[k]), (0.25, (h0, h1)[k]), (0.25, lo)], [CONC] * 3)  # fmt: skip
        extra += cut(ln, "U400", "Menzies north portal", 16.0, 20.0, -3.4, L1 + 3.4)

    return portal(
        "U400", "Menzies north portal", [(56, 0.0, 16.0, -3.9, lambda s: 10.9)], rest
    )
