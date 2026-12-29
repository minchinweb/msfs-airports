"""The rest of the hilltop round the Catholic Pastoral Centre (B269), 98 to 101 Avenue west of 84 Street: Newman Theological College,
St. Joseph Seminary (DIALOG, 2010), Villa Vianney with the old mansion in it, the building south of it, the old gabled house, the small
house and the garages.

Coordinates are B269's: metres east and north of its origin, y = 0 at 660.62 m.  Each building stands on its own ground (2018 LiDAR).
Sourced: plans from OpenStreetMap and the 2019 aerial (the seminary and the building south of Villa Vianney are not in OSM), roof levels
from the LiDAR, about 1 m.  Seminary faces from the architects' elevations and photos (ArchDaily 908153); Newman's glass and brick from
the college's photos.  Enclosures 3, 7 and 12 are fences round bins (William, 2026-12-29).
Assumed: every wall colour and window west of the seminary, which trees hide from both roads, and Newman's north and west faces.
"""

import math
import random

from houses85 import House
from lowrise import *

STONE, PLASTER = PIERBEIGE, CREAM


def _rise(m, dy):
    """Lift a finished mesh onto its own ground."""
    m.pos = [(p[0], p[1] + dy, p[2]) for p in m.pos]
    return m


def _add(out, b, dy):
    _rise(b.m, dy).add_to(out)


def _panes(b, p, q, y0, y1, rows, w, off=0.06, kinds=(GLASS, GLASSLT, PANEL), seed=1):
    """Curtain wall: `rows` of panes w wide, clear, pale or white at random; some of the clear ones are lit at night."""
    r = random.Random(seed)
    L = math.dist(p, q)
    n = max(1, round(L / w))
    at = lambda s: (p[0] + (q[0] - p[0]) * s / L, p[1] + (q[1] - p[1]) * s / L)
    h = (y1 - y0) / rows
    for j in range(rows):
        for i in range(n):
            k = r.choice(kinds)
            b.m.mat = "glow" if k == GLASS and r.random() < 0.4 else None
            b.wall(at(L * i / n + 0.06), at(L * (i + 1) / n - 0.06), y0 + j * h + 0.06, y0 + (j + 1) * h - 0.06, k, off)  # fmt: skip
    b.m.mat = None


def _curbs(b, pts, y, sw=GREY):
    for u, v in pts:
        b.box(u - 0.8, u + 0.8, v - 0.8, v + 0.8, y + 0.7, sw, LROOF, y0=y - 0.3)


def newman():
    b = Low()
    k = dict(trim=TRIM, trim_h=0.3)
    b.box(1.0, 14.0, -107.0, -70.9, 8.8, SAND, RWHITE, **k)
    b.box(10.0, 14.6, -134.9, -106.9, 8.9, SAND, RWHITE, **k)
    b.box(1.2, 10.1, -133.0, -106.9, 5.8, SAND, RWHITE, **k)
    b.box(13.9, 31.0, -97.2, -74.8, 9.7, DGREY, RWHITE, **k)
    b.box(14.5, 34.5, -132.2, -97.0, 9.8, DGREY, RWHITE, **k)
    b.box(-2.4, 1.3, -118.5, -107.5, 3.0, CONC, RWHITE, **k)  # west porch
    for i, (p, q) in enumerate(
        (
            ((31.0, -97.0), (31.0, -74.8)),
            ((31.0, -74.8), (14.2, -74.8)),
            ((34.5, -132.2), (34.5, -97.0)),
            ((34.5, -97.0), (31.2, -97.0)),
            ((14.8, -132.2), (34.5, -132.2)),
        )
    ):
        _panes(b, p, q, 0.3, 9.3, 4, 1.15, seed=i)
    for y in (1.0, 5.0):
        b.windows((1.0, -71.2), (1.0, -106.6), y, y + 1.9, 1.5, 3.2, lit=4)
        b.windows((14.0, -70.9), (1.0, -70.9), y, y + 1.9, 1.5, 3.2, lit=3)
    b.windows((1.2, -118.8), (1.2, -132.8), 1.2, 4.0, 1.5, 3.2, lit=3)
    b.windows((1.2, -133.0), (10.0, -133.0), 1.2, 4.0, 1.5, 3.2, lit=3)
    b.m.mat = "glow"
    b.wall((12.0, -134.9), (13.2, -134.9), 0.2, 8.2, GLASS, 0.06)  # the tall slot
    b.m.mat = None
    b.box(12.8, 19.0, -137.6, -132.1, 3.3, BUFF, RWHITE, y0=2.95)  # entrance canopy
    b.post(18.4, 18.7, -137.3, -137.0, BASE, 2.95, BUFF)
    _curbs(b, ((5, -80), (6, -98), (20, -85), (26, -80), (21, -108), (28, -120), (22, -126), (6, -120)), 8.9)  # fmt: skip
    m = BMesh()
    _add(m, b, 0.12)
    return m


