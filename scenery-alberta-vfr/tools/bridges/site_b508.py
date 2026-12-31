"""B508 École Michaëlle-Jean, 10005 84 Street NW: one-storey wings, a brick two-storey block, a gym in red sheeting.

Plan from OpenStreetMap way 325057056, heights from the 2018 LiDAR, colours from Street View (2025) and the 2019 aerial.
Assumed: the sides away from 84 Street, except their heights.
"""

from lowrise import *

LAT0, LON0 = 53.5313, -113.4574  # as houses85.py
CX, CZ = 108.0, 996.0
ALT = 660.8


def build():
    b = Low(0.0, (0.0, 0.0))
    P = lambda pts: [(x - CX, z - CZ) for x, z in pts]
    # low entrance block and corridor, then the north-west wing (turned 5 degrees), classrooms
    low = b.block(
        P(
            [
                (69.2, 961.4),
                (91.0, 961.3),
                (91.0, 964.3),
                (124.0, 965.3),
                (143.5, 965.4),
                (143.4, 972.6),
                (145.1, 972.7),
                (145.1, 979.0),
                (135.7, 979.0),
                (103.0, 994.9),
                (69.3, 986.4),
            ]
        ),
        3.4,
        BRICKD,
        GREY,
        trim=WHITE,
    )
    wing = b.block(
        P([(80.3, 986.5), (75.3, 1041.8), (95.8, 1043.7), (101.2, 986.5)]),
        3.7,
        BRICKD,
        GREY,
        trim=RAILSTEEL,
        trim_h=0.6,
    )
    b.block(
        P([(100.9, 984.0), (114.6, 984.0), (114.6, 994.9), (100.9, 994.9)]),
        3.55,
        BRICKD,
        GREY,
        trim=WHITE,
    )
    mid = b.block(
        P([(83.4, 966.6), (123.6, 966.6), (123.6, 979.6), (83.4, 979.6)]),
        6.1,
        BRICKD,
        GREY,
        y0=1.0,
        trim=WHITE,
    )
    big = b.block(
        P([(114.2, 981.4), (135.7, 981.4), (135.7, 1041.0), (114.2, 1041.0)]),
        7.2,
        BRICKD,
        GREY,
        trim=WHITE,
    )
    east = b.block(
        P([(135.6, 976.6), (147.4, 976.6), (147.7, 1040.4), (135.6, 1040.4)]),
        4.4,
        BRICKD,
        GREY,
        trim=WHITE,
    )
    gym = b.block(
        P([(94.8, 946.2), (122.1, 946.2), (122.1, 965.6), (94.8, 965.6)]),
        7.9,
        RED,
        WHITEST,
        trim=WHITE,
        trim_h=0.35,
    )
    side = lambda q, i: (q[i], q[(i + 1) % len(q)])
    faces = lambda q: [side(q, i) for i in range(len(q))]
    # ribbon windows with grey cladding above on the wings
    for q, y in ((wing, 0.9), (east, 0.9)):
        for a, c in faces(q):
            if math.dist(a, c) > 40:
                b.wall(a, c, 2.45, 3.1, RAILSTEEL, 0.05)
                b.windows(a, c, y, 2.4, 2.6, 3.4, trim=WHITE)
    a, c = [f for f in faces(big) if abs(f[0][0] - f[1][0]) < 0.1 and f[0][0] < 10][0]
    b.windows(a, c, 0.9, 2.4, 2.6, 3.6, trim=WHITE)
    b.windows(a, c, 4.4, 5.9, 2.6, 3.6, trim=WHITE)
    a, c = [f for f in faces(low) if f[0][0] < -38 and f[1][0] < -38][0]
    b.windows(a, c, 0.9, 2.4, 2.2, 3.4, trim=WHITE)
    # entrance canopy towards 84 Street, purple band
    x, z = 69.2 - CX, 978.0 - CZ
    b.post(x - 4.0, x + 0.05, z - 5.0, z + 5.0, 2.75, 3.15, MAUVE)
    for t in (-4.4, 4.4):
        b.post(x - 3.7, x - 3.0, z + t - 0.35, z + t + 0.35, BASE, 2.75, BRICKD)
    b.wall((x, z + 1.6), (x, z - 1.6), 0.05, 2.4, DARK, 0.07)
    # corner strips and door of the gym
    for a, c in faces(gym):
        b.fins(a, c, 0.0, 7.4, 4.5, 0.06, 0.25, BURGUNDY)
    b.wall((116.0 - CX, 946.2 - CZ), (117.2 - CX, 946.2 - CZ), 0.0, 2.2, LROOF, 0.09)
    lat, lon = Frame(LAT0, LON0).ll(CX, CZ)
    return site(
        "B508",
        "École Michaëlle-Jean",
        lat,
        lon,
        ALT,
        [("br_b508_school", b.m)],
        60,
        views=[("a", 235.0, 22.0), ("b", 190.0, 30.0)],
    )
