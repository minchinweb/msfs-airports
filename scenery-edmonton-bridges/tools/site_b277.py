"""B277 Assumption Catholic Church, 9034 95 Avenue NW, its bell tower, and the low building west of it.

Sourced: plans from OSM ways 322971757 and 322971851; roof shape and levels from the 2018 LiDAR (nave ridge 10.7 m, side arms 8.5 m, flat parts
4.9 m); cream front between brick corners, white roof edge, statue, cross, brick sides and green-grey shingles from Street View (2024, 2025).
The bell tower is not in the 2018 LiDAR.  Its place (about 1 m) and height (25.8 m, about 1 m) are worked out from two Street View pictures.
Assumed: the west and north faces, the side windows, the low building's windows.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.532137, -113.46615, 666.30


def tower(b, x, z):
    """Brown bell tower: three steel legs, braced, under two panelled boxes with a white ringed cross on each side."""
    m = b.m
    T = lambda r, turn=0.0: [
        (
            x + r * math.cos(math.radians(a + turn)),
            z + r * math.sin(math.radians(a + turn)),
        )
        for a in (29, 149, 269)
    ]
    legs = T(1.75)
    for i, (px, pz) in enumerate(legs):
        nx, nz = legs[(i + 1) % 3]
        cyl(m, px, pz, 0.19, 0.19, -1.0, 15.5, BRONZE, 8)
        for y in (4.6, 8.2, 11.7):
            beam(m, (px, y, pz), (nx, y, nz), 0.2, 0.25, BRONZE)
    prism(m, T(2.1), 15.4, 18.7, PLANTBRICK)
    prism(m, T(1.8), 18.65, 19.05, DARK)
    prism(m, T(2.1), 19.0, 25.8, PLANTBRICK)
    t = Low()
    t.m, V = m, T(2.1)
    for p, q in zip(V, V[1:] + V[:1]):
        at = lambda s: (p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s)
        t.wall(at(0.47), at(0.53), 20.0, 25.2, WHITE, 0.05)
        t.wall(at(0.2), at(0.8), 23.5, 23.75, WHITE, 0.08)
        L, c = math.dist(p, q), 23.62
        n = ((q[1] - p[1]) / L * 0.11, -(q[0] - p[0]) / L * 0.11)
        P = lambda a, r: (lambda k: (k[0] + n[0], c + r * math.sin(a), k[1] + n[1]))(
            at(0.5 + r * math.cos(a) / L)
        )
        for i in range(12):
            a0, a1 = i * math.pi / 6, (i + 1) * math.pi / 6
            m.poly([P(a0, 0.62), P(a1, 0.62), P(a1, 0.8), P(a0, 0.8)], WHITE, (x, c, z))


def build():
    b = Low()
    B, G = BRICK, DKGREEN
    b.gable(2.0, 15.9, -22.9, 10.8, 5.2, 10.6, B, G, "v", at=9.0)
    b.gable(-8.2, 26.3, -4.6, 6.9, 4.4, 8.4, B, G, "u", at=0.9)
    for u0, u1 in ((-8.2, 2.1), (15.8, 26.3)):
        b.box(u0, u1, 5.4, 11.3, 4.95, B, LROOF, trim=TRIM, trim_h=0.25)
    b.box(1.9, 15.7, 10.7, 14.9, 4.6, B, LROOF, trim=TRIM, trim_h=0.25)
    f = -22.98  # cream front, leaving brick at both corners
    y = lambda u: 5.2 + 5.4 * ((u - 2.0) / 7.0 if u < 9 else (15.9 - u) / 6.9)
    b.m.poly(
        [
            (u, h, f)
            for u, h in (
                (2.9, 0.0),
                (15.0, 0.0),
                (15.0, y(15.0)),
                (9.0, 10.6),
                (2.9, y(2.9)),
            )
        ],
        CREAM,
        (9, 5, 0),
    )
    b.wall((7.4, f), (10.6, f), 0.0, 3.6, B, 0.05)
    b.m.mat = "glow"
    b.wall((7.9, f), (10.1, f), 0.0, 3.1, GLASS, 0.1)
    b.m.mat = None
    b.wall((8.4, f), (9.6, f), 5.7, 7.8, DARK, 0.06)
    b.wall((8.75, f), (9.25, f), 5.9, 7.6, WHITE, 0.11)
    b.post(8.93, 9.07, -23.1, -22.96, 10.6, 12.3, GREY)
    b.wall((8.5, -23.03), (9.5, -23.03), 11.6, 11.75, GREY, 0.1)
    b.windows((15.9, -22.3), (15.9, -5.0), 2.6, 4.4, 1.0, 3.2, trim=CREAM)
    b.windows((2.0, -5.0), (2.0, -22.3), 2.6, 4.4, 1.0, 3.2, trim=CREAM)
    b.windows((-8.2, 5.0), (-8.2, -3.8), 1.4, 3.8, 1.0, 3.0, trim=CREAM)
    b.box(
        16.6, 24.5, -14.6, -8.2, 1.5, CREAM, LROOF
    )  # low walled terrace under the tower
    tower(b, 19.0, -11.6)
    b.box(-36.3, -17.4, -15.6, 3.8, 2.65, B, TAN, trim=WHITE)
    b.box(-31.0, -23.6, -8.7, -1.3, 3.75, B, TAN, y0=2, trim=WHITE, trim_h=0.3)
    b.box(-26.2, -17.6, 5.6, 14.5, 2.1, B, TAN, trim=WHITE, trim_h=0.3)
    b.box(-25.2, -19.3, 3.6, 6.0, 2.0, B, TAN)
    for p, q in (
        ((-36.3, -15.6), (-17.4, -15.6)),
        ((-36.3, 3.8), (-36.3, -15.6)),
        ((-17.4, -15.6), (-17.4, 3.4)),
    ):
        b.windows(p, q, 0.7, 1.9, 1.5, 3.4, lit=2)
    return site(
        "B277",
        "Assumption Catholic Parish",
        LAT0,
        LON0,
        DATUM,
        [("br_b277_assumption_church", b.m)],
        60,
        views=[("a", 160.0, 20.0), ("b", 30.0, 35.0)],
    )
