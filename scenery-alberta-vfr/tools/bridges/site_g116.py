"""G116 Mayfair Bridge (Emily Murphy Park Road over Groat Road at Hawrelak Park, Alberta 76535-1, 1966): three spans, one deck that
splays from 30 m at the east joint to 62 m at the west, where three roads leave it.

Sourced (docs/edmonton-bridges/reference/G116-hawrelak, HANDOFF-T2.md): spans 14.9 / 30.6 / 13.6 m, 30.2 m wide (Alberta, at the east end);
the outline, joints, islands, path, barrier and lane lines are read off the current Esri aerial (1/16 m grid); deck level from the 2018 LiDAR.
Assumed (flagged): total depth 0.85 m, girder spacing, column count and size.
"""

import sys

from bridgelib import *
import groat
from groat import Deck

CODE, TITLE = "G116", "Emily Murphy Park Road / Groat Road"
MODEL = "br_g116_mayfair"
DATUM = 628.4
F = "G116-hawrelak"
SLAB, DEPTH = (
    0.2,
    0.65,
)  # thin, to keep headroom: the deck is only about 6 m above the road
CORE = [(53.5322, -113.53862), (53.5322, -113.53762)]
# plan points are (s, t) on CORE: metres east of its west end, metres north
WEST = [(2.4, -38.5), (3.0, -26.7), (3.9, -15.4), (4.5, 0.0), (4.1, 4.5), (3.7, 13.4), (3.4, 19.0), (3.2, 24.0)]  # fmt: skip
NORTH = [(8.1, 22.4), (17.5, 20.9), (30.0, 20.4), (63.4, 20.4)]
SOUTH = [(64.4, -9.8), (55.0, -11.9), (45.6, -14.3), (36.3, -17.6), (30.0, -20.5), (23.8, -24.4), (17.5, -28.2), (11.9, -32.0)]  # fmt: skip
OUTLINE = WEST + NORTH + SOUTH
KERB = [
    (3.4, 19.0),
    (8.1, 18.1),
    (14.4, 16.6),
    (23.8, 15.9),
    (63.6, 15.9),
]  # inner edge of the path
ISLANDS = [
    [(4.2, 13.4), (24.7, 10.2), (24.9, 8.7), (12.5, 1.7), (4.6, 4.0)],
    [(30.0, -0.7), (31.9, 0.6), (36.3, 2.1), (42.5, 4.1), (48.7, 5.4), (64.0, 6.5), (64.2, 2.4), (57.5, 2.1), (50.6, 0.0), (46.9, -1.9),
     (42.5, -2.8), (36.2, -2.3), (31.9, -1.6)],
    [(4.2, -15.7), (14.0, -9.1), (26.2, -9.9), (20.0, -13.4), (11.2, -19.7), (3.3, -26.4)],
]  # fmt: skip
DASHES = [
    ((26.7, 2.7), (29.4, 3.7)), ((34.7, 5.7), (37.5, 6.4)), ((42.9, 7.9), (45.7, 8.4)), ((51.7, 9.3), (54.7, 9.6)), ((60.7, 10.2), (63.5, 10.4)),
    ((5.1, 0.0), (7.8, -1.1)), ((20.9, -5.1), (23.6, -5.5)), ((28.6, -6.2), (31.4, -6.4)), ((36.6, -6.7), (39.6, -6.8)), ((44.7, -6.8), (47.6, -6.8)),
    ((53.6, -6.1), (56.6, -6.1)), ((53.1, -2.3), (55.9, -2.1)), ((60.4, -1.5), (63.5, -1.2)), ((60.9, -5.4), (63.5, -4.9)),
    ((44.9, -8.7), (47.7, -8.1)), ((36.4, -11.5), (39.1, -10.6)), ((28.1, -15.1), (30.9, -13.8)), ((19.7, -19.6), (22.5, -18.2)),
    ((12.5, -24.8), (14.9, -23.2)), ((5.1, -10.1), (7.3, -8.4)),
]  # fmt: skip