def _wing(b, outer, inner, yo, yi, roof, t=0.35):
    """One wing's shed roof between its outer edge and its inner edge, both [(u, v), (u, v)] in the same direction."""
    P = [*[(p, yo) for p in outer], *[(p, yi) for p in inner[::-1]]]
    f = lambda p, y: (b.xz(*p)[0], y, b.xz(*p)[1])
    c = f(((outer[0][0] + inner[1][0]) / 2, (outer[0][1] + inner[1][1]) / 2), 4.0)
    b.m.poly([f(p, y) for p, y in P], roof, c)
    b.m.poly([f(p, y - t) for p, y in P], TRIM, (c[0], 99.0, c[2]))
    for (p, y), (q, z) in ((P[0], P[1]), (P[1], P[2]), (P[2], P[3])):
        b.m.poly([f(p, y - t), f(q, z - t), f(q, z), f(p, y)], DGREY, c)


def seminary():
    b = Low()
    B0 = -3.0  # the ground falls to the south
    # residence: two storeys round the garden, one shed roof falling outwards
    N, S, W, IN, IS, IW = -210.9, -264.3, -55.2, -221.0, -254.0, -44.1
    EN, ES = -9.5, 2.1
    yo, yi = 7.8, 8.85
    walls = (
        ((EN - 0.4, N - 0.9), (W + 1.2, N - 0.9)),
        ((W + 1.2, N - 0.9), (W + 1.2, S + 0.9)),
        ((W + 1.2, S + 0.9), (ES - 0.4, S + 0.9)),
    )
    for p, q in walls:
        b.wall(p, q, B0, 7.55, SAND)
    for p, q in (
        ((IW, IN), (EN - 0.4, IN)),
        ((IW, IS), (IW, IN)),
        ((ES - 0.4, IS), (IW, IS)),
    ):
        b.wall(p, q, B0, 8.48, CREAM)
        b.windows(p, q, 7.15, 8.35, 2.6, 3.0, lit=5, end=0.4)
    for x, v0, v1, ya in (
        (EN - 0.4, IN, N - 0.9, (8.5, 7.55)),
        (ES - 0.4, S + 0.9, IS, (7.55, 8.5)),
    ):
        b.wall((x, v0), (x, v1), B0, 8.0, SAND, ya=ya)
        for y in (0.9, 4.4):
            b.windows((x, v0), (x, v1), y, y + 1.5, 1.2, 3.0, lit=2)
    _wing(b, ((W, N), (EN, N)), ((IW, IN), (EN, IN)), yo, yi, LROOF)
    _wing(b, ((W, S), (W, N)), ((IW, IS), (IW, IN)), yo, yi, LROOF)
    _wing(b, ((ES, S), (W, S)), ((ES, IS), (IW, IS)), yo, yi, LROOF)
    for i, (p, q) in enumerate(walls):  # narrow and wide windows by turns, in two rows
        L = math.dist(p, q)
        at = lambda s: (p[0] + (q[0] - p[0]) * s / L, p[1] + (q[1] - p[1]) * s / L)
        a = at(0.6 if i != 2 else 6.8), at(L - (0.6 if i != 0 else 6.8))
        for y, h, o in ((1.0, 1.3, 0.0), (4.5, 1.5, 1.6)):
            a2 = at((0.6 if i != 2 else 6.8) + o), a[1]
            b.windows(*a2, y, y + h, 0.7, 4.8, lit=5, end=0.5)
            b.windows(*a2, y, y + h, 1.7, 4.8, lit=4, end=2.6)
        if i != 1:  # glazed stair at the west end
            e = (at(L - 6.4), at(L - 0.1)) if i == 0 else (at(0.1), at(6.4))
            _panes(b, *e, 0.2, 7.3, 4, 1.25, kinds=(GLASS, GLASSLT), seed=i + 9)
    k = dict(trim=TRIM, trim_h=0.3, y0=B0)
    b.box(IW - 0.1, EN - 0.2, -227.26, IN + 0.1, 6.9, CREAM, RWHITE, **k)
    b.box(IW - 0.1, -8.2, IS - 0.1, -247.6, 6.9, CREAM, RWHITE, **k)
    for y in (0.9, 4.2):
        b.windows((IW, -227.26), (EN - 0.2, -227.26), y, y + 1.6, 1.3, 2.9, lit=4)
        b.windows((-8.2, -247.6), (IW, -247.6), y, y + 1.6, 1.3, 2.9, lit=4)
        b.windows((IW, -228.0), (IW, -247.0), y, y + 2.2, 2.2, 2.6, lit=3, off=0.05)
    # entrance and common rooms on the north side
    b.box(-13.7, 13.0, -214.6, -199.6, 4.4, STONE, RWHITE, **k)
    b.box(EN - 0.3, 12.0, -227.2, -214.5, 4.25, STONE, RWHITE, **k)
    b.box(11.9, 17.4, -227.2, -208.5, 3.9, STONE, RWHITE, **k)
    b.box(17.3, 40.3, -227.2, -211.0, 4.0, STONE, RWHITE, **k)
    b.windows((13.0, -199.6), (-13.7, -199.6), 0.9, 2.6, 2.2, 4.0, lit=2)
    b.windows((40.3, -211.0), (17.4, -211.0), 1.0, 2.2, 5.5, 7.0, lit=2)
    b.windows((-8.4, -227.2), (9.8, -227.2), 0.2, 3.2, 2.3, 2.6, lit=1, end=0.5)
    _panes(b, (17.4, -208.5), (12.0, -208.5), 0.1, 3.3, 2, 1.3, kinds=(GLASS, GLASSLT))
    # chapel: glass hall in front, glass sides on a stone aisle, the plaster wall curving round the altar at the east end
    b.box(10.7, 16.5, -247.8, -227.4, 9.8, DGREY, RWHITE, trim=WHITE, trim_h=0.35, y0=B0)  # fmt: skip
    b.box(16.5, 40.3, -247.8, -227.4, 9.7, PLASTER, RWHITE, trim=WHITE, trim_h=0.35, y0=B0)  # fmt: skip
    _panes(b, (10.7, -227.4), (10.7, -247.8), 0.2, 9.3, 3, 1.6, kinds=(GLASS, GLASS, GLASSLT), seed=4)  # fmt: skip
    cy, r, cx = -237.6, 8.05, 41.0
    arc = [
        (cx + r * math.cos(a), cy + r * math.sin(a))
        for a in (math.pi * (i / 16 - 0.5) for i in range(17))
    ]
    b.block([(16.5, cy - r), *arc, (16.5, cy + r)], 11.35, PLASTER, RWHITE, trim=TRIM, trim_h=0.25, y0=B0)  # fmt: skip
    b.box(12.0, 41.3, -257.0, -247.7, 3.9, STONE, RWHITE, **k)
    b.windows((17.0, -257.0), (40.0, -257.0), 1.0, 2.1, 9.0, 12.0, lit=1)
    b.windows((41.3, -256.8), (41.3, -248.0), 1.0, 2.1, 3.2, 5.0, lit=1)
    for v, sg in ((-247.8, 1), (-227.4, -1)):
        # clear glass from end to end; the stone arches stand inside, so only the thin frames are drawn in front of them
        p, q = ((10.8, v), (40.2, v))[::sg]
        b.m.mat = "glow"
        b.wall(p, q, 4.15, 9.35, GLASS, 0.05)
        b.m.mat = None
        o = v - sg * 0.1
        n, y0, up, thick = 6, 4.2, 4.9, 0.42
        c = (28.0, 6.0, -237.6)
        for i in range(n):  # pointed arches: two arcs, each struck from the other side
            u0, u1 = 16.8 + 23.2 * i / n, 16.8 + 23.2 * (i + 1) / n
            um = (u0 + u1) / 2
            for s, a in ((1, u0), (-1, u1)):
                line = []
                for j in range(7):
                    w = math.pi / 18 * j
                    x = a + (um - a) * 2 * (1 - math.cos(w))
                    y = y0 + up * math.sin(w) / math.sin(math.pi / 3)
                    line.append((x, y))
                inn = [
                    (
                        min(x + thick, um) if s > 0 else max(x - thick, um),
                        max(y0, y - thick * 0.75 * j / 6),
                    )
                    for j, (x, y) in enumerate(line)
                ]
                for (g, y), (h, z), (h2, z2), (g2, y2) in zip(
                    line, line[1:], inn[1:], inn
                ):
                    b.m.poly([(g, y, o), (h, z, o), (h2, z2, o), (g2, y2, o)], STONE, c)
        b.fins(p, q, 4.15, 9.35, 1.45, 0.2, 0.07, DGREY, end=0.05)
        for y in (5.9, 7.6):
            beam(
                b.m,
                (10.8, y, v - sg * 0.17),
                (40.2, y, v - sg * 0.17),
                0.07,
                0.07,
                DGREY,
            )
    # library block and its link, south-east
    b.box(0.8, 13.0, -272.2, -258.8, 5.7, STONE, RWHITE, **k)
    b.box(2.0, 13.0, -258.9, -253.7, 4.0, STONE, RWHITE, **k)
    b.windows((0.8, -272.2), (13.0, -272.2), 4.2, 5.2, 1.5, 1.7, lit=2, end=0.3)
    b.windows((13.0, -272.2), (13.0, -262.0), 4.2, 5.2, 1.5, 1.7, lit=2, end=0.3)
    # bell tower: glass in a white frame, the cross on four legs
    u, v, h, w, T = 14.6, -259.4, 15.2, 0.14, 1.45
    b.m.mat = "glow"
    b.box(u - T + 0.2, u + T - 0.2, v - T + 0.2, v + T - 0.2, h - 0.3, GLASSLT, GLASSLT, y0=B0)  # fmt: skip
    b.m.mat = None
    for a in (-1, 1):
        for c in (-1, 1):
            x, z = u + a * T, v + c * T
            b.post(x - w, x + w, z - w, z + w, B0, h, WHITEST)
            beam(b.m, (x, h, z), (u + a * 0.18, h + 2.2, v + c * 0.18), 0.14, 0.14, WHITEST)  # fmt: skip
    for y in (0.4, 3.3, 6.2, 9.1, 12.0, h - 0.12):
        for a in (-1, 1):
            beam(b.m, (u - T, y, v + a * T), (u + T, y, v + a * T), 0.2, 0.2, WHITEST)
            beam(b.m, (u + a * T, y, v - T), (u + a * T, y, v + T), 0.2, 0.2, WHITEST)
    b.post(u - 0.16, u + 0.16, v - 0.16, v + 0.16, h + 2.1, h + 6.0, WHITEST)
    b.post(u - 0.12, u + 0.12, v - 1.2, v + 1.2, h + 4.4, h + 4.7, WHITEST)
    _curbs(b, ((-38, -224), (-28, -224), (-19, -224), (-37, -251), (-28, -251), (-19, -251)), 6.9)  # fmt: skip
    _curbs(b, ((-4, -206), (9, -202), (10, -209), (-4, -219), (8, -219), (23, -217), (35, -217)), 4.3)  # fmt: skip
    m = BMesh()
    _add(m, b, 1.0)
    return m


