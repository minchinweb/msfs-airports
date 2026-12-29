"""B283 Calgary Alberta Temple (The Church of Jesus Christ of Latter-day Saints), 9802 Rocky Ridge Road NW.

Sourced: plan from OSM way 539519862 moved to the LiDAR; levels from NRCan's 1 m LiDAR (corners 11.9 m, middle of each side 13.7 m, inner
block 16 m, tower 20.5 m, east porch 4.7 m); the tower's top (shaft to 26 m, spire to 32.3 m, angel to 35 m, OSM's height), the white
stone and the tall triple window strips from Street View (August 2026).  Assumed: the north, south and east window strips copy the
west's, and the night lighting.
"""

from lowrise import *
from templestatue import angel

LAT0, LON0, DATUM = 51.14063, -114.233378, 1256.34


def strip(b, a, c, y0, y1, glass):
    """Three narrow openings between stone ribs, glass at the foot and grey panels over it."""
    L = math.dist(a, c)
    P = lambda s: (a[0] + (c[0] - a[0]) * s / L, a[1] + (c[1] - a[1]) * s / L)
    for s0, s1 in ((0.0, 0.55), (0.85, 2.15), (2.45, 3.0)):
        s0, s1 = L / 2 - 1.5 + s0, L / 2 - 1.5 + s1
        b.m.mat = "glow"
        b.wall(P(s0), P(s1), y0, glass, GLASS, 0.06)
        b.m.mat = None
        if y1 > glass:
            b.wall(P(s0), P(s1), glass, y1, GREY, 0.06)
    for s in (-1.8, -0.8, 0.8, 1.8):
        b.wall(P(L / 2 + s - 0.1), P(L / 2 + s + 0.1), 0.0, y1 + 0.3, WHITEST, 0.14)


def build():
    b = Low()
    CU, CV = 1.0, 0.4
    S, k = WHITE, dict(trim=WHITEST, trim_h=0.35)
    b.box(-13.6, 15.6, -13.8, 14.8, 11.9, S, LROOF, **k)
    b.box(-14.6, 16.6, CV - 5.7, CV + 5.7, 13.7, S, LROOF, **k)
    b.box(CU - 6.6, CU + 6.6, -14.6, 15.6, 13.65, S, LROOF, **k)
    b.m.mat = "glow_wash"
    for hu, hv, y0, y1 in (
        (6.2, 5.3, 13.0, 16.0),
        (4.4, 4.0, 15.9, 18.0),
        (3.1, 3.1, 17.9, 21.0),
        (1.55, 1.55, 20.9, 25.4),
        (1.3, 1.3, 25.3, 26.0),
    ):
        b.box(
            CU - hu,
            CU + hu,
            CV - hv,
            CV + hv,
            y1,
            S,
            WHITEST,
            y0,
            trim=WHITEST,
            trim_h=0.2,
        )
    b.pyramid(CU, CV, 0.95, 26.0, 32.3, WHITEST)
    b.m.mat = None
    angel(b, CU, CV, 32.2, 35.0)
    b.box(15.5, 20.5, -11.0, 5.0, 4.7, S, LROOF, **k)
    b.m.mat = "glow"
    b.wall((20.5, -4.2), (20.5, -1.4), 0.0, 3.0, GLASS, 0.06)
    b.m.mat = None
    W, E, So, N = -14.6, 16.6, -14.6, 15.6
    for a, c, low in (
        ((W, CV + 1.8), (W, CV - 1.8), True),
        ((-13.6, 9.9), (-13.6, 6.3), True),
        ((-13.6, -5.5), (-13.6, -9.1), True),
        ((E, CV - 1.8), (E, CV + 1.8), False),
        ((15.6, 6.3), (15.6, 9.9), True),
        ((15.6, -9.1), (15.6, -5.5), False),
        ((CU - 1.8, So), (CU + 1.8, So), True),
        ((-9.6, -13.8), (-6.0, -13.8), True),
        ((8.0, -13.8), (11.6, -13.8), True),
        ((CU + 1.8, N), (CU - 1.8, N), True),
        ((-6.0, 14.8), (-9.6, 14.8), True),
        ((11.6, 14.8), (8.0, 14.8), True),
    ):
        strip(b, a, c, 5.0, 10.7, 7.8)
        if low:
            strip(b, a, c, 0.7, 3.7, 3.7)
    return site(
        "B283",
        "Calgary Alberta Temple",
        LAT0,
        LON0,
        DATUM,
        [("br_b283_calgary_temple", b.m)],
        34,
        views=[("a", 270.0, 8.0), ("b", 60.0, 35.0)],
    )