def _x_at(poly, t):
    """Largest and smallest s of the outline at offset t."""
    xs = []
    for (a, u), (b, v) in zip(poly, poly[1:] + poly[:1]):
        if (u - t) * (v - t) < 0:
            xs.append(a + (b - a) * (t - u) / (v - u))
    return (min(xs), max(xs)) if xs else None


def plate(m, P, pts, h0, h1, sw, side=CONC, under=False):
    """A flat polygon with sides, from h0 to h1 above the deck level."""
    top = 1.0 if not under else -1.0
    for i, j, k in triangulate(pts):
        tri = [P(*pts[q], h1 if not under else h0) for q in (i, j, k)]
        c = tuple(sum(p[q] for p in tri) / 3 for q in range(3))
        m.poly(tri, sw, (c[0], c[1] - top, c[2]))
    if side is None:
        return
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    for a, b in zip(pts, pts[1:] + pts[:1]):
        # a point just inside this edge
        ln = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 or 1.0
        sg = 0.2 if area > 0 else -0.2
        q = ((a[0] + b[0]) / 2 - sg * (b[1] - a[1]) / ln, (a[1] + b[1]) / 2 + sg * (b[0] - a[0]) / ln)  # fmt: skip
        m.poly([P(*a, h0), P(*b, h0), P(*b, h1), P(*a, h1)], side, P(*q, (h0 + h1) / 2))


def strip(line, w):
    """A polyline widened by w to its left, as a polygon."""
    off = []
    for i, (a, b) in enumerate(line):
        p, q = line[max(0, i - 1)], line[min(len(line) - 1, i + 1)]
        ln = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        off.append((a - w * (q[1] - p[1]) / ln, b + w * (q[0] - p[0]) / ln))
    return line + off[::-1]