def _fence(b, u0, u1, v0, v1, y1=1.9, sw=TIMBER):
    """Open-topped board fence round the bins."""
    t = 0.08
    for r in (
        (u0, u1, v0, v0 + t),
        (u0, u1, v1 - t, v1),
        (u0, u0 + t, v0 + t, v1 - t),
        (u1 - t, u1, v0 + t, v1 - t),
    ):
        b.post(*r, BASE, y1, sw)


def _two_rows(b, runs, w=1.1, pitch=2.8, rows=(0.9, 3.8), lit=4, trim=None):
    for p, q in runs:
        for y in rows:
            b.windows(p, q, y, y + 1.4, w, pitch, lit=lit, trim=trim)


def west():
    m = BMesh()
    # Villa Vianney: the flat-roofed wing, the link and the old mansion
    b = House()
    k = dict(trim=TRIM, trim_h=0.35)
    b.box(-162.0, -149.8, -181.7, -156.9, 8.8, SAND, TAN, **k)
    b.box(-156.2, -149.0, -186.6, -181.6, 7.8, SAND, TAN, **k)
    _two_rows(
        b,
        (
            ((-162.0, -157.1), (-162.0, -181.5)),
            ((-149.8, -181.5), (-149.8, -157.1)),
            ((-149.8, -156.9), (-162.0, -156.9)),
        ),
        1.4,
        3.0,
        (0.8, 3.4, 6.0),
    )
    b.box(-149.7, -147.9, -180.5, -157.5, 3.0, CONC, LROOF, y0=2.7)  # walkway roof
    for v in range(-180, -157, 5):
        b.post(-148.2, -148.0, v, v + 0.2, BASE, 2.7, WHITE)
    A = dict(over=0.5, trim=WHITE)
    b.gable(-162.7, -151.4, -214.3, -186.4, 6.3, 10.3, CREAM, TIMBER, "v", **A)
    b.gable(-157.0, -149.3, -199.0, -189.6, 6.3, 10.1, CREAM, TIMBER, "u", **A)
    b.gable(-163.6, -157.0, -204.4, -197.0, 6.3, 9.6, CREAM, TIMBER, "u", **A)
    b.gable(
        -163.6,
        -157.0,
        -213.8,
        -205.6,
        6.3,
        9.9,
        CREAM,
        TIMBER,
        "u",
        over=0.42,
        trim=WHITE,
    )
    b.box(-151.5, -142.3, -213.0, -208.4, 3.5, CREAM, TAN, **k)
    _two_rows(
        b,
        (
            ((-163.6, -197.0), (-163.6, -204.4)),
            ((-163.6, -205.6), (-163.6, -213.8)),
            ((-162.7, -214.3), (-151.4, -214.3)),
            ((-149.3, -199.0), (-149.3, -189.6)),
            ((-151.4, -208.2), (-151.4, -199.2)),
            ((-162.7, -186.6), (-162.7, -196.8)),
        ),
        1.0,
        2.4,
        trim=WHITE,
        lit=3,
    )
    for u, v in ((-158.2, -190.8), (-160.5, -195.4), (-155.6, -194.2), (-158.8, -207.6)):  # fmt: skip
        b.box(u - 0.5, u + 0.5, v - 0.5, v + 0.5, 11.4, BRICK, CONCD, y0=7.5)
    _add(m, b, 0.26)

    # the building to the south: a flat part, a link and a gabled hall
    b = House()
    b.box(-150.8, -140.6, -238.2, -213.6, 5.0, SAND, TAN, **k)
    b.box(-140.7, -127.2, -231.2, -220.0, 4.9, SAND, TAN, **k)
    b.box(-132.8, -127.2, -220.1, -212.6, 5.0, SAND, TAN, **k)
    b.gable(-127.6, -112.4, -237.8, -212.4, 6.6, 8.8, SAND, TIMBER, "v", over=0.5, trim=WHITE)  # fmt: skip
    b.gable(-131.0, -120.0, -226.6, -221.6, 6.0, 7.5, SAND, TIMBER, "u", over=0.3, trim=WHITE)  # fmt: skip
    b.box(-112.5, -109.6, -222.4, -215.8, 3.0, WHITE, TAN, y0=2.7)
    b.box(-112.5, -109.6, -234.6, -228.4, 3.0, WHITE, TAN, y0=2.7)
    for v in (-222.2, -216.2, -234.4, -228.8):
        b.post(-109.9, -109.7, v, v + 0.2, BASE, 2.7, WHITE)
    _two_rows(
        b,
        (
            ((-112.4, -237.8), (-112.4, -212.4)),
            ((-127.6, -237.8), (-112.4, -237.8)),
            ((-112.4, -212.4), (-127.6, -212.4)),
        ),
        1.3,
        3.2,
    )
    _two_rows(
        b,
        (
            ((-150.8, -213.8), (-150.8, -238.0)),
            ((-150.8, -238.2), (-140.6, -238.2)),
            ((-140.5, -231.2), (-127.8, -231.2)),
        ),
        1.5,
        3.0,
        (1.2,),
    )
    _add(m, b, 0.57)

    # the old gabled house
    b = House()
    b.gable(-124.4, -114.1, -166.9, -139.9, 5.8, 8.5, WHITE, DGREY, "v", over=0.5, trim=WHITE)  # fmt: skip
    b.gable(-127.0, -111.0, -158.4, -149.4, 5.8, 8.65, WHITE, DGREY, "u", over=0.5, trim=WHITE)  # fmt: skip
    _two_rows(
        b,
        (
            ((-127.0, -149.4), (-127.0, -158.4)),
            ((-111.0, -158.4), (-111.0, -149.4)),
            ((-124.4, -166.9), (-114.1, -166.9)),
            ((-114.1, -139.9), (-124.4, -139.9)),
            ((-124.4, -158.6), (-124.4, -166.7)),
            ((-124.4, -140.1), (-124.4, -149.2)),
            ((-114.1, -166.7), (-114.1, -158.6)),
            ((-114.1, -149.2), (-114.1, -140.1)),
        ),
        1.0,
        2.6,
        (0.9, 3.6),
        3,
        GREY,
    )
    b.box(-121.6, -120.8, -146.6, -145.8, 9.0, BRICK, CONCD, y0=6.5)
    _add(m, b, -0.23)

    # garages, the small house, sheds and the fences
    b = House()
    b.hip((-121.3, -191.7, -112.3, -172.9), 2.5, 3.7, CREAM, DGREY, WHITE)  # fmt: skip
    for v in (-190.4, -186.0, -181.6, -177.2):
        b.wall((-121.3, v + 3.2), (-121.3, v), 0.0, 2.2, WHITE, 0.06)
    b.hip((-126.2, -69.5, -117.3, -57.0), 3.4, 5.3, CREAM, TIMBER, WHITE)
    b.gable(-125.6, -117.4, -75.3, -69.6, 2.6, 3.7, CREAM, TIMBER, "u", over=0.3, trim=WHITE)  # fmt: skip
    b.wall((-125.6, -70.6), (-125.6, -74.4), 0.0, 2.1, WHITE, 0.06)
    b.windows((-126.2, -57.2), (-126.2, -69.3), 1.0, 2.2, 1.5, 3.4, lit=2)
    b.windows((-117.3, -69.3), (-117.3, -57.2), 1.0, 2.2, 1.5, 3.4, lit=2)
    b.windows((-117.3, -57.0), (-126.2, -57.0), 1.0, 2.2, 1.3, 3.0, lit=2)
    _fence(b, -160.4, -155.9, -153.3, -150.0)
    _add(m, b, 0.4)
    b = House()
    b.box(-92.1, -68.5, -246.5, -234.1, 2.1, CONCD, TAN)  # low, earth-covered
    _add(m, b, 1.7)
    b = House()
    for u in (-147.0, -144.2, -141.4):
        for v in (-245.4, -241.0):
            b.post(u, u + 0.2, v, v + 0.2, BASE, 2.5, WHITE)
    for i in range(12):
        v = -245.6 + 0.42 * i
        b.post(-147.3, -140.9, v, v + 0.12, 2.5, 2.7, WHITE)
    _add(m, b, 0.52)
    return m


