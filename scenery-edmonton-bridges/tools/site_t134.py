"""T134 Blackmud Creek LRT bridge, Capital Line South (girders set in May 2026, modelled finished): three girder spans beside the 111 Street
road bridges, with both tracks and a 4.2 m shared-use path on the west side.

Sourced: ends and line, OSM way 1287491493 (116 m); 5 m clear of the road bridge, deck profile within 300 mm of it, pier finish as the
road bridge, path width (City agreement, see docs/edmonton-bridges/lrt.md); road deck level and ground, 2018 LiDAR; twelve girders (news,
May 2026); path on the west (City booklet 2024, page 17).
Assumed: three equal spans of four girders, girder depth 2.0 m, piers, parapets, everything else.
s along route 12 of lrt-tracks.json, t positive = west, from the line between the two tracks.
"""

from lrtlib import *
from lrtlib import _T

CODE, TITLE = "T134", "Blackmud Creek LRT bridge"
DATUM = 656.0
S0, S1 = 3366.0, 3484.0
N = 3
SHIFT = 3.0  # the tracks' centre is this far west of the mapped line here (SPREAD in lrtlib)
EAST, WEST = -5.0, 9.9  # deck edges
PATH = (5.35, 9.55)
GIRDERS = (-3.5, 0.6, 4.7, 8.6)
DEPTH, SLAB = 2.0, 0.3
# 2018 LiDAR ground at the abutments and piers, at the deck's middle
GROUND = profile([(3366, 667.0), (3380, 665.8), (3390, 664.0), (3400, 661.0), (3410, 659.8), (3424, 656.8), (3440, 658.4), (3460, 660.0), (3472, 662.5), (3484, 663.6)])  # fmt: skip


