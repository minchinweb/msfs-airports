"""Y78 Yellowhead / Santa Rosa: Alberta 77979-1 (B164), the CN and LRT corridor on one skewed slab over Yellowhead Trail (1978).

Sourced (docs/edmonton-bridges/reference/Y78-yellowhead-santa-rosa, HANDOFF-T2.md):
  * plan (slab edges, retaining walls, service road, three tracks): City of Edmonton 2019 aerial, on a grid along the tracks;
  * heights: 2018 LiDAR, track bed about 659.9 m, Yellowhead 652.0 to 652.7 m under the slab;
  * Alberta Structure-Export.csv: CS (concrete slab), two spans of 20.3 and 20.7 m, 5.3 m clearance, concrete piers.
Assumed (flagged): slab depth 2.1 m (from the clearance), a solid median pier, parapet height, wall thickness, how far the walls run.
"""

import math
import sys

from bridgelib import *
from interchange import _track
from t2lib import BALLAST

CODE, TITLE = "Y78", "Yellowhead / Santa Rosa"
DATUM = 652.00
F = "Y78-yellowhead-santa-rosa"
LAT0, LON0 = 53.57837, -113.4490
MODEL = "br_y78_yellowhead_santa_rosa"
VIEWS = [("a", 285.0, 25.0), ("b", 105.0, 20.0), ("c", 185.0, 60.0)]
UE, UN = 0.6912, 0.7227  # unit vector along the tracks, north-east
# plan points are (a, b): a along the tracks, b to the left (north-west), from the site centre
SW, NW, NE, SE = (-24.4, 20.6), (14.8, 25.6), (38.4, -18.8), (0.2, -23.8)
TOP, DEPTH = 8.05, 2.1  # just clear of the terrain
FOOT = -0.4
PARAPET = 0.9
ROAD = (14.0, 18.0)  # paved service road along the tracks
TRACKS = (8.2, 1.2, -3.6)  # the disused CN track and the two LRT tracks
# The sim's ground lies 2 to 4 m under the slab at its ends and climbs to the track bed only further out: fill of ours carries the bed on
# to there, as wide as the sim's bank (2026-12-29).  Each: slab corner, slab corner, far corner, far corner, height at the far end
FILLS = [
    (NW, NE, (62.0, -13.0), (58.0, 19.0), 7.45),
    (SE, SW, (-36.0, 18.0), (-20.0, -17.0), 7.7),
]
# retaining walls: ((a, b), top, foot), from the slab corner outwards
WALLS = [
    [
        (SW, 8.4, -0.2),
        ((-27.6, 29.6), 7.6, 0.2),
        ((-32.0, 44.0), 7.5, 0.6),
        ((-35.2, 60.0), 7.4, 1.0),
    ],
    [(SE, 7.6, -0.2), ((13.2, -44.0), 6.8, 0.2), ((24.8, -60.0), 6.4, 0.9)],
    [(NW, 8.1, -0.3), ((35.0, 36.0), 8.1, 4.0)],
]

THIS = sys.modules[__name__]


def P(ab, y):
    a, b = ab
    return (a * UE - b * UN, y, a * UN + b * UE)


def on(p, q, b):
    """The point of the line p-q at offset b from the tracks."""
    u = (b - p[1]) / (q[1] - p[1])
    return (p[0] + u * (q[0] - p[0]), b)


def wall(m, p, q, y0, y1, thick, sw):
    """Wall between plan points p and q, `thick` wide about that line; y0 and y1 give its foot and top at p and at q."""
    l = math.dist(p, q)
    da, db = (
        -(q[1] - p[1]) / l * thick / 2,
        (q[0] - p[0]) / l * thick / 2,
    )
    pts = [(p[0] + da, p[1] + db), (q[0] + da, q[1] + db)]
    pts += [(q[0] - da, q[1] - db), (p[0] - da, p[1] - db)]
    lo = [P(c, y) for c, y in zip(pts, (y0[0], y0[1], y0[1], y0[0]))]
    hi = [P(c, y) for c, y in zip(pts, (y1[0], y1[1], y1[1], y1[0]))]
    c = P(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (sum(y0) + sum(y1)) / 4)
    m.poly(hi, sw, c)
    for i in range(4):
        k = (i + 1) % 4
        m.poly([lo[i], lo[k], hi[k], hi[i]], sw, c)