def yard():
    """Garages behind the Pastoral Centre and the two bin fences by the car park."""
    b = Low()
    k = dict(trim=TRIM, trim_h=0.25)
    b.box(-41.0, -32.2, -74.1, -46.8, 3.6, CREAM, TAN, **k)
    b.box(-39.3, -32.6, -44.6, -25.9, 3.0, CREAM, TAN, **k)
    b.box(-39.1, -32.4, -19.9, -11.4, 3.2, CREAM, TAN, **k)
    b.box(-49.8, -41.2, -81.9, -73.9, 3.1, CREAM, TAN, **k)
    for u, v0, v1 in ((-41.0, -73.0, -47.6), (-39.3, -44.0, -26.6)):
        n = int((v1 - v0) / 4.2)
        for i in range(n):
            v = v0 + (v1 - v0) * i / n
            b.wall((u, v + 3.4), (u, v + 0.4), 0.0, 2.5, WHITE, 0.06)
    _fence(b, 32.7, 36.1, -32.9, -28.3)
    _fence(b, 44.8, 53.0, -68.5, -61.3)
    m = BMesh()
    _add(m, b, 0.05)
    return m


def parts():
    return [
        ("br_b269_newman_college", newman()),
        ("br_b269_st_joseph_seminary", seminary()),
        ("br_b269_villa_vianney", west()),
        ("br_b269_garages", yard()),
    ]
