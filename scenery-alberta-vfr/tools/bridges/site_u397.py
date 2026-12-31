"""U397 Quarters (Chinatown) portal, Valley Line: the trench along the south side of 102 Avenue from 96 Street to 95 Street.

From Street View (2025) and a City photograph (2021), reference/U397-quarters-portal: an open trench with concrete curb walls and a low
golden lattice fence; from the mapped tunnel start (s = 981) a 93 m flat-roofed box, open sided, with four rows of golden lattice on a
concrete base, red columns and roof beams inside and a grey concrete frame at each end; and at the east end, facing 95 Street, a red
Chinese gate with paired columns, a dark sign with gold characters and a two-tier orange tile roof with gold horns.
Positions: 2019 aerial (trench walls) and OSM.  Heights: scaled from the photographs against the 1.1 m fence; assumed to 0.3 m.  The rail
grade in the box (5.8 %) is assumed; the 2018 survey caught the trench half dug.  Route 145 (lrtlib) = track 45 plus the tunnel way.
"""

from lrtlib import *

S0, S1, S2 = 885.0, 981.0, 1074.0
R, L = -4.6, 6.6
BASE, ROOF0, ROOF1 = 0.9, 5.1, 5.9  # above the street


def lattice(m, ax, a, b, t, y, h, pitch=0.62, w=0.05):
    """Diagonal lattice between two stations, both ways, in the vertical plane t."""
    n = max(2, round((b - a) / pitch))
    d = (b - a) / n
    k = max(1, round(h / d * 0.75))  # bars climb one row over k pitches
    for i in range(-k, n):
        for up in (True, False):
            p0, p1 = i / k, (i + k) / k
            u0, u1 = max(0, i), min(n, i + k)
            f = lambda u: (u - i) / k if up else 1 - (u - i) / k
            g = lambda u, o: ax.p3(
                a + u * d, t, y(a + u * d) + min(h, max(0, f(u) * h + o))
            )
            lamina(m, [g(u0, -w), g(u1, -w), g(u1, w), g(u0, w)], MUSTARD)


