"""B284 Calgary Royal Oak Stake Centre (The Church of Jesus Christ of Latter-day Saints), 81 Royal Elm Drive NW, beside the temple (B283).

Sourced: plan from OSM way 488345599; roofs from NRCan's 1 m LiDAR (one ridge 8.3 m, eaves 3.3 m, side porches 6.5 m); red brick, brown
shingles, white pediment over the arched east entrance, white-framed windows, air-conditioner screens and the white steeple (its top,
SPIRE m, scaled) from Street View (May 2026).  OSM names two wards here and calls it a meetinghouse; William calls it the Royal Oak
stake centre.  Assumed: the west side copies the east, and the north and south walls.
"""

from lowrise import *

LAT0, LON0, DATUM = 51.140878, -114.231851, 1256.89
SPIRE = 19.6
RU = 0.4  # the ridge


def porch(b, s):
    """Pedimented porch on the east (s 1) or west (-1) side: brick piers, a white gable with an arch, glass behind it."""
    f = 18.0 * s
    v0, v1, vm = -14.0, 0.4, -6.8
    u0, u1 = sorted((14.6 * s, f))
    q = sorted((8.0 * s, 14.7 * s))
    b.gable(q[0], q[1], v0, v1, 3.6, 6.5, BRICK, BLACKST, "u")
    b.gable(u0, u1, v0, v1, 3.6, 6.5, WHITE, BLACKST, "u", y0=3.0)
    for v in (v0 + 0.8, vm - 3.3, vm + 3.3, v1 - 0.8):
        a = sorted((f - 1.5 * s, f - 0.05 * s))
        b.post(a[0], a[1], v - 0.75, v + 0.75, BASE, 3.1, BRICK)
    P = (lambda v: (f, v)) if s > 0 else (lambda v: (f, 2 * vm - v))
    # the arch, a dark half-round in the white gable
    n, r = 8, 2.5
    A = [
        (vm + r * math.cos(math.pi * i / n), 3.0 + r * 0.85 * math.sin(math.pi * i / n))
        for i in range(n + 1)
    ]
    pts = [(b.xz(f + 0.07 * s, v)[0], y, b.xz(f + 0.07 * s, v)[1]) for v, y in A]
    b.m.mat = "glow"
    b.m.poly(pts, GLASS, (b.xz(f - s, vm)[0], 3.5, b.xz(f - s, vm)[1]))
    a, c = (14.7 * s, vm - 2.4), (14.7 * s, vm + 2.4)
    b.wall(*((a, c) if s > 0 else (c, a)), 0.0, 2.8, GLASS, 0.06)
    b.m.mat = None


def build():
    b = Low()
    T = dict(trim=WHITE)
    b.gable(-14.0, 14.4, -26.6, 29.0, 3.3, 8.3, BRICK, BLACKST, "v", at=RU, **T)
    b.gable(-6.3, 6.8, -29.4, -26.5, 5.9, 8.28, BRICK, BLACKST, "v", at=RU, **T)
    for s in (-1, 1):
        porch(b, s)
        u = 14.4 if s > 0 else -14.0
        for v in (22.0, -22.6):  # small gables over the end bays
            q = sorted((u - 3.6 * s, u + 0.35 * s))
            b.gable(q[0], q[1], v - 2.7, v + 2.7, 3.2, 4.7, BRICK, BLACKST, "u", **T)
            a, c = (u + 0.35 * s, v - 0.6), (u + 0.35 * s, v + 0.6)
            b.wall(*((a, c) if s > 0 else (c, a)), 0.0, 2.3, WHITE, 0.06)
        for v0, v1 in ((2.0, 18.6), (-19.4, -15.0)):
            a, c = (u, v0), (u, v1)
            b.windows(
                *((a, c) if s > 0 else (c, a)),
                0.8,
                2.3,
                1.9,
                4.2,
                trim=WHITE,
                end=0.5,
                lit=2
            )
        for v0, v1 in (
            (9.4, 17.4),
            (-20.4, -15.0),
        ):  # screens round the air conditioners
            q = sorted((u + 0.3 * s, u + 2.6 * s))
            b.box(q[0], q[1], v0, v1, 1.7, WHITE, GREY)
    b.windows((9.0, 29.0), (-8.6, 29.0), 0.8, 2.3, 1.6, 4.6, trim=WHITE, lit=2)
    b.windows((-5.8, -29.4), (6.3, -29.4), 1.0, 4.6, 1.2, 3.2, trim=WHITE, lit=1)
    # steeple: white base, lantern with dark louvres, eight-sided spire
    su, sv = -0.4, -27.6
    b.m.mat = "glow_wash"
    b.box(
        su - 1.35, su + 1.35, sv - 1.35, sv + 1.35, 10.5, WHITE, WHITE, 7.0, trim=WHITE
    )
    b.box(
        su - 0.95, su + 0.95, sv - 0.95, sv + 0.95, 13.0, WHITE, WHITE, 10.4, trim=WHITE
    )
    x, z = b.xz(su, sv)
    cyl(b.m, x, z, 0.85, 0.05, 13.0, SPIRE, WHITE, 8)
    b.m.mat = None
    w = 0.95
    for a, c in (
        ((-w, -w), (w, -w)),
        ((w, -w), (w, w)),
        ((w, w), (-w, w)),
        ((-w, w), (-w, -w)),
    ):
        L = lambda p, q, t: (
            su + p[0] + (q[0] - p[0]) * t,
            sv + p[1] + (q[1] - p[1]) * t,
        )
        b.wall(L(a, c, 0.3), L(a, c, 0.7), 10.9, 12.4, GREY, 0.06)
    return site(
        "B284",
        "Calgary Royal Oak Stake Centre",
        LAT0,
        LON0,
        DATUM,
        [("br_b284_royal_oak_stake_centre", b.m)],
        58,
        views=[("a", 75.0, 10.0), ("b", 235.0, 35.0)],
    )
