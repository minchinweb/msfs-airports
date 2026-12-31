"""F256 100 Street Funicular (2018) with the Frederick G. Todd Lookout footbridge and the urban stair.
NOTES.md: one glass cabin on two rails on a steel beam on screw piles, track way 490235928 (64.0 m plan), 66.0 m at 23.5 degrees
(DIALOG); terrain drop 24.6 m (663.04 to 638.46); urban stair 6 m wide with Kebony treads beside it; footbridge 50 m main span + 19.4 m
+ 19 m lookout cantilever, two weathering-steel girders, precast deck, timber-slat-clad sides, one round concrete pier, glass elevator
shaft.  Datum (y = 0) is the footbridge deck, 637.74 m (2018 DSM median); river 613.74 m.
"""

import math

from bridgelib import *

CODE, TITLE = "F256", "100 Street Funicular and footbridge"
RIVER = 637.74
F = "F256-funicular"
TOP_Y, BOT_Y = 663.04 - 637.74, 638.46 - 637.74


PROM = (
    2.4,
    1.3,
)  # the promenade's level at the foot of the stair and at the footbridge (2018 DSM)


def promenade(m, fr):
    """The wooden walk from the foot of the stair and track to the footbridge, on piles, with its two concrete landings (2019 aerial)."""
    pt = lambda x, y: fr.en(*Frame(53.5394, -113.4880).ll(x, y))
    foot = [pt(*p) for p in ((-61, -6), (-56, -10), (-45, 2), (-50, 3.5))]
    head = [pt(*p) for p in ((-13, 27), (-5, 32), (0.6, 26), (-4.6, 20))]
    prism(m, foot, PROM[0] - 2.5, PROM[0], CONC)
    prism(m, head, PROM[1] - 0.6, PROM[1], CONC)
    ax = Axis([pt(-47.4, 2.8), pt(-9.0, 26.4)])
    y = lambda s: PROM[0] + (PROM[1] - PROM[0]) * s / ax.L - 0.03
    ribbon(m, ax, 0.0, ax.L, -2.4, 2.4, lambda s: y(s) - 0.35, y, TIMBER, step=8.0)
    railing(m, ax, 0.0, ax.L, -2.3, y)
    for i in range(int(ax.L // 6) + 1):
        for t in (-2.0, 2.0):
            s = 0.5 + 6 * i
            beam(
                m, ax.p3(s, t, y(s) - 3.0), ax.p3(s, t, y(s) - 0.36), 0.25, 0.25, DGREY
            )


def build():
    lat0, lon0 = 53.539305, -113.487472
    fr = Frame(lat0, lon0)
    m = BMesh()
    # funicular
    ft = fr.axis(find_way(F, 490235928))
    L = ft.L
    # lifted up to 1.2 m at the top: the upper part sat inside the sim's slope and trees (the exclusion polygon clears the trees)
    yf = lambda s: TOP_Y - (TOP_Y - BOT_Y) * s / L + 1.2 * (1 - s / L)
    ribbon(
        m,
        ft,
        0.0,
        L,
        -0.9,
        0.9,
        lambda s: yf(s) - 0.7,
        lambda s: yf(s) - 0.1,
        DGREY,
        step=64.0,
    )
    for t in (-0.6, 0.6):
        ribbon(
            m,
            ft,
            0.0,
            L,
            t - 0.05,
            t + 0.05,
            lambda s: yf(s) - 0.1,
            lambda s: yf(s) + 0.05,
            RAILSTEEL,
            step=64.0,
        )
    for i in range(int(L // 6) + 1):
        s = 1 + i * 6
        for t in (-0.7, 0.7):
            beam(m, ft.p3(s, t, yf(s) - 3.0), ft.p3(s, t, yf(s) - 0.7), 0.3, 0.3, DGREY)
    a, b = 24.0, 27.0  # glass cabin 3 m x 2.2 m on the slope
    beam(m, ft.p3(a, 0, yf(a) + 0.5), ft.p3(b, 0, yf(b) + 0.5), 2.2, 0.3, DGREY)
    beam(m, ft.p3(a, 0, yf(a) + 1.9), ft.p3(b, 0, yf(b) + 1.9), 2.1, 2.1, GLASSLT)
    prism(
        m,
        [ft.en(-1, -4), ft.en(-1, 4), ft.en(9, 4), ft.en(9, -4)],
        TOP_Y + 4.1,
        TOP_Y + 4.4,
        DGREY,
    )  # upper canopy
    for s, t in ((-0.7, -3.6), (-0.7, 3.6), (8.7, -3.6), (8.7, 3.6)):
        beam(m, ft.p3(s, t, TOP_Y + 0.8), ft.p3(s, t, TOP_Y + 4.1), 0.2, 0.2, DGREY)
    # urban stair: two mapped runs, falling with the hill
    s1, s2 = fr.axis(find_way(F, 533867743)), fr.axis(find_way(F, 1301170658))
    tot = s1.L + 3.9 + s2.L
    ys = lambda s: TOP_Y - 0.1 - (TOP_Y - 0.1 - PROM[0]) * s / tot
    s12 = Axis([s1.en(s1.L), s2.en(0.0)])  # the landing between the two runs
    ribbon(
        m, s12, 0.0, s12.L, -3.6, 3.6, ys(s1.L) - 0.45, ys(s1.L) - 0.05, CONC, step=8.0
    )
    promenade(m, fr)
    ribbon(
        m,
        s1,
        0.0,
        s1.L,
        -3.0,
        3.0,
        lambda s: ys(s) - 0.4,
        lambda s: ys(s),
        TIMBER,
        step=8.0,
    )
    ribbon(
        m,
        s2,
        0.0,
        s2.L,
        -3.0,
        3.0,
        lambda s: ys(s + s1.L + 3.9) - 0.4,
        lambda s: ys(s + s1.L + 3.9),
        TIMBER,
        step=8.0,
    )
    # footbridge
    n0 = len(m.pos)
    fb = fr.axis(find_way(F, 533867748))
    Lb = fb.L
    ribbon(
        m, fb, 0.0, Lb, -1.9, 1.9, -1.5, -0.1, RUST, step=10.0
    )  # two weathering-steel girders + precast deck
    ribbon(m, fb, 0.0, Lb, -1.9, 1.9, -0.25, 0.0, CONC, step=10.0)
    for t in (-1.9, 1.9):
        ribbon(
            m, fb, 0.0, Lb, t - 0.05, t + 0.05, 0.0, 1.35, TIMBER, step=10.0
        )  # timber-slat-clad sides
    for t in (-1.5, 1.5):
        ribbon(m, fb, 0.0, Lb, t - 0.03, t + 0.03, 1.35, 1.4, RAILSTEEL, step=10.0)
    # its west end is up at the promenade's level (2018 DSM), easing down over 40 m
    e0, n0_ = fb.en(0.0)
    m.pos[n0:] = [
        (
            p[0],
            p[1] + PROM[1] * max(0.0, 1 - math.dist((p[0], p[2]), (e0, n0_)) / 40),
            p[2],
        )
        for p in m.pos[n0:]
    ]
    e, n = fb.en(52.0, 0.0)
    cyl(m, e, n, 1.0, 1.1, -13.0, -1.5, CONC, n=16)  # round concrete pier
    e, n = fb.en(Lb - 21.0, 0.0)
    for dx, dz in (
        (-1.6, -1.6),
        (1.6, -1.6),
        (1.6, 1.6),
        (-1.6, 1.6),
    ):  # steel-framed glass elevator shaft
        beam(m, (e + dx, -19.0, n + dz), (e + dx, 3.4, n + dz), 0.25, 0.25, DGREY)
    prism(
        m,
        [
            (e - 1.6, n - 1.6),
            (e + 1.6, n - 1.6),
            (e + 1.6, n + 1.6),
            (e - 1.6, n + 1.6),
        ],
        -19.0,
        3.2,
        GLASSLT,
    )
    prism(
        m,
        [
            (e - 1.9, n - 1.9),
            (e + 1.9, n - 1.9),
            (e + 1.9, n + 1.9),
            (e - 1.9, n + 1.9),
        ],
        3.2,
        3.5,
        DGREY,
    )
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=RIVER,
        parts=[("br_f256_funicular", m)],
        frame=fr,
        axis=fb,
    )