def build():
    ends = {}

    def rest(lod, lines, extra):
        ln = lines[0]
        ax = ln.ax
        st = profile([(S0, 664.4 - ln.datum), (S1, 664.0 - ln.datum), (S2, 663.5 - ln.datum)])  # street  # fmt: skip
        fl = lambda s: ln.Y(s) - 0.8
        # curb walls and low fence along the open trench
        us = grid(S0, S1, 8.0)
        for m in lod:
            for t, th in ((R, -0.45), (L, 0.45)):
                wall(
                    m,
                    ax,
                    us if m is not lod[2] else [S0, S1],
                    t,
                    fl,
                    lambda s: st(s) + 0.6,
                    th,
                    CONC,
                )
                box = grid(S1, S2, 8.0) if m is not lod[2] else [S1, S2]
                wall(m, ax, box, t, fl, lambda s: st(s) + BASE, th, CONC)
        for t in (R - 0.22, L + 0.22):
            y = lambda s: st(s) + 0.6
            ps = grid(S0, S1, 2.6)
            for i, (a, b) in enumerate(zip(ps, ps[1:])):
                beam(
                    lod[0], ax.p3(a, t, y(a)), ax.p3(a, t, y(a) + 1.2), 0.2, 0.2, YELLOW
                )
                beam(
                    lod[0],
                    ax.p3(a, t, y(a) + 1.2),
                    ax.p3(a, t, y(a) + 1.3),
                    0.27,
                    0.27,
                    YELLOW,
                )
                for h in (0.08, 1.08):
                    beam(
                        lod[0],
                        ax.p3(a, t, y(a) + h),
                        ax.p3(b, t, y(b) + h),
                        0.09,
                        0.07,
                        YELLOW,
                    )
                lattice(
                    lod[0],
                    ax,
                    a + 0.1,
                    b - 0.1,
                    t,
                    lambda s: y(s) + 0.12,
                    0.92,
                    pitch=0.5,
                )
            for m in lod[1:]:
                q = [S0, S1]
                lamina(m, [ax.p3(q[0], t, y(q[0])), ax.p3(q[1], t, y(q[1])), ax.p3(q[1], t, y(q[1]) + 1.1), ax.p3(q[0], t, y(q[0]) + 1.1)], MUSTARD)  # fmt: skip
        # the box: lattice sides, red columns and beams inside, flat roof, concrete end frames
        rows = 4
        rh = (ROOF0 - BASE) / rows
        bays = grid(S1 + 0.9, S2 - 0.9, 4.55)
        for t, sg in ((R - 0.3, 1), (L + 0.3, -1)):
            for a, b in zip(bays, bays[1:]):
                beam(
                    lod[0],
                    ax.p3(a, t, st(a) + BASE),
                    ax.p3(a, t, st(a) + ROOF0),
                    0.16,
                    0.2,
                    YELLOW,
                )
                for r in range(rows + 1):
                    h = BASE + rh * r + (0.12 if r == 0 else -0.12 if r == rows else 0)
                    beam(
                        lod[0],
                        ax.p3(a, t, st(a) + h),
                        ax.p3(b, t, st(b) + h),
                        0.24,
                        0.12,
                        YELLOW,
                    )
                for r in range(rows):
                    lattice(lod[0], ax, a + 0.08, b - 0.08, t, lambda s, r=r: st(s) + BASE + rh * r + 0.12, rh - 0.24, pitch=0.7)  # fmt: skip
            for m in lod[1:]:
                q = bays[::4] if len(bays) % 4 == 1 else bays[::4] + bays[-1:]
                for a, b in zip(q, q[1:]):
                    lamina(m, [ax.p3(a, t, st(a) + BASE), ax.p3(b, t, st(b) + BASE), ax.p3(b, t, st(b) + ROOF0), ax.p3(a, t, st(a) + ROOF0)], MUSTARD)  # fmt: skip
            for s in bays[1:-1]:
                q = t + sg * 0.55
                beam(
                    lod[0],
                    ax.p3(s, q, st(s) + 0.5),
                    ax.p3(s, q, st(s) + ROOF0 - 0.35),
                    0.42,
                    0.42,
                    RED,
                )
        for s in bays[1:-1]:
            beam(
                lod[0],
                ax.p3(s, R, st(s) + ROOF0 - 0.18),
                ax.p3(s, L, st(s) + ROOF0 - 0.18),
                0.34,
                0.3,
                RED,
            )
        for m in lod:
            q = (
                grid(S1 + 0.9, S2 - 0.9, 12.0)
                if m is not lod[2]
                else [S1 + 0.9, S2 - 0.9]
            )
            loft(m, ax, q, lambda k: [(R - 0.5, st(q[k]) + ROOF0), (R - 0.5, st(q[k]) + ROOF1), (L + 0.5, st(q[k]) + ROOF1), (L + 0.5, st(q[k]) + ROOF0), (R - 0.5, st(q[k]) + ROOF0)], [CONC, GREY, CONC, BURGUNDY])  # fmt: skip
        for m in lod[:2]:
            for a, b in ((S1, S1 + 0.9), (S2 - 0.9, S2)):
                y = st(a)
                ribbon(
                    m,
                    ax,
                    a,
                    b,
                    R - 0.62,
                    L + 0.62,
                    y + ROOF0 - 0.75,
                    y + ROOF1 + 0.12,
                    CONC,
                )
                for t0, t1 in ((R - 0.62, R + 0.25), (L - 0.25, L + 0.62)):
                    ribbon(m, ax, a, b, t0, t1, y - 0.3, y + ROOF0 - 0.74, CONC)
        # east end of the trench: the tunnel goes on under 95 Street below a concrete base wall with a lattice fence on it
        y = st(S2)
        for m in lod[:2]:
            ribbon(m, ax, S2 - 0.55, S2 - 0.1, R, L, ln.Y(S2) + 4.9, y + BASE, CONC)
            ribbon(
                m,
                ax,
                S2 - 0.5,
                S2 - 0.3,
                R,
                L,
                ln.Y(S2) - 0.7,
                ln.Y(S2) + 4.89,
                BLACKST,
            )
        q = grid(R + 0.35, L - 0.35, 2.2)
        cx = lambda t, h, s=S2 - 0.32: ax.p3(s, t, y + h)
        for a in q:
            beam(lod[0], cx(a, BASE), cx(a, BASE + 1.25), 0.16, 0.16, YELLOW)
        for h in (BASE + 0.1, BASE + 1.15):
            beam(lod[0], cx(q[0], h), cx(q[-1], h), 0.12, 0.1, YELLOW)
        e0, n0 = ax.en(S2 - 0.32, q[0])
        e1, n1 = ax.en(S2 - 0.32, q[-1])
        lattice(
            lod[0],
            Axis([(e0, n0), (e1, n1)]),
            0.0,
            q[-1] - q[0],
            0.0,
            lambda s: y + BASE + 0.15,
            0.95,
            pitch=0.6,
        )
        gate(lod, ax, S2 + 1.9, (R + L) / 2, y)
        # catenary poles along the fence
        for i in range(3):
            s = S0 + 14 + i * 34
            for m in lod[:2]:
                beam(
                    m,
                    ax.p3(s, R - 0.75, st(s)),
                    ax.p3(s, R - 0.75, st(s) + 8.0),
                    0.26,
                    0.26,
                    GREY,
                )
            beam(
                lod[0],
                ax.p3(s, R - 0.75, ln.Y(s) + 6.4),
                ax.p3(s, ln.gap(s), ln.Y(s) + 6.4),
                0.1,
                0.1,
                GREY,
            )
        for t in (lambda s: 0.0, ln.gap):
            q2 = grid(S0, S2, 16.0)
            for a, b in zip(q2, q2[1:]):
                beam(
                    lod[0],
                    ax.p3(a, t(a), ln.Y(a) + 4.7),
                    ax.p3(b, t(b), ln.Y(b) + 4.7),
                    0.03,
                    0.03,
                    LAMP,
                )

    return portal(
        "U397", "Quarters portal and Chinatown gate", [(145, S0, S2, R, L)], rest
    )


