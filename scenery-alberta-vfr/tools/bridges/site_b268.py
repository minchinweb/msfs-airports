"""B268 McNally High School, 8440 105 Avenue NW (1964).

Sourced: plan from OSM way 324803232 moved 1.6 m to the 2018 LiDAR; roof levels from the LiDAR (gyms 8.2 and 8.4 m, classrooms 6.8 m, the rest
4 m); courtyard from the 2019 aerial; exposed-aggregate concrete, deep fins between dark windows, a plain band above, a dark roof edge and the
covered walk to the front door from two photographs (Wikimedia Commons "McNally High School Main Entrance", 2006, and the school's site).
Assumed: which walls have fins and which are plain, and the fin spacing (1.8 m).
"""

from lowrise import *

LAT0, LON0, DATUM = 53.548547, -113.459032, 659.89


def build():
    b = Low()
    A, k = AGGREGATE, dict(trim=DARK, trim_h=0.3)
    # one-storey parts
    b.box(-38.2, -8.0, -35.0, 35.3, 4.0, A, LROOF, **k)
    b.box(-55.5, -38.0, -35.2, 14.0, 3.95, A, LROOF, **k)
    b.box(-37.0, 18.2, 35.1, 63.1, 4.05, A, LROOF, **k)
    b.box(-32.6, -14.8, -47.7, -34.8, 3.9, A, LROOF, **k)
    # gyms
    b.box(-60.0, -30.5, -27.5, 8.0, 8.1, A, LROOF, **k)
    b.box(-58.6, -36.5, 20.4, 64.9, 8.35, A, LROOF, **k)
    # two-storey classrooms round a courtyard
    H, x0, x1, z0, z1 = 6.8, -8.4, 71.9, -34.3, 15.1
    c = (43.5, 54.0, -22.5, -1.0)
    for i, q in enumerate(
        (
            (x0, 38.5, z0, z1),
            (54.0, x1, z0, z1),
            (38.5, 43.5, -25.4, 6.2),
            (43.4, 54.1, -1.0, 6.2),
            (43.4, 54.1, -25.4, -22.5),
            (45.8, 54.1, 6.1, z1),
            (45.8, 54.1, z0, -25.3),
            (71.8, 77.3, -21.0, 1.9),
        )
    ):
        b.box(
            *q, H + 0.012 * i, A, LROOF
        )  # stepped, so the overlapping roofs never share a level
    edge = [
        ((x0, z0), (38.5, z0)),
        ((45.8, z0), (x1, z0)),
        ((x1, z0), (x1, -21.0)),
        ((77.3, -21.0), (77.3, 1.9)),
        ((x1, 1.9), (x1, z1)),
        ((x1, z1), (45.8, z1)),
        ((38.5, z1), (x0, z1)),
        ((x1, -21.0), (77.3, -21.0)),
        ((77.3, 1.9), (x1, 1.9)),
    ]
    for p, q in edge:
        b.wall(p, q, H - 0.3, H + 0.04, DARK, 0.62)
        b.wall(
            p, q, 5.4, H - 0.3, A, 0.6
        )  # the plain band stands out as far as the fins
        L = math.dist(p, q)
        n = ((q[1] - p[1]) / L * 0.62, -(q[0] - p[0]) / L * 0.62)
        P = [
            b.xz(*k)
            for k in (p, q, (q[0] + n[0], q[1] + n[1]), (p[0] + n[0], p[1] + n[1]))
        ]
        for y, cy, sw in ((H + 0.04, 0, DARK), (5.4, 9, A)):  # its top and underside
            b.m.poly([(x, y, z) for x, z in P], sw, (P[0][0], cy, P[0][1]))
        for e in (p, q):  # its ends
            o = (e[0] + n[0], e[1] + n[1])
            mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            (x0_, z0_), (x1_, z1_), (cx, cz) = b.xz(*e), b.xz(*o), b.xz(*mid)
            b.m.poly(
                [
                    (x0_, 5.4, z0_),
                    (x1_, 5.4, z1_),
                    (x1_, H + 0.04, z1_),
                    (x0_, H + 0.04, z0_),
                ],
                A,
                (cx, 6, cz),
            )
        for y0, y1 in ((0.5, 2.6), (3.6, 5.4)):
            b.wall(p, q, y0, y1, GLASS, 0.05)
        b.fins(p, q, 0.2, 5.4, 1.8, 0.55, 0.25, A)
        b.wall(p, q, 2.6, 3.6, A, 0.3)
    for p, q in (((18.2, 35.1), (18.2, 63.1)), ((-32.6, -47.7), (-14.8, -47.7))):
        b.wall(p, q, 0.6, 3.0, GLASS, 0.05)
        b.fins(p, q, 0.2, 3.3, 1.8, 0.5, 0.25, A)
    # covered walks to the front doors, on square concrete columns
    for u0, u1 in ((-14.0, -8.5), (-38.2, -33.4)):
        b.box(u0, u1, -47.8, -35.0, 3.9, A, LROOF, y0=2.9, **k)
        P = [b.xz(*p) for p in ((u0, -47.8), (u1, -47.8), (u1, -35.0), (u0, -35.0))]
        b.m.poly([(x, 2.9, z) for x, z in P], CONCD, (P[0][0] + 2, 5, P[0][1] + 4))
        for v in (-47.3, -43.4, -39.5):
            b.post(u1 - 0.9, u1 - 0.2, v, v + 0.7, -1, 2.95, A)
        b.wall((u0 + 0.4, -35.0), (u1 - 0.4, -35.0), 0.0, 2.7, TEAL, 0.08)
    for u0, u1, v0, v1 in ((36, 40, -5, -2), (-24, -20, 18, 22), (4, 7, 0, 2)):
        b.box(u0, u1, v0, v1, H + 0.9 if u0 > -8 else 5.8, GREY, LROOF, y0=3.5)
    return site(
        "B268",
        "McNally High School",
        LAT0,
        LON0,
        DATUM,
        [("br_b268_mcnally_school", b.m)],
        130,
        views=[("a", 160.0, 20.0), ("b", 20.0, 35.0)],
    )
