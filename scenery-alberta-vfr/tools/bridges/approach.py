"""Road approaches that carry a bridge deck on into the hill.

The decks are built for the raised run of an OSM way only.  The sim's terrain around them is the 2018 LiDAR / older ground, so at the
abutment the deck either hangs over a drop or stops against the slope and the road "drops" out of the model.  approach() continues the
road from the deck end: it follows the connecting OSM ways when there are any (else straight on), starts at deck height, moves at most
GRADE towards the LiDAR bare earth and fills the gap with a 2:1 grass slope, no higher than SIDE, over a wall.  Once it has reached the
ground it holds there for `hold` metres, then dives under the sim's own ground and road.  Needs numpy + Pillow (lidar_pil.Grid).
"""

import json
import math

from bridgelib import (  # noqa: F401
    ASPHALT,
    CONC,
    CONCD,
    GRASS,
    ROOT,
    WHITE,
    YELLOWR,
    Axis,
    find_way,
    profile,
)
from lidar_pil import Grid

REF = ROOT / "docs/edmonton-bridges/reference"
GRADE = 0.06  # m/m, steepest the road moves towards the ground
STEP = 4.0
SLOPE = 2.0  # embankment side slope (horizontal : vertical)
SIDE = 2.5  # m, highest slope; a retaining wall holds the rest
FILL, HOLD, DIVE, UNDER = (
    0.6,
    20.0,
    25.0,
    0.6,
)  # as in interchange.py: near the deck only, then the road dives into the ground
CREST = 1.5  # m, most that a deck end is raised


def crest(v, grade, goal, room):
    """How far to raise a deck end (level v) so the bridge is the high point: its approach then never climbs above the deck, except as far
    as the deck's own grade (outwards) or the ground beyond really climbs (William, 2026-12-29).  goal(d): the level the road needs d metres
    out, to stay above the ground; room: metres of road there.  Returns (lift, climb).
    """
    climb = max(0.0, min(GRADE, grade))
    if room >= 60.0:
        # 2 % less than the ground climbs: followed all the way, a road that climbs 3 % still looked like a hump (Z506, in the sim)
        climb = max(
            climb, min(GRADE, (goal(60.0) - goal(HOLD + 6.0)) / (54.0 - HOLD)) - 0.02
        )
    need = max(goal(d) - climb * d for d in range(0, int(HOLD) + 7, 2) if d <= room)
    return min(CREST, max(0.0, need - v)), climb


SKIP = (
    "path",
    "sidewalk",
    "walkway",
    "cycleway",
    "stair",
    "footway",
    "bike",
    "steps",
    "trail",
    "stub",
    "link_ped",
    "pedestrian",
    "rail",
    "lrt",
    "track",
)
_grids = {}
_ways = {}


def _grid(folder):
    if folder not in _grids:
        _grids[folder] = Grid(REF / folder / "elevation/dtm-2018-1m.tif")
    return _grids[folder]


def _all_ways(folder):
    """[(osm id, part, nodes)] of every open road-like way in the site's geometry.json."""
    if folder in _ways:
        return _ways[folder]
    out, stack = [], [json.load(open(REF / folder / "geometry.json", encoding="utf-8"))]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            if (
                "osm_way" in o
                and isinstance(o.get("nodes"), list)
                and len(o["nodes"]) > 1
            ):
                nd = [tuple(p) for p in o["nodes"]]
                part = str(o.get("part", "")).lower()
                if nd[0] != nd[-1] and not any(k in part for k in SKIP):
                    out.append((o["osm_way"], part, nd))
            stack += list(o.values())
        elif isinstance(o, list):
            stack += o
    _ways[folder] = out
    return out


def _d(p, q):
    return math.hypot(
        (p[0] - q[0]) * 111320.0,
        (p[1] - q[1]) * 111320.0 * math.cos(math.radians(p[0])),
    )