def tiles(lod, P, w0, w1, d0, d1, y0, y1, rows=26):
    """Hipped tile roof: eaves half-size (w0, d0) at y0 up to a ridge (w1, d1) at y1; P(across, along, up) -> point."""
    c = P(0, 0, y0 - 1.0)
    A = [(-w0, -d0), (w0, -d0), (w0, d0), (-w0, d0)]
    B = [(-w1, -d1), (w1, -d1), (w1, d1), (-w1, d1)]
    for m in lod:
        for i in range(4):
            j = (i + 1) % 4
            m.poly([P(*A[i], y0), P(*A[j], y0), P(*B[j], y1), P(*B[i], y1)], ORANGE, c)
        m.poly([P(*p, y0) for p in A], RED, P(0, 0, y0 + 1.0))
        m.poly([P(*p, y1) for p in B], ORANGE, c)
    for sg in (1, -1):  # tile rolls down the two long slopes
        for i in range(rows):
            f = -0.96 + 1.92 * (i + 0.5) / rows
            beam(
                lod[0],
                P(f * w0, sg * d0, y0 + 0.05),
                P(f * w1, sg * d1, y1 + 0.05),
                0.09,
                0.12,
                MUSTARD,
            )
    for (a, b), (e, f) in zip(A, B):  # red hips and gold horns
        beam(lod[0], P(a, b, y0 + 0.06), P(e, f, y1 + 0.06), 0.16, 0.16, RED)
        u, v = math.copysign(1, a), math.copysign(1, b)
        p = [
            P(a, b, y0 + 0.05),
            P(a + u * 0.45, b + v * 0.3, y0 + 0.3),
            P(a + u * 0.7, b + v * 0.5, y0 + 0.95),
        ]
        beam(lod[0], p[0], p[1], 0.2, 0.2, YELLOW)
        beam(lod[0], p[1], p[2], 0.12, 0.12, YELLOW)
    for m in lod[:2]:  # eaves board
        for i in range(4):
            j = (i + 1) % 4
            beam(m, P(*A[i], y0 - 0.12), P(*A[j], y0 - 0.12), 0.22, 0.12, RED)


# the sign, read right to left: strokes of each character in a unit box (x to the right as seen, y up)
GLYPHS = [
    [((0.1, 0.85), (0.9, 0.85)), ((0.05, 0.55), (0.95, 0.55)), ((0.5, 0.85), (0.45, 0.5)), ((0.45, 0.5), (0.08, 0.05)), ((0.5, 0.5), (0.95, 0.05))],
    [((0.05, 0.85), (0.95, 0.85)), ((0.48, 0.85), (0.48, 0.03)), ((0.52, 0.62), (0.8, 0.42))],
    [((0.3, 0.98), (0.4, 0.86)), ((0.1, 0.82), (0.85, 0.82)), ((0.55, 0.95), (0.08, 0.35)), ((0.42, 0.65), (0.85, 0.65)), ((0.32, 0.48), (0.88, 0.48)), ((0.25, 0.32), (0.92, 0.32)), ((0.92, 0.32), (0.82, 0.02)), ((0.15, 0.18), (0.12, 0.04)), ((0.38, 0.18), (0.4, 0.05)), ((0.6, 0.18), (0.64, 0.06))],
    [((0.4, 0.92), (0.08, 0.5)), ((0.6, 0.92), (0.95, 0.5)), ((0.5, 0.5), (0.2, 0.1)), ((0.2, 0.1), (0.82, 0.14)), ((0.66, 0.34), (0.86, 0.02))],
]  # fmt: skip


