"""Y70 Yellowhead / 97 Street: Alberta 79365-1, a single-point interchange on one wide slab over the walled Yellowhead trench (1982).

Sourced (docs/edmonton-bridges/reference/Y70-yellowhead-97-street NOTES.md, HANDOFF-T2.md):
  * Alberta Structure-Export.csv: one span of 27.9 m, gross deck width 64 m, clear roadway 29.3 m, precast concrete deck;
  * plan of the trench walls and the curved deck edges: City of Edmonton 2019 aerial;
  * heights: 2018 LiDAR, deck and streets about 667.0 m, Yellowhead about 660.7 m under the deck, trench rim 666.4 m at 120 m;
  * flat soffit, no centre pier, wall pilasters, median barrier: street photo mly-745235496167468.
Assumed (flagged): slab depth 1.0 m (leaves about 5.3 m clear), pilaster size and spacing, parapet height, wall length modelled (45 m
past the deck each way), the lane lines; the left-turn paths, traffic islands, signals and sign gantries are left out.
"""

import math
import sys

from bridgelib import *

CODE, TITLE = "Y70", "Yellowhead / 97 Street"
DATUM = 660.00
F = "Y70-yellowhead-97-street"
STREET = 472577432  # 97 Street deck way
TRENCH = [  # trench centre line, west to east (2019 aerial)
    (53.5814391, -113.4931790),
    (53.5814117, -113.4910653),
]
LAT0, LON0 = 53.5814254, -113.4921222
HALF = 13.95  # half the 27.9 m span: the wall faces
UW, UE = -26.2, 25.8  # deck edges at mid-span, off the trench centre point
BOW = 12.3  # how much further out the edges are at the walls (half ellipse)
TOP, DEPTH = 7.08, 1.0  # deck top 667.08 m, just clear of the street terrain
ROAD = 0.65  # Yellowhead under the deck
WALL_OUT = 45.0  # walls past the deck ends
PARAPET = 0.8
CARRIAGE = (-16.0, 12.5)  # 97 Street asphalt, right of way 472577432 negative
MODEL = "br_y70_yellowhead_97_street"
VIEWS = [("a", 250.0, 25.0), ("b", 120.0, 20.0), ("c", 185.0, 60.0)]


def _edge(v):
    """Extra deck length at v off the trench centre line: 0 at mid-span, BOW at the walls."""
    return BOW * (1.0 - math.sqrt(max(0.0, 1.0 - (v / HALF) ** 2)))


def build():
    fr = Frame(LAT0, LON0)
    ax = fr.axis(TRENCH)  # s along Yellowhead eastward, t left (north) positive
    street = fr.axis(find_way(F, STREET))
    c = ax.L / 2
    m = BMesh()
    y1, y0 = TOP, TOP - DEPTH

    def cross_s(t, v):
        """Station on the street line, at offset t, that lies v off the trench centre line."""
        a, b = (project(ax, *street.en(s, t))[1] for s in (0.0, street.L))
        return street.L * (v - a) / (b - a)

    def kerb(t, v):
        """Trench station of the 97 Street kerb line t, v off the trench centre line."""
        return project(ax, *street.en(cross_s(t, v), t), samples=4000)[0]

    # deck: strips across the span, narrower towards the walls where the curved edges turn fastest
    n = 20
    vs = [HALF * math.sin(math.pi / 2 * (2 * i / n - 1)) for i in range(n + 1)]
    rows = [(v, c + UW - _edge(v), c + UE + _edge(v)) for v in vs]
    centre = ax.p3(c, 0.0, (y0 + y1) / 2)
    for (va, a0, a1), (vb, b0, b1) in zip(rows, rows[1:]):
        (ka0, ka1), (kb0, kb1) = (
            [kerb(k, v) for k in reversed(CARRIAGE)] for v in (va, vb)
        )
        for y, sw, p0, p1, q0, q1 in (
            (y0, CONCD, a0, a1, b0, b1),
            (y1, CONC, a0, ka0, b0, kb0),
            (y1, ASPHALT, ka0, ka1, kb0, kb1),
            (y1, CONC, ka1, a1, kb1, b1),
        ):
            quad = [
                ax.p3(p0, va, y),
                ax.p3(p1, va, y),
                ax.p3(q1, vb, y),
                ax.p3(q0, vb, y),
            ]
            m.poly(quad, sw, centre)
        for p, q, out in ((a0, b0, -1), (a1, b1, 1)):
            m.poly(
                [
                    ax.p3(p, va, y0),
                    ax.p3(q, vb, y0),
                    ax.p3(q, vb, y1),
                    ax.p3(p, va, y1),
                ],
                CONC,
                centre,
            )
            beam(  # parapet on the curved edge
                m,
                ax.p3(p - 0.15 * out, va, y1 + PARAPET / 2),
                ax.p3(q - 0.15 * out, vb, y1 + PARAPET / 2),
                PARAPET,
                0.3,
                CONC,
            )

    # trench walls, their rim falling with the ground away from the deck, and the median barrier
    lo, hi = c + UW - BOW - WALL_OUT, c + UE + BOW + WALL_OUT
    rim = lambda s: 6.95 - 0.005 * max(0.0, abs(s - c) - 30.0)
    foot = lambda s: 0.3 + 0.022 * max(0.0, abs(s - c) - 45.0)
    dk0, dk1 = c + UW - BOW, c + UE + BOW
    for sd in (-1, 1):
        t0, t1 = sorted((sd * HALF, sd * (HALF + 0.6)))
        for a, b, top in ((lo, dk0, rim), (dk0, dk1, y0 + 0.02), (dk1, hi, rim)):
            ribbon(m, ax, a, b, t0, t1, foot, top, CONC, step=15.0)
        for a, b in ((lo, dk0), (dk1, hi)):  # parapet on the open walls
            ribbon(
                m,
                ax,
                a,
                b,
                *sorted((sd * (HALF + 0.1), sd * (HALF + 0.4))),
                rim,
                lambda s: rim(s) + PARAPET,
                CONC,
                step=15.0,
            )
        # the slab's bearing strip over each wall
        t0, t1 = sorted((sd * HALF, sd * (HALF + 1.2)))
        ribbon(m, ax, dk0, dk1, t0, t1, y0 + 0.05, y1 - 0.02, CONC, step=20.0)
        k = int((dk1 - dk0) / 5.5)
        for i in range(k + 1):  # pilasters under the deck
            s = dk0 + 1.0 + (dk1 - dk0 - 2.0) * i / k
            t0, t1 = sorted((sd * (HALF - 0.35), sd * (HALF + 0.05)))
            ribbon(m, ax, s - 0.4, s + 0.4, t0, t1, 0.3, y0 - 0.02, CONCD)
    ribbon(m, ax, lo, hi, -0.3, 0.3, foot, lambda s: foot(s) + 1.2, CONC, step=15.0)

    # 97 Street lane lines
    s0 = max(cross_s(t, -HALF) for t in CARRIAGE)
    s1 = min(cross_s(t, HALF) for t in CARRIAGE)
    lane_dashes(m, street, s0, s1, *CARRIAGE, 8, y1)

    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[(MODEL, m)],
        frame=fr,
        axis=street,
        views=VIEWS,
        preview=dict(span=190.0),
    )
