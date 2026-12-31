"""B271 Rossdale Power Plant, the Low Pressure Plant (1931 to 1954), 10155 96 Avenue NW.

Sourced: plan from OSM way 322964876 (it fits the 2018 LiDAR to 1 m); roof levels and the seven stack positions and tops from the LiDAR;
form and colours of the west and south faces from two photographs of 2026-09-27 (Chris Woodrich, CC BY-SA 4.0, Wikimedia Commons).
Assumed: the north and east faces (made like the ones seen), window counts on the turbine hall, no lights (the plant is shut).
"""

from lowrise import *

LAT0, LON0, DATUM = 53.52945, -113.49865, 625.27
TOP, TURB, SWITCH = 23.6, 13.5, 9.5
STACKS = [
    (-14.75, 12.5, 33.4),
    (-14.5, -2.3, 33.8),
    (-15.4, -17.4, 34.0),
    (-15.8, -33.5, 33.2),
    (-16.4, -45.3, 33.8),
    (-17.0, -58.0, 33.5),
    (-17.4, -74.3, 33.8),
]


def build():
    b = Low(-2.3, (-31.6, -85.0))  # u east, v north along the boiler hall
    m, W, E, N, BR = b.m, 0.0, 22.6, 111.4, PLANTBRICK
    pts = b.block([(W, 0), (E, 0), (E, N), (W, N)], TOP, BR, LROOF)
    sides = list(zip(pts, pts[1:] + pts[:1]))
    for i, (p, q) in enumerate(sides):
        b.wall(p, q, TOP - 2.3, TOP - 1.2, WHITE, 0.45)  # cornice, on a ledge
        b.wall(p, q, TOP - 0.25, TOP + 0.1, RUST, 0.12)
        if i != 1:
            b.wall(p, q, BASE, 4.3, TRIM, 0.1)
    for (p, q), n in zip(
        sides, ((0, -1), (1, 0), (0, 1), (-1, 0))
    ):  # top of the cornice ledge
        o = [(k[0] + n[0] * 0.45, k[1] + n[1] * 0.45) for k in (p, q)]
        for y, cy in ((TOP - 1.2, -1), (TOP - 2.3, 1)):
            P = [b.xz(*k) for k in (p, q, o[1], o[0])]
            m.poly([(x, y, z) for x, z in P], WHITE, (P[0][0], y + cy, P[0][1]))
    # corner bays: a pier 0.35 m proud and 0.8 m higher
    for u0, u1, v0, v1 in (
        (-0.35, 5.0, -0.35, 13.0),
        (-0.35, 5.0, N - 13, N + 0.35),
        (E - 5, E + 0.35, -0.35, 5.0),
        (E - 5, E + 0.35, N - 5, N + 0.35),
    ):
        b.box(u0, u1, v0, v1, TOP + 0.7, BR, LROOF, trim=RUST, trim_h=0.25)
        pp = b.ccw([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
        for p, q in zip(pp, pp[1:] + pp[:1]):
            b.wall(p, q, TOP - 2.3, TOP - 1.2, WHITE, 0.3)
            b.wall(p, q, BASE, 4.3, TRIM, 0.06)
    # west face, north to south: high windows, a string course, red infill panels and tall windows with white surrounds
    we = lambda v1, v0, o=0.0: ((-o, v1), (-o, v0))
    b.windows(*we(N - 13, 13), 18.6, 20.6, 4.6, 8.6, sw=GLASS, off=0.06, lit=0)
    b.wall(*we(N - 13, 13), 12.0, 12.35, TRIM, 0.12)
    b.windows(*we(N - 13, 13), 4.9, 11.6, 5.0, 8.6, sw=BRICKD, off=0.05)
    for v in (20.0, 36.0):
        b.windows(
            (0, v + 5), (0, v - 1), 5.2, 11.2, 4.2, 9, off=0.14, end=0.3, trim=WHITE
        )
    for v in (6.5, N - 6.5):
        b.windows((-0.35, v + 5.5), (-0.35, v - 5.5), 18.6, 20.6, 4.4, 9, off=0.06)
        b.windows(
            (-0.35, v + 5.5), (-0.35, v - 5.5), 4.6, 12.2, 5.0, 9, off=0.1, trim=WHITE
        )
    b.wall((-0.35, 8.0), (-0.35, 5.0), 0.0, 3.4, BLUE, 0.12)  # the blue door
    # south and north faces: three tall windows with white surrounds, small ones above
    for a, c in (((5, 0), (E - 5, 0)), ((E - 5, N), (5, N))):
        b.windows(a, c, 5.0, 15.0, 4.2, 6.2, off=0.12, end=0.4, trim=WHITE)
        b.windows(a, c, 18.4, 20.6, 1.6, 5.0, off=0.06)
    for a, c in (
        ((0.2, -0.35), (4.8, -0.35)),
        ((E - 4.8, -0.35), (E, -0.35)),
        ((4.8, N + 0.35), (0.2, N + 0.35)),
        ((E, N + 0.35), (E - 4.8, N + 0.35)),
    ):
        b.windows(a, c, 18.4, 20.6, 2.6, 5, off=0.06, end=0.5)
        b.windows(a, c, 5.0, 14.0, 1.4, 5, off=0.1, end=0.5, trim=WHITE)
    b.windows(
        (E, 13), (E, N - 13), TURB + 3.6, TURB + 6.0, 4.6, 8.6
    )  # east face above the turbine hall
    # turbine hall, 11 m longer to the south, and the switch house
    T = b.block(
        [(E - 0.2, -10.6), (35.6, -10.6), (35.9, N - 0.3), (E - 0.2, N - 0.3)],
        TURB,
        BR,
        TAN,
        trim=RUST,
        trim_h=0.25,
    )
    for p, q in (
        (T[0], T[1]),
        (T[1], T[2]),
        (T[2], T[3]),
        ((E - 0.2, 0.0), (E - 0.2, -10.6)),
    ):
        b.wall(p, q, TURB - 2.0, TURB - 1.1, WHITE, 0.14)
        b.wall(p, q, BASE, 1.4, TRIM, 0.1)
    b.windows(T[0], T[1], 4.0, 7.4, 1.8, 5.5, trim=WHITE, end=1.5)
    for v0, v1 in ((-10.6, 47.0), (79.0, N - 0.3)):
        x = lambda v: 35.6 + 0.3 * (v + 10.6) / (N + 10.3)
        b.windows((x(v0), v0), (x(v1), v1), 3.0, 10.4, 3.0, 6.4, trim=WHITE)
    s = b.box(35.0, 51.6, 47.8, 78.0, SWITCH, BR, TAN, trim=TRIM, trim_h=0.6)
    for p, q in zip(s[:3], s[1:]):
        for y in (1.6, 5.4):
            b.windows(p, q, y, y + 2.2, 2.0, 3.8)
    for e, n, top in STACKS:  # painted steel stacks with a dark rim, about 2.3 m across
        cyl(m, e, n, 1.75, 1.75, TOP - 0.3, TOP + 1.0, CONCD, 12)
        cyl(m, e, n, 1.2, 1.15, TOP + 1.0, top - 0.9, WHITE, 14)
        cyl(m, e, n, 1.25, 1.25, top - 0.9, top, DARK, 14)
    return site(
        "B271",
        "Rossdale Power Plant",
        LAT0,
        LON0,
        DATUM,
        [("br_b271_rossdale_plant", m)],
        110,
        views=[("a", 235.0, 14.0), ("b", 60.0, 30.0)],
    )
