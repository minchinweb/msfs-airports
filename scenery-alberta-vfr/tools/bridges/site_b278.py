"""B278 Strathearn United Church, 8510 95 Avenue NW.

Sourced: plan from OSM way 322971998; roof levels from the 2018 LiDAR (church ridge 10.1 m and eaves 7.8 m, link 5.6 m, hall 5.2 m, porch 3.5 m);
red brick, white roof edges, the pale pierced screens, cross, blue doors, covered walk on blue legs and the gold spire from Street View (June
2025).  The LiDAR misses the thin spire: its tip, 23 m, is worked out from two pictures that agree within 0.2 m.  Assumed: the north and
east faces.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.532076, -113.458757, 664.19


def screen(b, p, q, y0, y1):
    """Pale pierced screen in front of glass."""
    b.wall(p, q, y0, y1, GLASS, 0.05)
    b.fins(p, q, y0, y1, 0.42, 0.22, 0.16, SAND, end=0.1)
    n = int((y1 - y0) / 1.1)
    for i in range(n + 1):
        y = y0 + (y1 - y0 - 0.12) * i / n
        b.wall(p, q, y, y + 0.12, SAND, 0.14)


def build():
    b = Low()
    B = BRICKD
    b.gable(-16.4, -0.4, -17.1, 14.7, 7.8, 10.0, B, LROOF, "v", at=-7.9, over=0.7)
    b.block(
        [
            (-0.6, 13.9),
            (-0.6, -3.1),
            (4.7, -3.2),
            (4.7, -4.1),
            (10.4, -4.2),
            (17.2, -4.2),
            (17.2, 13.8),
        ],
        5.65,
        B,
        TAN,
        trim=WHITE,
    )
    b.box(17.0, 30.6, -9.8, 13.6, 5.2, B, LROOF, trim=WHITE)
    b.box(16.0, 30.65, 13.4, 18.4, 4.7, B, TAN, trim=WHITE)
    b.box(10.2, 17.3, -15.7, -4.0, 4.8, B, TAN, trim=WHITE)
    b.box(17.1, 30.55, -15.8, -9.6, 4.9, B, TAN, trim=WHITE)
    f = -17.1
    screen(b, (-16.3, f), (-13.0, f), 0.1, 7.7)
    screen(b, (-3.8, f), (-0.5, f), 0.1, 7.7)
    b.wall((-8.5, f), (-8.35, f), 4.1, 7.6, DARK, 0.12)
    b.wall((-9.2, f), (-7.65, f), 6.7, 6.85, DARK, 0.15)
    screen(b, (4.8, -4.1), (7.6, -4.15), 0.1, 5.1)
    b.m.mat = "glow"
    b.wall((7.8, -4.15), (10.1, -4.2), 2.5, 5.1, GLASS, 0.06)
    b.m.mat = None
    b.wall((7.8, -4.15), (10.1, -4.2), 0.0, 2.45, BLUE, 0.06)
    b.windows((-16.4, 14.0), (-16.4, -10.5), 1.6, 6.2, 1.0, 3.6, trim=WHITE)
    for p, q in (
        ((30.6, -9.4), (30.6, 13.2)),
        ((10.2, -15.7), (17.1, -15.7)),
        ((20.0, -15.8), (30.5, -15.8)),
    ):
        b.windows(p, q, 2.4, 3.8, 1.9, 3.4, trim=WHITE, lit=3)
        b.windows(p, q, 0.2, 0.8, 1.0, 3.4, trim=None)
    b.wall((17.5, -15.8), (19.6, -15.8), 0.0, 2.5, BLUE, 0.06)
    b.box(17.2, 19.9, -17.0, -15.7, 2.95, WHITE, WHITE, y0=2.75)
    b.box(-24.8, -16.6, -15.5, -11.1, 3.5, WHITE, LROOF, y0=3.1)  # covered walk
    for u in (-24.2, -20.8, -17.4):
        for v in (-15.0, -11.6):
            for d in (-0.5, 0.5):
                beam(b.m, (u, -0.8, v), (u + d, 3.12, v), 0.16, 0.16, BLUE)
    b.post(-9.2, -7.4, -14.4, -12.6, 9.0, 10.9, WHITE)
    b.pyramid(-8.3, -13.5, 0.62, 10.9, 23.1, SAND)
    return site(
        "B278",
        "Strathearn United Church",
        LAT0,
        LON0,
        DATUM,
        [("br_b278_strathearn_united", b.m)],
        56,
        views=[("a", 200.0, 20.0), ("b", 60.0, 35.0)],
    )
