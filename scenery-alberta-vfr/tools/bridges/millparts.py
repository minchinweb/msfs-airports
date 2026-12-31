"""Parts for grain elevators and plants (B285, B286): round bins, open steel legs with their spouts, and conveyor galleries.

Coordinates are metres east (e) and north (n) of the site's origin; y = 0 is the ground under the building.
"""

from lowrise import *

LEG = SEAGREEN  # Cargill's green steelwork


def bin_(b, e, n, r, eave, peak, wall=RAILSTEEL, roof=WHITEST, sides=20):
    """Round bin with a cone roof."""
    cyl(b.m, e, n, r, r, BASE, eave, wall, sides)
    cyl(b.m, e, n, r + 0.15, 0.3, eave + 0.05, peak, roof, sides)


def leg(b, e, n, half, y0, y1, bay=5.0, sw=LEG, head=True):
    """Open square tower of steel angles, a bucket elevator inside it and its head house on top."""
    C = [(e + i * half, n + j * half) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    k = max(1, round((y1 - y0) / bay))
    Y = [y0 + (y1 - y0) * i / k for i in range(k + 1)]
    for x, z in C:
        beam(b.m, (x, y0, z), (x, y1, z), 0.3, 0.3, sw, (1.0, 0.0, 0.0))
    for i, y in enumerate(Y[1:]):
        for p, q in zip(C, C[1:] + C[:1]):
            beam(b.m, (p[0], y, p[1]), (q[0], y, q[1]), 0.18, 0.18, sw)
            if i % 2:
                p, q = q, p
            beam(b.m, (p[0], Y[i], p[1]), (q[0], y, q[1]), 0.14, 0.14, sw)
    b.post(e - 0.5, e + 0.5, n - 0.35, n + 0.35, y0, y1 + 0.4, sw)
    if head:
        b.post(
            e - half - 0.5,
            e + half + 0.5,
            n - half - 0.5,
            n + half + 0.5,
            y1,
            y1 + 0.3,
            sw,
        )
        b.post(e - 1.1, e + 1.1, n - 0.7, n + 0.7, y1 + 0.35, y1 + 2.2, sw)


def spouts(b, top, feet, sw=LEG, w=0.45):
    """Spouts fanning out from `top` (e, y, n) to `feet` [(e, y, n)]."""
    for f in feet:
        beam(b.m, top, f, w, w, sw, (0.31, 0.2, 0.93))


def gallery(b, p, q, w=1.8, h=1.9, sw=LEG, posts=()):
    """Covered conveyor from p to q (e, y of its floor, n), on trestle legs at the given fractions of its length."""
    f = lambda t, d=0.0: tuple(
        p[i] + (q[i] - p[i]) * t + (d if i == 1 else 0) for i in range(3)
    )
    beam(b.m, f(0, h / 2), f(1, h / 2), h, w, sw)
    L = math.hypot(q[0] - p[0], q[2] - p[2])
    a = ((q[2] - p[2]) / L * w * 0.45, -(q[0] - p[0]) / L * w * 0.45)
    for t in posts:
        x, y, z = f(t)
        for s in (-1, 1):
            beam(
                b.m,
                (x + s * a[0] * 1.6, BASE, z + s * a[1] * 1.6),
                (x + s * a[0], y - 0.05, z + s * a[1]),
                0.3,
                0.3,
                sw,
                (0.7, 0.0, 0.7),
            )