def build():
    fr = Frame(53.5322, -113.53812)
    ax = fr.axis(CORE)
    y = lambda s: 635.27 + 0.0038 * s - DATUM
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, 4.1, 63.9)
    P = lambda s, t, h: ax.p3(s, t, y(s) + h)
    plate(m, P, OUTLINE, -SLAB, 0.0, ASPHALT)
    plate(m, P, OUTLINE, -SLAB, 0.0, CONCD, side=None, under=True)
    for isl in ISLANDS:
        plate(m, P, isl, 0.0, 0.18, CONC)
    # path behind its barrier, and the parapets just inside the deck edges
    n_edge = [(3.2, 23.95)] + [(s, t - 0.05) for s, t in NORTH]
    plate(m, P, [(s, t + 0.35) for s, t in KERB][::-1] + [(s, t - 0.35) for s, t in n_edge], 0.0, 0.15, CONC)  # fmt: skip
    plate(m, P, strip(KERB, 0.35), 0.0, 0.85, CONC)
    plate(m, P, strip(n_edge, -0.35), 0.0, 1.0, CONC)
    plate(m, P, strip([(2.5, -38.4)] + [(s, t + 0.06) for s, t in SOUTH[::-1]], 0.45), 0.0, 0.9, CONC)  # fmt: skip
    for edge, h in ((n_edge, 1.0), ([(2.6, -38.2)] + [(s, t + 0.28) for s, t in SOUTH[::-1]], 0.9)):  # fmt: skip
        if h == 1.0:
            edge = [(s, t - 0.17) for s, t in edge]
        for a, b in zip(edge, edge[1:]):
            beam(m, P(*a, h + 0.35), P(*b, h + 0.35), 0.1, 0.1, RAILSTEEL)
            k = max(1, round(math.dist(a, b) / 3.0))
            for i in range(k):
                q = [a[j] + (b[j] - a[j]) * i / k for j in (0, 1)]
                beam(m, P(*q, h), P(*q, h + 0.32), 0.1, 0.1, RAILSTEEL)
    for a, b in DASHES:
        plate(m, P, strip([a, b], 0.15), 0.0, 0.02, WHITE, side=None)
    # girders run east-west at 2.6 m from joint to joint, or to the curved south edge
    t = -36.0
    while t < 20.2:
        x = _x_at(OUTLINE, t)
        a, b = x[0] + 0.3, x[1] - 0.3
        if b - a > 4:
            for q0, q1 in ((a, b),):
                beam_h = -SLAB - DEPTH / 2 - 0.01
                beam(m, P(q0, t, beam_h), P(q1, t, beam_h), DEPTH, 0.5, CONC)
        t += 2.6
    # piers: a cap on round columns, across the deck at 14.9 and 44.5... m from the west joint
    for s, lo in ((18.9, -26.5), (49.5, -12.4)):
        cols = [lo + i * (18.8 - lo) / 7 for i in range(8)]
        d.bent(s, cols, 0.42, SLAB, DEPTH, cap=(0.5, 0.7), over=0.8)
    # abutments
    for pts in (WEST, [(64.4, -9.8), (63.4, 20.4)]):
        for a, b in zip(pts, pts[1:]):
            sg = -1.6 if pts is WEST else 1.6
            quad = [a, b, (b[0] + sg, b[1]), (a[0] + sg, a[1])]
            base = min(v for v in (d.ground(*p) for p in quad) if v is not None) - 1.0
            top = [P(*p, -SLAB - 0.01) for p in quad]
            c = tuple(sum(p[i] for p in top) / 4 for i in range(3))
            c = (c[0], (c[1] + base) / 2, c[2])
            for i in range(4):
                u, v = top[i], top[(i + 1) % 4]
                m.poly([(u[0], base, u[2]), (v[0], base, v[2]), v, u], CONCD, c)
            m.poly(top, CONCD, c)
    # short road and path ends that settle into the ground at the joints
    for a, b, da, db, sw, h in (
        ((3.4, 18.8), (3.7, 13.6), (-9.5, 7.5), (-9.0, 6.0), ASPHALT, 0.0),
        ((3.2, 23.6), (3.4, 19.3), (-8.0, 5.0), (-9.0, 6.5), CONC, 0.12),
        ((4.1, 4.3), (3.9, -4.0), (-9.0, 7.0), (-10.0, 1.0), ASPHALT, 0.0),
        ((3.9, -4.0), (3.9, -15.4), (-10.0, -7.0), (-8.0, -9.0), ASPHALT, 0.0),
        ((3.0, -26.8), (2.4, -38.0), (-8.0, -8.0), (-7.0, -9.0), ASPHALT, 0.0),
        ((63.6, 15.7), (63.9, 6.6), (12.0, 0.9), (12.0, 0.9), ASPHALT, 0.0),
        ((63.9, 6.4), (64.1, 2.5), (12.0, 0.9), (12.0, 0.9), CONC, 0.15),
        ((64.1, 2.3), (64.4, -9.6), (12.0, 1.4), (12.0, 1.4), ASPHALT, 0.0),
        ((63.4, 20.2), (63.6, 16.2), (12.0, 0.9), (12.0, 0.9), CONC, 0.12),
    ):
        far = [(b[0] + db[0], b[1] + db[1]), (a[0] + da[0], a[1] + da[1])]
        q = [P(*a, h), P(*b, h), P(*far[0], h - 0.9), P(*far[1], h - 0.9)]
        c = tuple(sum(p[i] for p in q) / 4 for i in range(3))
        m.poly(q, sw, (c[0], c[1] - 5.0, c[2]))
    for s, t, dx, dz in ((49.6, 3.2, 0, 1), (49.6, 3.2, 0, -1), (19.0, -11.5, 0.6, -0.8), (19.0, -11.5, -0.2, 1), (48.4, 20.1, 0, -1)):  # fmt: skip
        e, yy, n = P(s, t, 0.15)
        lamp(m, e, n, yy, 10.0, 2.4, dx, dz)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