def build():
    base = Frame(53.53, -113.48).axis(_T[12]["points"])
    lat0, lon0 = Frame(53.53, -113.48).ll(*base.en((S0 + S1) / 2, SHIFT))
    fr = Frame(lat0, lon0)
    ln = Line(112, fr, DATUM)
    # the bridge is straight: its own axis between the tracks
    ends = [ln.ax.en(CS(s), ln.gap(CS(s)) / 2) for s in (S0, S1)]
    ax = Axis(ends)
    L = ax.L
    rail = lambda s: ln.Y(CS(S0 + s * (S1 - S0) / L))
    y = lambda s: rail(s) - 0.33
    g = lambda s: GROUND(S0 + s) - DATUM
    m = BMesh()
    piers = [L * i / N for i in range(1, N)]
    ribbon(
        m, ax, 0, L, EAST, WEST, lambda s: y(s) - SLAB, y, CONC, step=10.0, sw_bot=CONCD
    )
    cuts = [0.0, *piers, L]
    for a, b in zip(cuts, cuts[1:]):
        for t in GIRDERS:
            ribbon(m, ax, a + 0.05, b - 0.05, t - 0.55, t + 0.55, lambda s: y(s) - SLAB - 0.35, lambda s: y(s) - SLAB + 0.05, CONCD, step=0)  # fmt: skip
            ribbon(m, ax, a + 0.05, b - 0.05, t - 0.12, t + 0.12, lambda s: y(s) - SLAB - DEPTH + 0.2, lambda s: y(s) - SLAB - 0.3, CONCD, step=0)  # fmt: skip
            ribbon(m, ax, a + 0.05, b - 0.05, t - 0.45, t + 0.45, lambda s: y(s) - SLAB - DEPTH, lambda s: y(s) - SLAB - DEPTH + 0.25, CONCD, step=0)  # fmt: skip
    for tc in (-2.15, 2.15):  # tracks on plinths
        ribbon(m, ax, 0, L, tc - 1.2, tc + 1.2, lambda s: y(s) - 0.02, lambda s: y(s) + 0.15, CONCD, step=20.0, caps=False)  # fmt: skip
        for r in (-0.75, 0.75):
            ribbon(m, ax, 0, L, tc + r - 0.035, tc + r + 0.035, lambda s: y(s) + 0.1, rail, RAILSTEEL, step=20.0, caps=False)  # fmt: skip
    for a, b, h in (
        (EAST, EAST + 0.3, 0.5),
        (4.95, 5.25, 0.8),
        (WEST - 0.3, WEST, 0.35),
    ):  # kerbs, and the barrier by the path
        ribbon(
            m,
            ax,
            0,
            L,
            a,
            b,
            lambda s: y(s) - 0.02,
            lambda s: y(s) + h,
            CONC,
            step=20.0,
        )
    ribbon(
        m,
        ax,
        0,
        L,
        *PATH,
        lambda s: y(s) - 0.02,
        lambda s: y(s) + 0.06,
        GREY,
        step=20.0,
        caps=False
    )
    for t, h in ((EAST + 0.15, 0.5), (5.1, 0.8), (WEST - 0.15, 0.35)):
        railing(m, ax, 0, L, t, lambda s: y(s) + h, h=1.4 - h, post_step=3.0, sw_post=RAILSTEEL, rails=3, step=20.0, post_w=0.08)  # fmt: skip
    for p in piers:  # a cap on three round columns
        top = y(p) - SLAB - DEPTH - 0.05
        ribbon(
            m,
            ax,
            p - 0.9,
            p + 0.9,
            EAST + 0.6,
            WEST - 0.6,
            top - 1.3,
            top,
            CONC,
            step=0,
        )
        for t in (-2.6, 2.45, 7.5):
            e, n = ax.en(p, t)
            cyl(m, e, n, 0.65, 0.65, g(p) - 1.5, top - 1.25, CONC, n=12)
    for s, d in ((0.0, -1), (L, 1)):  # abutments with wing walls into the banks
        a, b = sorted((s, s + d * 1.2))
        ribbon(m, ax, a, b, EAST, WEST, g(s) - 4.0, y(s) - 0.8, CONC, step=0)
        a, b = sorted((s + d * 1.2, s + d * 9.0))
        for t0, t1 in ((EAST, EAST + 0.4), (WEST - 0.4, WEST)):
            ribbon(
                m,
                ax,
                a,
                b,
                t0,
                t1,
                g(s) - 4.0,
                y(s) - (0.8 if t0 < 0 else 0.0),
                CONC,
                step=0,
            )
        a, b = sorted((s + d * 0.02, s + d * 9.0))
        ribbon(m, ax, a, b, 5.2, WEST - 0.45, y(s) - 0.6, y(s) + 0.05, GREY, step=0)
    for i in range(4):  # poles between the tracks, with the wires
        s = 14.0 + i * (L - 28.0) / 3
        beam(m, ax.p3(s, 0, y(s)), ax.p3(s, 0, rail(s) + 7.6), 0.26, 0.26, GREY)
        beam(
            m,
            ax.p3(s, -2.15, rail(s) + 6.7),
            ax.p3(s, 2.15, rail(s) + 6.7),
            0.1,
            0.1,
            GREY,
        )
    for t in (-2.15, 2.15):
        for h in (5.5, 6.7):
            beam(
                m, ax.p3(0, t, rail(0) + h), ax.p3(L, t, rail(L) + h), 0.03, 0.03, LAMP
            )
    # fill behind the abutments, as wide as the deck
    extra = []
    for a, b in ((S0 - 26, S0 - 2.0), (S1 + 2.0, S1 + 26)):
        for p, q in zip(grid(a, b, 6.0), grid(a, b, 6.0)[1:]):
            s = (p + q) / 2
            ring = [
                base.en(u, SHIFT + t)
                for u, t in ((p, EAST), (q, EAST), (q, WEST), (p, WEST))
            ]
            C = Frame(53.53, -113.48)
            extra.append(("flatten", "T134 abutment fill", round(ln.Y(CS(s)) - 0.6 + DATUM, 2), [C.ll(*c) for c in ring]))  # fmt: skip
    return dict(code=CODE, title=TITLE, lat0=lat0, lon0=lon0, alt=DATUM, parts=[("br_t134_blackmud_lrt", m)], frame=fr, axis=ax, terrain_extra=extra)  # fmt: skip
