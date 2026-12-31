"""B282 Edmonton Riverbend Stake Centre (The Church of Jesus Christ of Latter-day Saints), 14325 53 Avenue NW, beside the temple (B281).

Sourced: plan from OSM way 322281777 moved 1.5 m east and north to the 2018 LiDAR; roofs from the LiDAR (main ridge 8.5 m running north to
south, hall 9.1 m across it, four wings 4.9 m); the tapered chapel front, brick, brown shingles, pale panels, glass entrance and the
twin brick fins with a needle (10.7, 9.0 and 15 m) from Street View (June 2025).  Assumed: windows on the south, east and west.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.489772, -113.569487, 670.58


def chapel_front(b):
    """The chapel's north end narrows from 17 m to 14 m; its low gable stands over brick piers and pale panels."""
    r, n0, n1 = 2.0, 19.5, 29.6
    W = lambda n: 8.5 - 1.5 * (n - n0) / (n1 - n0)
    y = lambda t: 8.5 - 0.29 * t
    p3 = lambda t, n, h: (b.xz(r + t, n)[0], h, b.xz(r + t, n)[1])
    c = p3(0, 24, 3)
    for s in (-1, 1):
        a, d = W(n0), W(n1)
        b.m.poly(
            [
                p3(s * a, n0, BASE),
                p3(s * d, n1, BASE),
                p3(s * d, n1, y(d)),
                p3(s * a, n0, y(a)),
            ],
            BRICK,
            c,
        )
        o = 0.6
        A = [
            p3(s * (a + o), n0, y(a + o) + 0.1),
            p3(s * (d + o), n1 + o, y(d + o) + 0.1),
            p3(0, n1 + o, y(0) + 0.1),
            p3(0, n0, y(0) + 0.1),
        ]
        b.m.poly(A, BLACKST, c)
        dn = [(p[0], p[1] - 0.45, p[2]) for p in A]
        b.m.poly(dn, BRONZE, (c[0], 20, c[2]))
        for i, j in ((0, 1), (1, 2)):
            b.m.poly([dn[i], dn[j], A[j], A[i]], BRONZE, c)
    d = W(n1)
    b.m.poly(
        [
            p3(-d, n1, BASE),
            p3(d, n1, BASE),
            p3(d, n1, y(d)),
            p3(0, n1, y(0)),
            p3(-d, n1, y(d)),
        ],
        BRICK,
        c,
    )
    for t in (-3.6, 3.6):  # pale panels between the brick piers
        b.wall((r + t + 1.1, n1), (r + t - 1.1, n1), 0.4, 6.6, CREAM, 0.06)


def build():
    b = Low()
    R, T = BLACKST, dict(trim=BRONZE)
    b.gable(-14.0, 18.0, 3.4, 20.0, 3.9, 8.5, BRICK, R, "v", at=2.0, **T)
    b.gable(-22.0, 26.0, -11.0, 3.5, 2.8, 8.48, BRICK, R, "v", at=2.0, **T)
    b.gable(-14.05, 18.05, -21.0, -10.9, 3.88, 8.46, BRICK, R, "v", at=2.0, **T)
    b.gable(-14.5, 18.5, -8.4, 1.4, 7.4, 9.15, BRICK, R, "u", y0=2.5, **T)
    for u0, u1, v0, v1, h in (
        (-32.4, -13.9, 3.9, 16.6, 4.9),
        (17.9, 35.0, 3.9, 16.6, 4.9),
        (-29.8, -13.9, -23.0, -11.4, 4.85),
        (17.9, 33.4, -23.0, -11.4, 4.85),
    ):
        b.gable(u0, u1, v0, v1, 3.1, h, BRICK, R, "u", **T)
        for a, c in (((u1, v1), (u0, v1)), ((u0, v0), (u1, v0))):
            b.windows(a, c, 0.9, 2.4, 1.5, 3.4, trim=BRONZE, end=1.2, lit=2)
    b.box(-10.0, 13.0, -26.8, -20.9, 3.6, BRICK, R, trim=BRONZE)
    for u in (-9.6, 13.0):
        b.gable(u - 3.4, u + 3.4, -26.9, -20.8, 3.7, 5.1, BRICK, R, "v", **T)
    b.m.mat = "glow"
    b.wall((-2.0, -26.8), (5.5, -26.8), 0.0, 2.7, GLASS, 0.06)
    b.m.mat = None
    chapel_front(b)
    # entrance between the chapel front and the fins
    b.box(-13.0, -6.4, 16.0, 21.4, 3.9, BRICK, R, trim=BRONZE)
    b.m.mat = "glow"
    b.wall((-7.2, 21.4), (-12.2, 21.4), 0.0, 2.8, GLASS, 0.06)
    b.m.mat = None
    b.fins((-7.2, 21.4), (-12.2, 21.4), 0.0, 2.9, 1.25, 0.12, 0.1, WHITE, end=0.05)
    for u, h in ((-13.6, 10.7), (-14.9, 9.0)):  # the twin fins
        b.post(u - 0.3, u + 0.3, 21.6, 23.6, BASE, h, BRICK)
    b.post(-13.65, -13.55, 22.55, 22.65, 10.6, 15.0, WHITEST)
    return site(
        "B282",
        "Edmonton Riverbend Stake Centre",
        LAT0,
        LON0,
        DATUM,
        [("br_b282_riverbend_stake_centre", b.m)],
        68,
        views=[("a", 15.0, 12.0), ("b", 200.0, 35.0)],
    )
