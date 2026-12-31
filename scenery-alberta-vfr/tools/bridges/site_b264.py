"""B264 TELUS building, 8807 85 Street NW, and the 79 m lattice mast between it, the ambulance station and the library.

Sourced: plan from OSM way 322965214 moved 2 m to the 2018 LiDAR; roof, roof plant and mast heights from the LiDAR (mast peak 78.7 m); tan
brick, the red and glass grid on the north face, the pale panels and TELUS board on the west one, the stair tower and the mast's bands from
Street View (2023 and 2025); mast base, hut and compound from the 2019 aerial.
The TELUS name is on the west wall (Street View, July 2025); Google and OSM both give 8807 85 Street.
Assumed: the east face, the mast's bracing pattern, its width at each level between the LiDAR extents, and its lights.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.52410, -113.45765, 665.34
MAST, FOOT = 78.7, (42.1, -13.9)


def mast():
    m = BMesh()
    n = 13
    half = lambda y: 3.6 + (0.75 - 3.6) * min(1.0, y / 62.0)
    a = math.radians(29.0)
    c, s = math.cos(a), math.sin(a)
    P = lambda k, y: (
        lambda h, q: (
            FOOT[0] + h * (q[0] * c - q[1] * s),
            y,
            FOOT[1] + h * (q[0] * s + q[1] * c),
        )
    )(half(y), ((-1, -1), (1, -1), (1, 1), (-1, 1))[k % 4])
    ys = [72.0 * (1 - (1 - i / n) ** 1.25) for i in range(n + 1)]
    for i, (y0, y1) in enumerate(zip(ys, ys[1:])):
        sw = RED if (i // 2) % 2 == 0 else WHITE
        for k in range(4):
            beam(m, P(k, y0), P(k, y1), 0.24, 0.24, sw)
            beam(m, P(k, y1), P(k + 1, y1), 0.12, 0.12, sw)
            beam(m, P(k, y0), P(k + 1, y1), 0.1, 0.1, sw)
            beam(m, P(k + 1, y0), P(k, y1), 0.1, 0.1, sw)
    for k in range(4):
        x, _y, z = P(k, 0)
        cyl(m, x, z, 0.5, 0.5, -1.0, 0.3, CONC, 8)
    prism(m, circle(*FOOT, 1.1, 8), 71.9, 72.1, GREY)
    beam(m, (FOOT[0], 72, FOOT[1]), (FOOT[0], MAST, FOOT[1]), 0.12, 0.12, WHITE)
    for y, ang, r in (
        (52.0, 0.4, 1.6),
        (58.0, 2.4, 1.4),
        (64.0, 4.2, 1.3),
        (44.0, 5.3, 2.0),
    ):  # panel antennas on stand-offs
        for d in (-0.5, 0.0, 0.5):
            x, z = FOOT[0] + (r + 0.9) * math.cos(ang + d), FOOT[1] + (
                r + 0.9
            ) * math.sin(ang + d)
            beam(
                m,
                (
                    FOOT[0] + (r - 0.6) * math.cos(ang + d),
                    y,
                    FOOT[1] + (r - 0.6) * math.sin(ang + d),
                ),
                (x, y, z),
                0.08,
                0.08,
                GREY,
            )
            prism(m, circle(x, z, 0.2, 4), y - 1.1, y + 1.1, WHITE)
    for y, ang in ((34.0, 2.0), (39.0, 3.6)):  # dish drums
        r = half(y) + 0.5
        x, z = FOOT[0] + r * math.cos(ang), FOOT[1] + r * math.sin(ang)
        cyl(m, x, z, 0.8, 0.8, y - 0.8, y + 0.8, WHITE, 10)
    m.mat = "glow_lamp"
    for y in (36.0, 72.3):  # obstruction lights (assumed)
        cyl(m, FOOT[0], FOOT[1], 0.25, 0.2, y, y + 0.5, RED, 8)
    m.mat = None
    return m


def billboard(b):
    """White TELUS board on the west wall (Street View, 2025): 10.6 m by 3.4 m, raised, with the name, two lines of text and a green picture."""
    x, n, y0, y1, d = (
        -28.2,
        7.2,
        2.6,
        6.0,
        0.3,
    )  # wall, north end, bottom, top, how far it stands out
    b.box(x - d + 0.02, x + 0.1, n - 10.6, n, y1, WHITE, WHITE, y0=y0)
    face = lambda s0, s1, a, c, sw, off=0.03: b.wall(
        (x - d + 0.02, n - s0), (x - d + 0.02, n - s1), a, c, sw, off
    )
    for s0, s1, a, c in (
        (0, 10.6, y1 - 0.09, y1),
        (0, 10.6, y0, y0 + 0.09),
        (0, 0.09, y0 + 0.09, y1 - 0.09),
        (10.51, 10.6, y0 + 0.09, y1 - 0.09),
    ):
        face(s0, s1, a, c, METAL)
    glyph = dict(
        T=((0, 1, 0.8, 1), (0.4, 0.6, 0, 0.8)),
        E=((0, 0.2, 0, 1), (0.2, 1, 0.8, 1), (0.2, 0.85, 0.4, 0.6), (0.2, 1, 0, 0.2)),
        L=((0, 0.2, 0, 1), (0.2, 1, 0, 0.2)),
        U=((0, 0.2, 0, 1), (0.8, 1, 0, 1), (0.2, 0.8, 0, 0.2)),
        S=(
            (0, 1, 0.8, 1),
            (0, 0.2, 0.6, 0.8),
            (0, 1, 0.4, 0.6),
            (0.8, 1, 0.2, 0.4),
            (0, 1, 0, 0.2),
        ),
    )
    for i, ch in enumerate("TELUS"):
        for u0, u1, v0, v1 in glyph[ch]:
            face(
                1.5 + 0.55 * i + 0.4 * u0,
                1.5 + 0.55 * i + 0.4 * u1,
                5.0 + 0.5 * v0,
                5.0 + 0.5 * v1,
                DKGREEN,
            )
    face(0.6, 1.25, 5.1, 5.4, SEAGREEN)  # the mark before the name
    for s1, y in ((5.6, 4.2), (5.0, 3.6)):  # the slogan, as grey lines
        face(0.6, s1, y, y + 0.28, GREY)
    face(7.0, 9.6, 2.9, 4.6, GRASS)
    face(7.5, 9.0, 4.6, 5.5, GRASS)


def build():
    b = Low()
    k = dict(trim=TRIM, trim_h=0.4)
    b.block(
        [
            (0.5, 9.5),
            (3.6, 9.5),
            (3.6, -11.6),
            (6.0, -11.6),
            (6.2, -42.8),
            (-28.0, -42.4),
            (-28.2, 9.2),
        ],
        7.1,
        SAND,
        LROOF,
        **k
    )
    b.box(
        -15.8, -10.6, -46.5, -42.0, 10.2, SAND, LROOF, trim=TRIM, trim_h=0.25
    )  # stair tower
    b.wall((-10.6, -45.6), (-10.6, -43.4), 0.8, 9.0, GLASS, 0.06)
    b.box(-30.5, -27.5, -38.9, -32.9, 3.4, TEAL, TEAL)  # loading canopy
    a, c = (0.5, 9.5), (-28.2, 9.2)
    for y0, y1, sw in (
        (0.3, 1.2, GLASS),
        (1.25, 2.7, RED),
        (2.75, 5.0, GLASS),
        (5.05, 6.65, RED),
    ):  # north face
        b.wall(a, c, y0, y1, sw, 0.05)
    b.fins(a, c, 0.2, 6.7, 1.3, 0.18, 0.13, TRIM, end=0.3)
    b.wall(
        (-28.2, 9.2), (-28.1, -13.2), 1.8, 6.7, TRIM, 0.05
    )  # west face: pale panels over a brick base, with the TELUS board
    billboard(b)
    b.windows(
        (-28.0, -42.4), (-16.0, -42.5), 1.0, 6.2, 2.4, 2.9, sw=RED, trim=TRIM
    )  # southwest corner
    b.windows((6.2, -42.8), (6.0, -11.6), 4.3, 6.0, 1.8, 6.0, lit=3)
    b.box(-9.5, 5.4, -40.5, -13.0, 8.0, CONCD, CONCD, y0=7.0)
    for u0, u1, v0, v1, h in (
        (-1.0, 3.6, -20.5, -15.5, 8.7),
        (-0.6, 4.6, -38.0, -29.0, 9.0),
        (-8.5, -5.0, -34.0, -28.0, 8.8),
        (-13.0, -10.6, -13.0, -9.5, 9.6),
        (-20.0, -16.0, -30.0, -28.0, 8.2),
    ):
        b.box(u0, u1, v0, v1, h, GREY, LROOF, y0=7.0)
    m, (x, z) = b.m, (
        -8.75,
        -24.75,
    )  # guyed lattice on the roof (height from the LiDAR)
    q = [(x + 0.28 * math.cos(t), z + 0.28 * math.sin(t)) for t in (0.5, 2.6, 4.7)]
    for i in range(3):
        n = q[(i + 1) % 3]
        beam(m, (q[i][0], 7.9, q[i][1]), (q[i][0], 20.0, q[i][1]), 0.07, 0.07, GREY)
        for s in range(8):
            beam(
                m,
                (q[i][0], 8.0 + 1.5 * s, q[i][1]),
                (n[0], 9.5 + 1.5 * s, n[1]),
                0.05,
                0.05,
                GREY,
            )
        g = 0.5 + 2.1 * i
        beam(
            m,
            (x + 1.1 * math.cos(g), 18.4, z + 1.1 * math.sin(g)),
            (x, 18.4, z),
            0.06,
            0.06,
            GREY,
        )
        prism(
            m,
            circle(x + 1.1 * math.cos(g), z + 1.1 * math.sin(g), 0.13, 4),
            17.4,
            19.5,
            WHITE,
        )
    h = Low(29.0, (33.4, -23.0))  # equipment hut at the foot of the mast
    h.box(0, 7.0, 0, 9.0, 3.4, TAN, CONCD, trim=WHITE, trim_h=0.3)
    h.m.add_to(b.m)
    s = site(
        "B264",
        "TELUS building and mast, Bonnie Doon",
        LAT0,
        LON0,
        DATUM,
        [("br_b264_telus", b.m), ("br_b264_mast", mast())],
        60,
        views=[("a", 320.0, 14.0), ("b", 120.0, 30.0)],
    )
    s["red_flashes"] = {"br_b264_mast": [(FOOT[0], 73.4, FOOT[1])]}
    return s
