"""U403 Metro Line portal and MacEwan station: the trench between Rogers Place and MacEwan University.

Grey concrete walls with a steel rail, a planted lid over the tunnel mouth, and the station's island platform under one long grey roof
(Street View, 2025; 2019 aerial for the plan; 2018 LiDAR for the floor, 661 m, and the roof, 666 m).
"""

from lrtlib import *
from lrtlib import _G

S0, S1 = 2700.0, 2909.0
R = -3.0
L = profile([(2700, 15.5), (2820, 16.5), (2870, 15.5), (2909, 13.0)])
ROOF = (2768.0, 2879.0, 1.7, 10.8)


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        ax = ln.ax
        d = ln.datum
        tr = profile(
            [
                (s, y - d)
                for s, y in (
                    (2700, 662.6),
                    (2740, 662.9),
                    (2790, 664.2),
                    (2836, 665.3),
                    (2909, 666.4),
                )
            ]
        )
        tl = profile(
            [
                (s, y - d)
                for s, y in (
                    (2700, 662.4),
                    (2760, 662.6),
                    (2820, 664.0),
                    (2870, 665.0),
                    (2909, 666.0),
                )
            ]
        )
        for m in lod:
            us = (
                grid(S0, S1, 10.0)
                if m is not lod[2]
                else [2700.0, 2790.0, 2836.0, 2909.0]
            )
            wall(
                m, ax, us, R, lambda s: ln.Y(s) - 1.0, lambda s: tr(s) + 0.3, -0.5, CONC
            )
            wall(
                m, ax, us, L, lambda s: ln.Y(s) - 1.0, lambda s: tl(s) + 0.3, 0.5, CONC
            )
            mouth(
                m,
                ax,
                S1,
                1,
                R,
                L(S1),
                ln.Y(S1),
                tr(S1),
                CONC,
                clear=5.0,
                lid=9.0,
                lid_sw=GRASS,
            )
        pipe_rail(lod[0], ax, S0, S1, R - 0.25, lambda s: tr(s) + 0.3)
        q = grid(S0, S1, 20.0)
        wx = Axis([ax.en(s, L(s) + 0.25) for s in q])
        pipe_rail(
            lod[0], wx, 0.0, wx.L, 0.0, lambda u: tl(S0 + u * (S1 - S0) / wx.L) + 0.3
        )
        # island platform and its roof
        rid, a, b, t0, t1 = _G["platforms"]["MacEwan"][0]
        lo = min(ln.gap(s) for s in grid(a, b, 10.0))
        t0, t1 = 1.55, lo - 1.55
        y = lambda s: ln.Y(s) + 0.95
        for m in lod:
            us = grid(a, b, 15.0) if m is not lod[2] else [a, b]
            loft(m, ax, us, lambda k: [(t0, y(us[k]) - 1.4), (t0, y(us[k])), (t1, y(us[k])), (t1, y(us[k]) - 1.4)], [CONCD, CONC, CONCD])  # fmt: skip
            r0, r1, u0, u1 = ROOF
            u1 = min(u1, lo + 0.6)
            q = grid(r0, r1, 15.0) if m is not lod[2] else [r0, r1]
            h = 666.0 - d
            loft(m, ax, q, lambda k: [(u0, h - 0.5), (u0, h), (u1, h), (u1, h - 0.5), (u0, h - 0.5)], [DGREY, GREY, DGREY, CONCD])  # fmt: skip
        for s in grid(ROOF[0] + 3, ROOF[1] - 3, 7.5):
            for t in (t0 + 1.6, t1 - 1.6):
                beam(lod[0], ax.p3(s, t, y(s)), ax.p3(s, t, 665.5 - d), 0.3, 0.3, GREY)
        for e, g in ((t0, 1), (t1, -1)):
            us = grid(a, b, 15.0)
            for p, q in zip(us, us[1:]):
                w0, w1 = sorted((e + g * 0.05, e + g * 0.55))
                flat(lod[0], [ax.p3(p, w0, y(p) + 0.015), ax.p3(q, w0, y(q) + 0.015), ax.p3(q, w1, y(q) + 0.015), ax.p3(p, w1, y(p) + 0.015)], YELLOW)  # fmt: skip
        extra += cut(ln, "U403", "Metro Line portal", S1, S1 + 4.0, R, L)

    return portal(
        "U403", "Metro Line portal and MacEwan station", [(47, S0, S1, R, L)], rest
    )
