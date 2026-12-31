"""U398 Tawatina portal, Valley Line: the tunnel mouth in the north bank, 43 m from the R310 abutment.

Concrete walls each side and a head wall in the hillside (Street View, 2025).  Heights: 2018 LiDAR for the bank (taken while the site was
a level work pad at 639.4 m); the rail is carried from R310's model (631.8 m) at 4 % up into the tunnel.  R310's own rail level is an
assumption, so the depth of this trench is too.
"""

from lrtlib import *

S0, S1 = 0.0, 40.0
END = 42.9  # the R310 abutment


def build():
    def rest(lod, lines, extra):
        ln = lines[0]
        ax = ln.ax
        L = lambda s: ln.gap(s) + 3.0
        top = profile(
            [
                (s, y - ln.datum)
                for s, y in (
                    (0, 646.0),
                    (8, 643.5),
                    (18, 640.6),
                    (30, 640.4),
                    (40, 636.6),
                )
            ]
        )
        for m in lod:
            us = grid(S0, S1, 5.0) if m is not lod[2] else [0.0, 18.0, 40.0]
            wall(m, ax, us, -3.0, lambda s: ln.Y(s) - 1.2, top, -0.6, CONCD)
            wall(m, ax, us, L, lambda s: ln.Y(s) - 1.2, top, 0.6, CONCD)
            mouth(
                m,
                ax,
                S0,
                -1,
                -3.0,
                L(0),
                ln.Y(0),
                647.0 - ln.datum,
                CONCD,
                lid=7.0,
                lid_sw=GRASS,
            )
        for t in (-3.3, ln.gap(20) + 3.3):
            pipe_rail(lod[0], ax, 2.0, 32.0, t, lambda s: top(s))
        extra += cut(ln, "U398", "Tawatina portal", -4.0, 0.0, -3.0, L)
        # the sim's ground covered the last 20 m of the R310 deck (in the sim, 2026-12-29)
        ring = [ax.en(s, t) for s, t in ((S1, -5.5), (END + 24.0, -5.5), (END + 24.0, L(S1) + 2.5), (S1, L(S1) + 2.5))]  # fmt: skip
        if (
            sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ring, ring[1:] + ring[:1]))
            < 0
        ):
            ring.reverse()
        extra.append(("flatten", "U398 R310 deck end", 629.8, [ln.fr.ll(*p) for p in ring]))  # fmt: skip

    return portal("U398", "Tawatina portal", [(43, S0, END, -3.0, lambda s: 9.2)], rest)