def continuation(folder, way, at_end):
    """Nodes of the road that continues `way` past its end (at_end) or start, oriented away from it; None when nothing joins."""
    nodes = find_way(folder, way)
    p, prev = (nodes[-1], nodes[-2]) if at_end else (nodes[0], nodes[1])
    ref = (p[0] - prev[0], (p[1] - prev[1]) * math.cos(math.radians(p[0])))
    rl = math.hypot(*ref) or 1.0
    best = None
    for wid, _part, nd in _all_ways(folder):
        if wid == way:
            continue
        for end in (0, 1):
            q = nd[0] if end == 0 else nd[-1]
            if _d(p, q) > 3.0:
                continue
            o = nd if end == 0 else nd[::-1]
            v = (o[1][0] - o[0][0], (o[1][1] - o[0][1]) * math.cos(math.radians(p[0])))
            dot = (v[0] * ref[0] + v[1] * ref[1]) / ((math.hypot(*v) or 1.0) * rl)
            if dot > 0.3 and (best is None or dot > best[0]):
                best = (dot, o, wid, end == 0)
    return best[1:] if best else None


def approach(
    m,
    fr,
    folder,
    way,
    way_ax,
    s_edge,
    sign,
    y0,
    w,
    datum,
    maxlen=110.0,
    hold=HOLD,
    lines=(),
    shift=0.0,
    tuck=False,
    under=UNDER,
    level=0.0,
):
    """Add the road that carries on from station s_edge of `way` (axis way_ax, in frame fr) towards its end (sign +1) or its start
    (sign -1): first the rest of the way itself, then the connecting road, else straight on.  y0 = deck height at s_edge (m above
    `datum`), w = width.  hold: how far it stays on the ground before it dives, longer where the sim has no road to take over.
    lines: the deck's painted lines to carry on, [(t across the way, colour, dashed)].
    shift: metres the road eases over to the left (as seen going out from the deck) in its first 45 m, where the sim's road lies there.
    tuck: the side slopes start flush with the deck and widen over 15 m, so no flap of grass stands out beside the abutment.
    under: how far under the ground it ends, more where the sim's ground lies below the LiDAR's.
    level: metres from the deck in which it may not drop more than 0.15 m, where the sim's ground lies above the LiDAR's.
    """
    cum = way_ax.cum
    pts = [way_ax.at(s_edge)[:2]]
    if sign > 0:
        pts += [way_ax.p[i] for i, c in enumerate(cum) if c > s_edge + 0.5]
    else:
        pts += [
            way_ax.p[i] for i, c in reversed(list(enumerate(cum))) if c < s_edge - 0.5
        ]
    # way None: way_ax holds the whole line already
    nxt = continuation(folder, way, sign > 0) if way else None
    seen = {way}
    joined = nxt is not None
    while (
        nxt is not None
        and nxt[1] not in seen
        and (len(pts) < 2 or Axis(pts).L < maxlen)
    ):
        pts += [fr.en(*p) for p in nxt[0][1:]]
        seen.add(nxt[1])
        nxt = continuation(folder, nxt[1], nxt[2])
    if not joined:  # straight on along the last segment
        (e0, n0), (e1, n1) = pts[-2] if len(pts) > 1 else way_ax.at(s_edge)[:2], pts[-1]
        ln = math.hypot(e1 - e0, n1 - n0)
        if ln < 1e-6:
            de, dn = way_ax.at(s_edge)[2:]
            de, dn = de * sign, dn * sign
        else:
            de, dn = (e1 - e0) / ln, (n1 - n0) / ln
        pts.append((e1 + de * maxlen, n1 + dn * maxlen))
    if len(pts) < 2:
        return None
    ax = Axis(pts)
    if shift:
        qs = sorted(
            {*ax.cum, *(5.0 * i for i in range(int(min(ax.L, 45.0) / 5.0) + 1))}
        )
        qs = [q for i, q in enumerate(qs) if i == 0 or q - qs[i - 1] > 0.5]
        ease = lambda q: (lambda u: u * u * (3 - 2 * u))(min(1.0, q / 45.0))
        ax = Axis([ax.en(q, shift * ease(q)) for q in qs])
    L = min(ax.L, maxlen)
    if L < 8.0:
        return None
    g = _grid(folder)

    def ground(s, t):
        e, n = ax.en(s, t)
        la, lo = fr.ll(e, n)
        v = g.at(la, lo)
        return None if v != v else v - datum

    rows, y = [], y0
    prev_g = None
    ss = [i * STEP for i in range(int(L / STEP) + 1)]
    for s in ss:
        gc, gl_, gr_ = ground(s, 0.0), ground(s, w / 2 + 4.0), ground(s, -(w / 2 + 4.0))
        if gc is None:
            gc = prev_g if prev_g is not None else y
        prev_g = gc
        gl_ = gc if gl_ is None else gl_
        gr_ = gc if gr_ is None else gr_
        y += max(-GRADE * STEP, min(GRADE * STEP, gc + 0.35 - y)) if s > 0 else 0.0
        if s <= level:
            y = max(y, y0 - 0.15)
        rows.append((s, y, gc, gl_, gr_))
    # drawn until it is down on the ground (HOLD at least), then it dives
    on = next((r[0] for r in rows if r[0] >= hold and r[1] - r[2] <= FILL), L)
    rows = [r for r in rows if r[0] <= on + DIVE]
    L = rows[-1][0]
    out = []
    for i, (s, yv, gc, gl_, gr_) in enumerate(rows):
        sink = 0.0
        if L - s < DIVE:
            u = 1 - (L - s) / DIVE
            sink = u * u * (3 - 2 * u) * max(0.0, yv - gc + under)
        yd = yv - sink
        out.append((s, yd, max(0.3, yd - gl_ + 0.3), max(0.3, yd - gr_ + 0.3), yd - gc))
    for a, b in zip(out[:-1], out[1:]):
        if max(a[4], b[4]) < -1.0:  # road well below the terrain: nothing to show
            continue
        c = ax.p3((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2 - 6)
        m.poly(
            [
                ax.p3(a[0], -w / 2, a[1]),
                ax.p3(b[0], -w / 2, b[1]),
                ax.p3(b[0], w / 2, b[1]),
                ax.p3(a[0], w / 2, a[1]),
            ],
            ASPHALT,
            c,
        )
        for t, sw, dash in lines:
            for u, v in (
                [(9.0 * i + 4.0, 9.0 * i + 7.0) for i in range(int(b[0] // 9.0) + 1)]
                if dash
                else [(a[0], b[0])]
            ):
                u, v = max(u, a[0]), min(v, b[0])
                if v - u < 0.05:
                    continue
                yl = lambda s: a[1] + (b[1] - a[1]) * (s - a[0]) / (b[0] - a[0]) + 0.02
                m.poly(
                    [
                        ax.p3(s, sign * t + e, yl(s))
                        for s, e in ((u, -0.08), (v, -0.08), (v, 0.08), (u, 0.08))
                    ],
                    sw,
                    c,
                )
        for sg, k in ((1, 2), (-1, 3)):
            ha, hb = min(a[k], SIDE), min(b[k], SIDE)
            fa, fb = (min(1.0, q[0] / 15.0) if tuck else 1.0 for q in (a, b))
            toe = [
                ax.p3(b[0], sg * (w / 2 + SLOPE * hb * fb), b[1] - hb),
                ax.p3(a[0], sg * (w / 2 + SLOPE * ha * fa), a[1] - ha),
            ]
            m.poly(
                [ax.p3(a[0], sg * w / 2, a[1]), ax.p3(b[0], sg * w / 2, b[1]), *toe],
                GRASS,
                c,
            )
            if (
                max(a[k], b[k]) > SIDE
            ):  # a wall below it, so a high slope does not spread over what is beside the bridge
                foot = [
                    ax.p3(a[0], sg * (w / 2 + SLOPE * ha * fa), a[1] - a[k] - 0.01),
                    ax.p3(b[0], sg * (w / 2 + SLOPE * hb * fb), b[1] - b[k] - 0.01),
                ]
                m.poly(toe[::-1] + foot[::-1], CONCD, c)
    return ax