def build():
    fr = Frame(LAT0, LON0)
    m = BMesh()
    y0, y1 = TOP - DEPTH, TOP
    c = P((7.25, 0.9), (y0 + y1) / 2)
    m.poly([P(q, y0) for q in (SW, NW, NE, SE)], CONCD, c)
    for p, q in ((SW, NW), (NW, NE), (NE, SE), (SE, SW)):
        m.poly([P(p, y0), P(q, y0), P(q, y1), P(p, y1)], CONC, c)
    # the top: ballast, with the service road painted in
    s = lambda b: on(SW, SE, b)
    n = lambda b: on(NW, NE, b)
    lo, hi = ROAD
    for ring, sw in (
        ([SW, NW, n(hi), s(hi)], BALLAST),
        ([s(hi), n(hi), n(lo), s(lo)], ASPHALT),
        ([s(lo), n(lo), NE, SE], BALLAST),
    ):
        m.poly([P(q, y1) for q in ring], sw, c)
    for b in TRACKS:
        p, q = P(s(b), 0), P(n(b), 0)
        line = Axis([(p[0], p[2]), (q[0], q[2])])
        _track(m, line, 0.0, line.L, lambda _s: y1, 1)
    for p, q, r, t, far in FILLS:
        near = y1 - 0.03
        c = P(((p[0] + r[0]) / 2, (p[1] + r[1]) / 2), -5.0)
        m.poly([P(p, near), P(q, near), P(r, far), P(t, far)], BALLAST, c)
        for u, v in ((q, r), (p, t)):
            k = 1 if (u[1] > 0) else -1
            foot = [
                P((v[0], v[1] + k * 3.0), far - 1.5),
                P((u[0], u[1] + k * 0.3), near - 7.5),
            ]
            m.poly([P(u, near), P(v, far), *foot], GRASS, c)
        for b in TRACKS:
            e0, e1 = P(on(p, q, b), 0), P(on(r, t, b), 0)
            line = Axis([(e0[0], e0[2]), (e1[0], e1[2])])
            _track(
                m,
                line,
                0.0,
                line.L,
                lambda s, line=line: near + (far - near) * s / line.L,
                1,
            )
    # parapets on the open edges, a little inside them
    for p, q in ((SW, NW), (SE, NE)):
        d = -0.2 if p is SW else 0.2
        wall(
            m,
            (p[0], p[1] + d),
            (q[0], q[1] + d),
            (y1 - 0.02,) * 2,
            (y1 + PARAPET,) * 2,
            0.35,
            CONC,
        )
    # abutment walls just inside the slab ends, and the pier in Yellowhead's median
    mid = lambda p, q, u: (p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1]))
    for u, th, sw in ((0.02, 0.8, CONC), (0.98, 0.8, CONC), (0.495, 0.9, CONC)):
        a, b = mid(SW, NW, u), mid(SE, NE, u)
        a, b = mid(a, b, 0.015), mid(a, b, 0.985)
        wall(m, a, b, (FOOT,) * 2, (y0 + 0.03,) * 2, th, sw)
    for w in WALLS:
        for (p, tp, fp), (q, tq, fq) in zip(w, w[1:]):
            wall(m, p, q, (fp, fq), (tp, tq), 0.5, CONC)
    p, q = P(s(TRACKS[1]), 0), P(n(TRACKS[1]), 0)
    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[(MODEL, m)],
        frame=fr,
        axis=Axis([(p[0], p[2]), (q[0], q[2])]),
        views=VIEWS,
        preview=dict(span=150.0),
    )
