"""B265 Idylwylde library branch (8310 88 Avenue NW) and the Bonnie Doon Health Centre joined to it (8314).

Sourced: plans from OSM ways 323065257 and 538858489 and the roof levels from the 2018 LiDAR (library 4.2 and 3.4 m, health centre 3.6 and
6.2 m); tan brick, the long glass wall on 83 Street, deep white roof edges, and the health centre's red panels, white posts and one green
panel from Street View (2023 and 2024).  Assumed: the north faces and the exact bay widths.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.52410, -113.45765, 666.15


def panels(b, p, q, rows, pitch):
    """White-posted wall of coloured bands: rows of (y0, y1, colour)."""
    for y0, y1, sw in rows:
        b.wall(p, q, y0, y1, sw, 0.05)
        b.wall(p, q, y1, y1 + 0.12, WHITE, 0.1)
    b.fins(p, q, -0.5, rows[-1][1] + 0.1, pitch, 0.22, 0.28, WHITE, end=0.2)


def build():
    b = Low()
    main = [
        (47.9, -18.9),
        (58.1, -13.1),
        (59.0, -14.8),
        (60.8, -13.8),
        (63.1, -17.9),
        (68.5, -14.9),
        (84.5, -43.3),
        (67.0, -53.2),
        (54.2, -29.3),
    ]
    b.block(main, 4.2, SAND, LROOF, trim=WHITE, trim_h=0.6)
    b.block(
        [(35.6, -28.6), (49.3, -20.9), (54.4, -29.4), (45.4, -34.8), (36.0, -34.2)],
        3.4,
        SAND,
        LROOF,
        trim=WHITE,
        trim_h=0.5,
    )
    P = lambda t: (84.5 - 16.0 * t, -43.3 + 28.4 * t)  # along 83 Street, south to north
    b.m.mat = "glow"
    b.wall(P(0.36), P(0.95), 0.5, 3.5, GLASS, 0.06)
    b.m.mat = None
    b.fins(P(0.36), P(0.95), 0.4, 3.55, 2.4, 0.14, 0.1, WHITE, end=0.1)
    b.wall(P(0.36), P(0.95), 1.5, 1.6, WHITE, 0.12)
    b.wall(P(0.36), P(0.95), 2.5, 2.6, WHITE, 0.12)
    b.wall((58.1, -13.1), (53.0, -16.0), 0.4, 3.0, GLASS, 0.06)
    b.windows((49.3, -20.9), (35.6, -28.6), 0.9, 2.4, 1.6, 3.4)
    b.box(15.5, 34.2, -51.7, -38.7, 3.6, SAND, LROOF, trim=WHITE)
    b.box(33.6, 52.9, -51.5, -38.5, 6.2, SAND, LROOF, trim=WHITE)
    low = ((0.1, 1.1, RED), (1.25, 2.9, RED))
    high = ((0.1, 0.8, RED), (0.95, 2.1, GLASS), (2.25, 3.7, RED), (3.85, 5.6, GLASS))
    panels(b, (15.5, -51.7), (33.2, -51.7), low, 3.5)
    b.windows((15.5, -51.7), (33.2, -51.7), 1.3, 2.85, 0.6, 3.5, off=0.09, end=0.2)
    panels(b, (36.6, -51.5), (49.3, -51.5), high, 3.15)
    b.wall(
        (36.9, -51.5), (39.5, -51.5), 2.3, 3.65, SEAGREEN, 0.09
    )  # the odd green panel
    b.m.mat = "glow"
    b.wall((49.5, -51.5), (52.7, -51.5), 0.3, 4.4, GLASS, 0.06)
    b.m.mat = None
    b.wall((49.5, -51.5), (52.7, -51.5), 4.45, 5.7, WHITE, 0.1)
    b.wall((33.7, -51.5), (36.4, -51.5), 3.4, 5.6, RED, 0.06)
    b.wall((33.7, -51.5), (35.6, -51.5), 0.0, 2.8, WHITE, 0.06)
    b.wall((35.7, -51.5), (36.4, -51.5), 0.0, 2.6, DARK, 0.06)
    panels(b, (34.0, -38.7), (15.5, -38.7), low, 3.5)
    for y in (0.9, 3.7):
        b.windows((52.9, -38.5), (34.6, -38.5), y, y + 1.6, 1.8, 3.2)
    b.box(31.5, 34.6, -46.5, -43.0, 5.0, GREY, LROOF, y0=3.0)
    b.box(47.0, 51.0, -37.6, -35.6, 1.8, GREY, GREY)
    return site(
        "B265",
        "Idylwylde library and Bonnie Doon Health Centre",
        LAT0,
        LON0,
        DATUM,
        [("br_b265_library", b.m)],
        70,
        views=[("a", 200.0, 20.0), ("b", 60.0, 30.0)],
    )
