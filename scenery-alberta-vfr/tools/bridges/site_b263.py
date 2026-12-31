"""B263 Bonnie Doon ambulance station (EMS Station 28), 8939 83 Street NW.

Sourced: plan from OSM way 322964792 moved 2 m to the 2018 LiDAR; the roof slopes up from 5.2 to 7 m to the east (LiDAR); teal cladding over grey
walls, white garage doors to the north and the sign from Mapillary 293525155778562 (2018).  The low west part's blue-grey siding
over a brown base is from Street View (2025).  Assumed: the south and east faces, and the
height of the low west part, which is under a tree in the LiDAR (3.6 m).
"""

from lowrise import *

LAT0, LON0, DATUM = 53.52410, -113.45765, 665.51


def build():
    b = Low()
    m = b.m
    u0, u1, v0, v1, lo, hi = 2.5, 25.9, 23.5, 37.0, 5.1, 7.2
    b.block(
        [
            (-8.0, 34.5),
            (-6.1, 18.3),
            (10.1, 20.2),
            (9.7, 23.6),
            (2.6, 23.6),
            (2.6, 35.6),
        ],
        3.6,
        BRONZE,
        CONCD,
        trim=SLATE,
        trim_h=2.7,
    )
    R = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    y = lambda u: lo + (hi - lo) * (u - u0) / (u1 - u0)
    for p, q in zip(R, R[1:] + R[:1]):
        b.wall(p, q, BASE, 3.4, DGREY)
        p, q = (
            (
                u0 - 0.12 if k[0] == u0 else u1 + 0.12,
                v0 - 0.12 if k[1] == v0 else v1 + 0.12,
            )
            for k in (p, q)
        )
        b.wall(p, q, 3.4, 5.0, EMSTEAL, 0.0, ya=(y(p[0]), y(q[0])))
    R = [
        (u0 - 0.12, v0 - 0.12),
        (u1 + 0.12, v0 - 0.12),
        (u1 + 0.12, v1 + 0.12),
        (u0 - 0.12, v1 + 0.12),
    ]
    P = [b.xz(*p) for p in R]
    m.poly(
        [(x, y(r[0]), z) for (x, z), r in zip(P, R)],
        LROOF,
        (P[0][0] + 8, 0, P[0][1] + 5),
    )
    for i in range(4):  # garage doors
        u = 24.6 - i * 4.6
        b.wall((u, v1), (u - 3.7, v1), 0.0, 3.1, WHITE, 0.06)
        b.wall((u - 0.3, v1), (u - 3.4, v1), 1.6, 2.1, GLASS, 0.1)
    b.wall((6.6, v1), (3.2, v1), 3.6, 4.5, WHITE, 0.2)
    b.windows((-6.1, 18.3), (10.1, 20.2), 1.0, 2.1, 1.8, 3.6, off=0.14, lit=2)
    b.windows((-8.0, 34.5), (-6.1, 18.3), 1.0, 2.1, 1.8, 4.2, off=0.14, lit=2)
    b.windows((u1, v0), (u1, v1), 1.0, 2.4, 1.6, 4.0, lit=2)
    return site(
        "B263",
        "Bonnie Doon ambulance station",
        LAT0,
        LON0,
        DATUM,
        [("br_b263_ems_station", m)],
        36,
        views=[("a", 320.0, 16.0), ("b", 140.0, 30.0)],
    )
