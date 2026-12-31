"""R322 CN bridge west of Scotford (late 1980s): CN Vegreville Subdivision over the North Saskatchewan River, single track.
Reference: docs/edmonton-bridges/reference/R322-cn-scotford/ (NOTES.md has the measurements).

Six simple deck-plate-girder spans on five concrete piers, a ballasted concrete deck with a walkway and railing on each side.
Measured: axis from OSM way 23630974, moved 0.5 m south to the deck centre in the 2018 LiDAR; rail level, water level and ground from
the LiDAR; deck ends (12.3 and 293.2 m), wingwall ends, and the refuge platforms from Esri World Imagery; six equal spans of 46.8 m
(piers within about 1 m of the LiDAR returns and of the imagery, corrected for relief displacement).
Scaled from two aerial photographs, cameras solved from the pier stations: girder depth 3.1 m, cap 1.85 m, plinth top 6.8 m above
the water, and the plan sizes of cap, shaft and plinth (from their outlines).
Assumed: girder spacing, bracing, stiffeners, ballast depth, footings.
s = 0 at the east end of the OSM way, t positive = south.  Datum 596.60 m: the 2018 LiDAR water surface.
"""

import math

from bridgelib import *
from t2lib import *

CODE, TITLE = "R322", "CN bridge west of Scotford"
DATUM = 596.60
F, WAY = "R322-cn-scotford", 23630974
T_OFF = 0.5  # deck centre against the OSM line (LiDAR), + = south
S0, S1 = 12.3, 293.2  # deck ends at the abutment joints (imagery)
W0, W1 = 1.4, 305.5  # wingwall ends (imagery)
NSPAN = 6
RAIL = [(0.0, 620.45), (75.0, 620.72), (150.0, 620.85), (225.0, 621.05), (306.0, 621.25)]  # fmt: skip
HALF = 3.0  # half deck width (LiDAR 6.1 m, imagery 5.7 m)
WALK, FASCIA = 0.25, 0.55  # walkway top below the rail; deck edge depth
DEPTH, BEARING = 3.1, 0.5
CAP_H, PLINTH = 1.85, 6.8
TG = 2.35  # girder offset, ASSUMED
CAP, SHAFT, BASE = (1.2, 2.9), (0.85, 2.3), (1.2, 3.5)  # half thickness, half length
GROUND_END = 18.8  # bare earth at both abutment joints (LiDAR, 1 m steps)
REFUGE = [(34.0, -1), (79.0, 1), (126.5, -1), (173.5, 1), (220.7, -1), (268.5, 1)]
STEELW, PIER, RAILING = RUST, PIERBEIGE, GREY


def stadium(ax, s, hs, ht, n=6):
    """Pier plan: a rectangle with half-round ends, `hs` half thickness along the track, `ht` half length across it."""
    c = ht - hs
    pts = []
    for sg in (1, -1):
        for i in range(n + 1):
            a = math.pi * i / n
            pts.append(ax.en(s + sg * hs * math.cos(a), sg * (c + hs * math.sin(a))))
    return pts


def _pier(m, ax, s, seat, ground):
    foot = min(-4.0, ground - 1.5)
    prism(m, stadium(ax, s, *BASE), foot, PLINTH, PIER)
    prism(m, stadium(ax, s, *SHAFT), PLINTH - 0.1, seat - CAP_H + 0.1, PIER)
    prism(m, stadium(ax, s, *CAP), seat - CAP_H, seat, PIER)
    # steel nosing on the upstream (south) end of the plinth
    hs, ht = BASE[0] + 0.05, BASE[1] + 0.05
    arc = [
        (hs * math.cos(a), ht - hs + hs * math.sin(a))
        for a in (math.pi * i / 6 for i in range(1, 6))
    ]
    inner = ax.en(s, ht - hs)
    for (a0, b0), (a1, b1) in zip(arc[:-1], arc[1:]):
        p, q = ax.en(s + a0, b0), ax.en(s + a1, b1)
        m.poly(
            [(p[0], foot, p[1]), (q[0], foot, q[1]),
             (q[0], PLINTH - 0.4, q[1]), (p[0], PLINTH - 0.4, p[1])],
            RUST, (inner[0], PLINTH / 2, inner[1]),
        )  # fmt: skip


