"""B280 St. Luke's Anglican Church, 8424 95 Avenue NW.

Sourced: plan from OSM way 323065223 moved 3 m east to the 2018 LiDAR; roof levels from the LiDAR (church ridge 6.7 m and eaves 5.1 m, hall 5.1 m,
porch 4.7 m); grey ribbed concrete hall with low windows, glass entrance, grey block church with blue posts, tall coloured windows and dark roof
edges from Street View (July 2025).  Trees hide part of the church's south and west walls.  Assumed: those parts, and the north and east faces.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.532085, -113.45694, 664.01


def build():
    b = Low()
    B, k = CONCD, dict(trim=DARK, trim_h=0.35)
    b.gable(-4.9, 18.8, -15.0, -2.7, 5.0, 6.7, B, GREY, "u", at=-8.7, trim=DARK)
    b.box(-7.5, -4.7, -15.1, -2.9, 4.6, B, CONCD, **k)
    b.box(-13.1, 7.9, 1.4, 12.7, 5.05, B, TAN, **k)
    b.box(-11.9, -1.9, -3.1, 1.6, 4.0, B, LROOF, **k)
    b.box(8.0, 15.8, -2.9, 1.8, 4.4, B, ROOF, **k)
    s = -15.0
    b.windows((1.0, s), (13.0, s), 1.2, 4.3, 3.0, 3.9, sw=GLASS, trim=WHITE, end=0.2)
    for i in range(3):  # coloured glass
        u = 1.0 + 0.6 + 3.9 * i
        for j, (sw, d) in enumerate(
            ((BLUE, 0.3), (MUSTARD, 1.1), (RED, 1.9), (SEAGREEN, 2.5))
        ):
            b.wall(
                (u + d, s),
                (u + d + 0.35, s),
                1.5 + 0.5 * (j % 3),
                2.6 + 0.5 * (j % 3),
                sw,
                0.15,
            )
    b.fins((-4.9, s), (18.8, s), -0.5, 4.75, 3.9, 0.3, 0.3, BLUE, end=0.2)
    b.wall((-7.2, -15.1), (-5.2, -15.1), 0.0, 2.7, DARK, 0.06)  # south doors
    w = ((-13.1, 12.7), (-13.1, 1.4))
    b.fins(
        *w, 1.0, 4.65, 1.25, 0.16, 0.2, CONC, end=0.2
    )  # ribbed west wall over low windows
    b.windows(*w, 0.1, 0.85, 3.4, 5.6, trim=None, end=0.4)
    b.windows((7.4, 12.7), (-12.6, 12.7), 1.0, 2.8, 1.8, 3.6)
    b.m.mat = "glow"
    b.wall((-11.9, 1.2), (-11.9, -2.9), 0.0, 3.5, GLASS, 0.06)
    b.m.mat = None
    b.fins((-11.9, 1.2), (-11.9, -2.9), 0.0, 3.6, 1.0, 0.14, 0.12, DARK, end=0.05)
    return site(
        "B280",
        "St. Luke's Anglican Church",
        LAT0,
        LON0,
        DATUM,
        [("br_b280_st_lukes", b.m)],
        40,
        views=[("a", 230.0, 20.0), ("b", 60.0, 35.0)],
    )
