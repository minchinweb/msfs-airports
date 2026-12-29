"""B269 Catholic Pastoral Centre (Archdiocese of Edmonton), 8421 101 Avenue NW.

Sourced: plan traced from the 2018 LiDAR and the 2019 aerial (OSM has no outline), about 1 m; roof levels from the LiDAR: wings 5.5 m, the middle
block 8.3 m and 8.6 m, the north hall 7.4 m; two courtyards.  The north front is from Street View (July 2023): brown brick hall with six tall
windows and a cross, brick entrance beside it, white wings over a grey base, black roof edges.  Assumed: the other faces, made like the wings.
The rest of the hilltop (Newman Theological College, St. Joseph Seminary, Villa Vianney and the houses) is in hilltop.py, under this number.
"""

import hilltop
from lowrise import *

LAT0, LON0, DATUM = 53.540737, -113.457878, 660.62


def build():
    b = Low()
    B, k = CREAM, dict(trim=DARK, trim_h=0.35)
    b.box(-28.3, -16.0, -14.6, 22.5, 5.45, B, TAN, **k)
    b.box(16.2, 28.0, -14.6, 22.5, 5.45, B, TAN, **k)
    b.box(-26.6, 27.8, -27.6, -14.2, 5.5, B, TAN, **k)
    b.box(-16.4, 16.6, 11.4, 22.3, 5.4, B, TAN, **k)
    b.box(-10.0, 9.8, 12.2, 23.4, 7.4, PLANTBRICK, LROOF, **k)
    b.box(-7.4, 7.8, -14.4, 12.6, 8.3, B, TAN, **k)
    b.box(-6.2, 7.0, -27.9, -14.0, 8.6, B, TAN, **k)
    runs = (
        ((-26.6, -27.6), (-6.3, -27.6)),
        ((7.1, -27.6), (27.8, -27.6)),
        ((27.8, -27.6), (27.8, -14.6)),
        ((28.0, -14.2), (28.0, 22.5)),
        ((28.0, 22.5), (16.2, 22.5)),
        ((-17.4, 22.5), (-28.3, 22.5)),
        ((-28.3, 22.5), (-28.3, -14.2)),
        ((-26.6, -14.6), (-26.6, -27.6)),
        ((-16.0, -14.0), (-16.0, 11.2)),
        ((16.2, 11.2), (16.2, -14.0)),
    )
    for p, q in runs:
        b.wall(p, q, BASE, 1.35, SLATE, 0.05)
        b.windows(p, q, 0.2, 1.2, 1.4, 2.8, off=0.1, lit=4)
        b.windows(p, q, 2.8, 4.4, 1.4, 2.8, lit=3)
    for y in (0.7, 3.2):
        b.windows((-6.2, -27.9), (7.0, -27.9), y, y + 1.4, 1.5, 3.0)
    N = 23.4
    b.windows((9.8, N), (-10.0, N), 2.8, 5.5, 1.0, 3.2, trim=WHITE, end=0.8)
    b.windows((9.8, N), (-10.0, N), 0.15, 1.1, 1.1, 3.2, end=0.8)
    b.wall((0.0, N), (-0.2, N), 4.6, 6.8, WHITE, 0.14)
    b.wall((0.6, N), (-0.8, N), 6.0, 6.2, WHITE, 0.17)
    b.box(-17.3, -9.8, 20.0, 24.6, 5.85, PLANTBRICK, LROOF, **k)  # main entrance
    b.m.mat = "glow"
    b.wall((-10.0, 24.6), (-12.1, 24.6), 0.2, 4.9, GLASS, 0.06)
    b.wall((-13.2, 24.6), (-15.9, 24.6), 0.0, 3.8, GLASS, 0.06)
    b.m.mat = None
    b.fins((-10.0, 24.6), (-12.1, 24.6), 0.1, 4.95, 0.65, 0.12, 0.08, WHITE, end=0.05)
    b.fins((-13.2, 24.6), (-15.9, 24.6), 0.0, 3.85, 0.85, 0.12, 0.08, WHITE, end=0.05)
    b.wall(
        (12.6, 22.3), (10.6, 22.3), 0.0, 2.5, SAND, 0.06
    )  # small east door under a flat hood
    b.box(10.2, 13.0, 22.2, 23.3, 2.95, DARK, DARK, y0=2.75)
    b.windows((7.8, -13.8), (7.8, 11.4), 6.0, 7.2, 1.6, 3.4)
    b.windows((-7.4, 11.4), (-7.4, -13.8), 6.0, 7.2, 1.6, 3.4)
    for u, v in ((-20, 5), (-21, -20), (21, 5), (22, 16), (2, 4), (12, -21)):
        b.box(
            u - 0.8,
            u + 0.8,
            v - 0.8,
            v + 0.8,
            6.3 if abs(u) > 8 else 9.0,
            GREY,
            LROOF,
            y0=5,
        )
    return site(
        "B269",
        "Catholic Pastoral Centre",
        LAT0,
        LON0,
        DATUM,
        [("br_b269_pastoral_centre", b.m), *hilltop.parts()],
        60,
        views=[("a", 340.0, 20.0), ("b", 150.0, 35.0), ("c", 230.0, 25.0)],
    )
