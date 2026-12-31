"""A single-point interchange on one wide slab over a walled trench road: Y75 97 Street, Y76 82 Street and Y77 Wayne Gretzky Drive
over Yellowhead Trail.

The site module gives the trench centre line (west to east), the deck's curved edges off its centre point (LAT0, LON0), and the wall rim
and foot heights against the distance from that point.
"""

import math

from bridgelib import *


def build(S):
    """build() result for the site module S (constants as in site_y75.py)."""
    HALF, CARRIAGE = S.HALF, S.CARRIAGE

    def _edge(v, bow):
        """Extra deck length at v off the trench centre line: 0 at mid-span, `bow` at the walls (half ellipse)."""
        return bow * (1.0 - math.sqrt(max(0.0, 1.0 - (v / HALF) ** 2)))

    fr = Frame(S.LAT0, S.LON0)
    ax = fr.axis(S.TRENCH)  # s along Yellowhead eastward, t left (north) positive
    street = fr.axis(find_way(S.F, S.STREET))
    c = project(ax, 0.0, 0.0, samples=4000)[0]  # deck centre
    m = BMesh()
    y1, y0 = S.TOP, S.TOP - S.DEPTH

    def cross_s(t, v):
        """Station on the street line, at offset t, that lies v off the trench centre line."""
        a, b = (project(ax, *street.en(s, t))[1] for s in (0.0, street.L))
        return street.L * (v - a) / (b - a)

    def kerb(t, v):
        """Trench station of the street's kerb line t, v off the trench centre line."""
        return project(ax, *street.en(cross_s(t, v), t), samples=4000)[0]

    # deck: strips across the span, narrower towards the walls where the curved edges turn fastest
    n = 20
    vs = [HALF * math.sin(math.pi / 2 * (2 * i / n - 1)) for i in range(n + 1)]
    rows = [
        (v, c + S.UW - _edge(v, S.BOW[0]), c + S.UE + _edge(v, S.BOW[1])) for v in vs
    ]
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
                ax.p3(p - 0.15 * out, va, y1 + S.PARAPET / 2),
                ax.p3(q - 0.15 * out, vb, y1 + S.PARAPET / 2),
                S.PARAPET,
                0.3,
                CONC,
            )

    # trench walls, their rim falling with the ground away from the deck, and the median barrier
    dk0, dk1 = c + S.UW - S.BOW[0], c + S.UE + S.BOW[1]
    lo, hi = dk0 - S.WALL_OUT, dk1 + S.WALL_OUT
    rim_at, foot_at = profile(S.RIM), profile(S.FOOT)
    rim = lambda s: rim_at(s - c)
    foot = lambda s: foot_at(s - c)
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
                lambda s: rim(s) + S.PARAPET,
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
            ribbon(m, ax, s - 0.4, s + 0.4, t0, t1, foot, y0 - 0.02, CONCD)
    ribbon(m, ax, lo, hi, -0.3, 0.3, foot, lambda s: foot(s) + 1.2, CONC, step=15.0)

    # the street's lane lines
    s0 = max(cross_s(t, -HALF) for t in CARRIAGE)
    s1 = min(cross_s(t, HALF) for t in CARRIAGE)
    lane_dashes(m, street, s0, s1, *CARRIAGE, S.LANES, y1)

    # the sim carries the street over the trench as solid ground, which comes up through the slab.  Lower it only
    # to just under the slab's top, clear of the walls and of the open ends: down at the road's level it pulled the streets beside the trench down too (2026-12-29)
    from shapely.geometry import Polygon, box

    f = (HALF - 2.5) / HALF
    lid = Polygon(
        [(c + S.UW + 8.0, v * f) for v in (-HALF, HALF)]
        + [(c + S.UE - 8.0, v * f) for v in (HALF, -HALF)]
    ).buffer(0)
    extra, k = [], math.ceil((dk1 - dk0) / 12.0)
    for i in range(k):
        sa, sb = (dk0 + (dk1 - dk0) * (i + j) / k for j in (0, 1))
        g = lid.intersection(box(sa, -HALF, sb, HALF))
        for q in getattr(g, "geoms", [g]):
            if q.area > 5.0:
                ring = list(q.exterior.coords)[:-1]
                ring = ring if q.exterior.is_ccw else ring[::-1]
                extra.append(
                    (
                        "flatten",
                        "%s street ground under the slab %d" % (S.CODE, len(extra) + 1),
                        round(S.DATUM + y1 - 0.4, 2),
                        [fr.ll(*ax.en(*p)) for p in ring],
                    )
                )

    return dict(
        code=S.CODE,
        title=S.TITLE,
        lat0=S.LAT0,
        lon0=S.LON0,
        alt=S.DATUM,
        parts=[(S.MODEL, m)],
        frame=fr,
        axis=street,
        terrain_extra=extra,
        views=S.VIEWS,
        preview=dict(span=190.0),
    )