def _span(m, ax, a, b, top):
    """One simple span: two girders with flanges, end stiffeners, cross frames and bottom bracing.  top(s) = top of the steel."""
    a, b = a + 0.12, b - 0.12
    bot = lambda s: top(s) - DEPTH
    for t in (-TG, TG):
        ribbon(m, ax, a, b, t - 0.05, t + 0.05, lambda s: bot(s) + 0.02, top, STEELW)
        for y0, y1 in ((0.0, 0.07), (DEPTH - 0.07, DEPTH - 0.02)):
            ribbon(
                m, ax, a, b, t - 0.3, t + 0.3, lambda s: bot(s) + y0,
                lambda s: bot(s) + y1, STEELW,
            )  # fmt: skip
        for s in (a + 0.12, a + 0.75, b - 0.75, b - 0.12):  # bearing stiffeners
            ribbon(
                m, ax, s - 0.04, s + 0.04, t - 0.27, t + 0.27,
                lambda q: bot(q) + 0.08, lambda q: bot(q) + DEPTH - 0.08, STEELW,
            )  # fmt: skip
        for s in (a + 0.45, b - 0.45):  # bearing blocks
            ribbon(
                m, ax, s - 0.3, s + 0.3, t - 0.35, t + 0.35,
                lambda q: bot(q) - BEARING - 0.05, lambda q: bot(q) - 0.01, BLACKST,
            )  # fmt: skip
    n = 8
    S = [a + 0.45 + (b - a - 0.9) * i / n for i in range(n + 1)]
    for i, s in enumerate(S):
        y0, y1 = bot(s) + 0.3, top(s) - 0.35
        for y in (y0, y1):
            beam(m, ax.p3(s, -TG, y), ax.p3(s, TG, y), 0.2, 0.2, STEELW)
        beam(m, ax.p3(s, -TG, y0), ax.p3(s, TG, y1), 0.15, 0.15, STEELW)
        beam(m, ax.p3(s, -TG, y1), ax.p3(s, TG, y0), 0.15, 0.15, STEELW)
        if i < n:
            x_brace(m, ax, s, S[i + 1], -TG, TG, y0 + 0.12, 0.12, 0.12, STEELW)


def _track(m, ax, rail):
    walk = lambda s: rail(s) - WALK
    under = lambda s: walk(s) - FASCIA
    # ballast trough: slab, walkways, ballast, ties and rails
    ribbon(
        m, ax, S0, S1, -1.68, 1.68, under, lambda s: under(s) + 0.2, CONCD, step=47.0
    )
    for sg in (-1, 1):
        lo, hi = sorted((sg * 1.7, sg * HALF))
        ribbon(m, ax, S0, S1, lo, hi, under, walk, CONC, step=47.0)
        railing(
            m, ax, W0, W1, sg * (HALF - 0.1), walk, h=1.1, post_step=2.4,
            sw_post=RAILING, rails=2, step=47.0, post_w=0.08,
        )  # fmt: skip
    ribbon(
        m, ax, W0 - 1.0, W1 + 1.0, -1.7, 1.7, lambda s: rail(s) - 0.7,
        lambda s: rail(s) - 0.2, BALLAST, step=47.0,
    )  # fmt: skip
    n = int((W1 - W0) / 0.9)
    for i in range(n):
        s = W0 + 0.5 + i * 0.9
        ribbon(
            m, ax, s - 0.12, s + 0.12, -1.3, 1.3, lambda q: rail(q) - 0.25,
            lambda q: rail(q) - 0.15, TIMBER, caps=True,
        )  # fmt: skip
    for t in (-0.7525, 0.7525):
        ribbon(
            m, ax, W0 - 1.0, W1 + 1.0, t - 0.04, t + 0.04,
            lambda s: rail(s) - 0.17, rail, RAILSTEEL, step=47.0,
        )  # fmt: skip
    # refuge platforms outside the railing
    for s, sg in REFUGE:
        a, b = sorted((sg * (HALF + 0.02), sg * (HALF + 0.95)))
        ribbon(
            m, ax, s - 0.85, s + 0.85, a, b, lambda q: walk(q) - 0.12,
            lambda q: walk(q) - 0.03, RAILING,
        )  # fmt: skip
        y = walk(s)
        for h in (0.6, 1.1):
            for s2 in (s - 0.85, s + 0.85):
                beam(m, ax.p3(s2, a, y + h), ax.p3(s2, b, y + h), 0.08, 0.08, RAILING)
            t = b if sg > 0 else a
            beam(m, ax.p3(s - 0.85, t, y + h), ax.p3(s + 0.85, t, y + h), 0.08, 0.08, RAILING)  # fmt: skip
        for s2 in (s - 0.85, s + 0.85):
            t = b if sg > 0 else a
            beam(m, ax.p3(s2, t, y), ax.p3(s2, t, y + 1.1), 0.08, 0.08, RAILING)