def gate(lod, ax, s, t, y):
    """The gate, across the tracks at station s; its front faces +s (95 Street)."""
    P = lambda a, d, h: ax.p3(
        s + d, t + a, y + h
    )  # a = to the left of travel, d = towards 95 Street
    W, D = 5.3, 0.75
    for m in lod:
        for a in (-W, W):
            for d in (-D, D):
                e, _, n = P(a, d, 0)
                if m is lod[2]:
                    beam(m, P(a, d, -0.3), P(a, d, 5.3), 0.5, 0.5, RED)
                else:
                    cyl(m, e, n, 0.3, 0.27, y - 0.3, y + 5.3, RED, n=12)
                    cyl(m, e, n, 0.42, 0.36, y - 0.3, y + 0.35, RED, n=12)
    for m in lod[:2]:
        ribbon(m, Axis([(P(-W - 0.8, 0, 0)[0], P(-W - 0.8, 0, 0)[2]), (P(W + 0.8, 0, 0)[0], P(W + 0.8, 0, 0)[2])]), 0.0, 2 * W + 1.6, -1.5, 1.5, y - 0.6, y + 0.18, CONC)  # plinth  # fmt: skip
        for d in (-D, D):
            beam(m, P(-W - 0.5, d, 5.0), P(W + 0.5, d, 5.0), 0.6, 0.3, RED)
            beam(m, P(-W, d, 3.95), P(W, d, 3.95), 0.14, 0.16, RED)
            beam(m, P(-W, d, 4.55), P(W, d, 4.55), 0.1, 0.12, RED)
        for a in (-W, W):
            beam(m, P(a, -D, 5.0), P(a, D, 5.0), 0.6, 0.3, RED)
    n = 22  # fretwork of the frieze
    for d in (-D, D):
        for i in range(n + 1):
            a = -W + 2 * W * i / n
            beam(lod[0], P(a, d, 4.0), P(a, d, 4.52), 0.07, 0.07, RED)
            if i < n:
                b = a + 2 * W / n
                lamina(
                    lod[0],
                    [P(a, d, 4.2), P(b, d, 4.2), P(b, d, 4.3), P(a, d, 4.3)],
                    RED,
                )
    # lower roof, upper storey, upper roof
    tiles(lod, P, W + 1.2, W - 0.6, D + 1.25, 0.55, 5.45, 6.2)
    for m in lod[:2]:
        pts = [
            P(a, d, 0)
            for a, d in (
                (-W + 0.9, -0.55),
                (W - 0.9, -0.55),
                (W - 0.9, 0.55),
                (-W + 0.9, 0.55),
            )
        ]
        prism(m, [(p[0], p[2]) for p in pts], y + 5.7, y + 6.75, RED)
    tiles(lod, P, W + 0.2, W - 1.2, D + 0.95, 0.12, 6.75, 7.85)
    for m in lod[:2]:
        beam(m, P(-W + 1.1, 0, 7.98), P(W - 1.1, 0, 7.98), 0.32, 0.26, RED)
    # sign on the front, over the lower roof
    for m in lod[:2]:
        beam(m, P(-2.55, D + 1.3, 5.95), P(2.55, D + 1.3, 5.95), 1.5, 0.14, YELLOW)
        beam(m, P(-2.38, D + 1.35, 5.95), P(2.38, D + 1.35, 5.95), 1.2, 0.16, NAVY)
    for k, g in enumerate(GLYPHS):
        # seen from 95 Street the viewer's right is the tracks' left; the first character is at the right
        c = 1.72 - k * 1.15
        for (x0, y0), (x1, y1) in g:
            q = lambda x, v: P(c + (x - 0.5) * 0.86, D + 1.45, 5.52 + v * 0.86)
            beam(lod[0], q(x0, y0), q(x1, y1), 0.085, 0.04, YELLOW)
    # hanging lantern and diamond
    e, _, n = P(1.0, D, 0)
    frustum(
        lod[0], circle(e, n, 0.2, 10), circle(e, n, 0.42, 10), y + 2.75, y + 3.05, RED
    )
    frustum(
        lod[0], circle(e, n, 0.42, 10), circle(e, n, 0.2, 10), y + 3.05, y + 3.35, RED
    )
    beam(lod[0], P(1.0, D, 3.35), P(1.0, D, 3.95), 0.03, 0.03, YELLOW)
    lamina(
        lod[0],
        [P(-1.9, D, 3.9), P(-1.45, D, 3.45), P(-1.9, D, 3.0), P(-2.35, D, 3.45)],
        RED,
    )
