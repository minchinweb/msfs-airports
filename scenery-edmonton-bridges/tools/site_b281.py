"""B281 Edmonton Alberta Temple (The Church of Jesus Christ of Latter-day Saints), 14335 53 Avenue NW, by Whitemud Drive.

Sourced: plan from OSM way 322281584 and the aerial; roof levels from the 2018 LiDAR (centre roof 6.8 m, side roofs 5.5 m behind a 6.2 m
parapet, east porch 4.0 m, foot of the tower 9.0 m); the tower's steps above that, its place and the angel's height (21.7 m, the 71 ft of
Wikipedia's infobox) scaled from Street View (July 2025).  Grey granite, tall windows in threes, circles over them, gilded angel.
Assumed: the north, south and east window rows, and the night lighting.
"""

from lowrise import *
from templestatue import angel

LAT0, LON0, DATUM = 53.489633, -113.570407, 670.93
SU, SV = -3.1, 7.3  # the tower's centre


def build():
    b = Low()
    S, k = GREY, dict(trim=CONC, trim_h=0.55)
    b.box(-15.0, 9.0, -18.6, 5.2, 6.2, S, BLACKST, **k)  # south body
    b.box(-14.8, 9.0, 9.8, 22.3, 6.15, S, BLACKST, **k)  # north body
    b.box(-14.2, 8.4, 5.1, 9.9, 5.6, S, BLACKST, **k)  # the narrow part between them
    b.box(-8.6, 2.3, -22.6, 23.4, 7.05, S, BLACKST, **k)  # centre, end to end
    b.box(8.9, 15.3, 4.1, 12.0, 4.0, S, BLACKST, **k)  # east porch
    b.box(-14.9, 8.7, -23.3, -18.5, 1.6, S, BLACKST)  # terrace wall at the south end
    b.m.mat = "glow_wash"
    for half_u, half_v, y0, y1 in (
        (5.3, 4.4, 6.5, 9.0),
        (3.0, 2.6, 8.9, 10.7),
        (1.3, 1.3, 10.6, 13.2),
        (0.95, 0.95, 13.1, 13.9),
        (0.72, 0.72, 13.8, 18.0),
    ):
        b.box(
            SU - half_u,
            SU + half_u,
            SV - half_v,
            SV + half_v,
            y1,
            S,
            S,
            y0,
            trim=CONC,
            trim_h=0.25,
        )
    b.pyramid(SU, SV, 0.72, 18.05, 18.7, CONC)
    b.m.mat = None
    angel(b, SU, SV, 18.6, 21.7)
    w = dict(trim=CONC, end=0.3, lit=1)
    for a, c, spans in (
        ((-15.0, 5.2), (-15.0, -18.6), ((2.5, 7.5), (10.0, 15.0), (17.0, 22.0))),
        ((-14.8, 22.3), (-14.8, 9.8), ((3.8, 8.8),)),
        ((9.0, -18.6), (9.0, 4.1), ((2.5, 7.5), (10.0, 15.0), (16.5, 21.5))),
        ((9.0, 12.0), (9.0, 22.3), ((2.6, 7.6),)),
        ((2.3, 23.4), (-8.6, 23.4), ((2.9, 7.9),)),
        ((-8.6, -22.6), (2.3, -22.6), ((2.9, 7.9),)),
    ):
        L = math.dist(a, c)
        P = lambda s: (a[0] + (c[0] - a[0]) * s / L, a[1] + (c[1] - a[1]) * s / L)
        for s0, s1 in spans:
            b.windows(P(s0), P(s1), 0.9, 3.3, 0.8, 1.65, **w)
            b.windows(P(s0), P(s1), 4.0, 4.7, 0.7, 1.65, sw=CONC, end=0.35)
        for s in (
            [0.5] + [x for q in spans for x in (q[0] - 0.5, q[1] + 0.5)] + [L - 0.5]
        ):
            b.wall(P(s - 0.45), P(s + 0.45), -0.5, 5.5, CONC, 0.12)  # pilasters
    b.m.mat = "glow"
    b.wall((15.3, 6.6), (15.3, 9.5), 0.0, 2.9, GLASS, 0.06)  # doors
    b.m.mat = None
    for v in (6.2, 9.9):
        b.post(15.3, 15.8, v - 0.25, v + 0.25, -0.5, 3.4, CONC)
    return site(
        "B281",
        "Edmonton Alberta Temple",
        LAT0,
        LON0,
        DATUM,
        [("br_b281_edmonton_temple", b.m)],
        46,
        views=[("a", 270.0, 8.0), ("b", 60.0, 35.0)],
    )