def _abutment(m, ax, joint, wing, rail, seat):
    """Seat block under the girder ends, back wall, and wingwalls whose foot rises with the embankment."""
    sg = 1 if wing > joint else -1
    span = lambda a, b: (min(a, b), max(a, b))
    top = lambda s: rail(s) - WALK
    a, b = span(joint - sg * 1.0, joint + sg * 0.6)
    ribbon(m, ax, a, b, -HALF, HALF, GROUND_END - 2.0, seat, CONC)
    a, b = span(joint + sg * 0.02, joint + sg * 0.55)
    ribbon(
        m, ax, a, b, 0.02 - HALF, HALF - 0.02, lambda s: seat(s) - 0.02,
        lambda s: rail(s) - 0.72, CONC,
    )  # fmt: skip
    a, b = span(joint + sg * 0.05, wing)
    k = lambda s: abs(s - joint) / abs(wing - joint)
    foot = lambda s: (seat(joint) - 1.5) * (1 - k(s)) + (top(wing) - 1.2) * k(s)
    for q in (-1, 1):
        lo, hi = sorted((q * (HALF - 0.4), q * (HALF + 0.03)))
        ribbon(m, ax, a, b, lo, hi, foot, top, CONC, step=4.0)
        lo, hi = sorted((q * 1.7, q * (HALF - 0.4)))  # gravel beside the track
        ribbon(
            m, ax, a, b, lo, hi, lambda s: rail(s) - 0.72, lambda s: rail(s) - 0.3,
            BALLAST,
        )  # fmt: skip


def layout():
    nodes = find_way(F, WAY)
    fr0 = Frame(*nodes[0])
    ax0 = fr0.axis(nodes)
    lat0, lon0 = fr0.ll(*ax0.en(ax0.L / 2, T_OFF))
    fr = Frame(lat0, lon0)
    osm = fr.axis(nodes)
    ax = Axis([osm.en(0.0, T_OFF), osm.en(osm.L, T_OFF)])
    rail = profile([(s, y - DATUM) for s, y in RAIL])
    piers = [S0 + (S1 - S0) * i / NSPAN for i in range(1, NSPAN)]
    return fr, ax, lat0, lon0, rail, piers


def build():
    fr, ax, lat0, lon0, rail, piers = layout()
    ground = ground_fn(F, WAY, DATUM, False, ax.L)
    steel = lambda s: rail(s) - WALK - FASCIA
    seat = lambda s: steel(s) - DEPTH - BEARING
    m = BMesh()
    ends = [S0, *piers, S1]
    for a, b in zip(ends[:-1], ends[1:]):
        _span(m, ax, a, b, steel)
    for s in piers:
        _pier(m, ax, s, seat(s), ground(s))
    _abutment(m, ax, S0, W0, rail, seat)
    _abutment(m, ax, S1, W1, rail, seat)
    _track(m, ax, rail)
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=DATUM,
        parts=[("br_r322_cn_scotford", m)],
        frame=fr,
        axis=ax,
    )
