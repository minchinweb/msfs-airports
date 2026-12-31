"""Highway interchange models from a site configuration module (H50, and the Highway 16 exchanges east of the river).

The site module defines: CODE, TITLE, F (reference folder), LAT0, LON0, DATUM, SAMPLES, STEP, MAXAPP, RAMP_W, MAIN_W, MODEL, VIEWS,
PREVIEW_SPAN, CHAINS (drawn roads: ways in travel order, `far` width, `inner` for a divided carriageway; far == MAIN_W marks a main
road; `rail` = track count, or a tuple of track offsets, for a railway on fill; `app` = (before, after) approach lengths in place of
MAXAPP, each fading out over its outer two thirds; `slope` = a road's grass slope, default 4:1; `side_sw` = swatch of its sides, for retaining walls), YH (roads under the decks that are not drawn), RAIL (tracks under the decks) and
DECKS (see site_h50.py; the site option RAIL_SW is the railing swatch of every deck, default grey; `rail` = track count for a ballasted railway girder deck; `sidewalk`, `sidewalk_w`, `t_c`, `rail_sw` and
`bare` (sides that join another deck) go to t2lib.girder_deck; `leg_t` = offsets of the `legs`; `piers` = {index: overrides of cols, r, or square=True for a pier
square to a skewed deck; `over` = [(station, half width)] of what it crosses, where no OSM line can give it; `draw` = the site's own
function for the deck and its piers).  A chain's `off` moves the whole line to the left, where OSM runs beside the real track (a tuple of (station, metres) for
a shift that changes along the line, stations from the start of the way `off_way`).  It calls
sample(cfg) and build(cfg) with itself.

  * plan: the OSM ways stored in the folder's geometry.json;
  * heights: 2018 LiDAR (road = bare-earth crown, deck = robust quadratic fit to the first returns near their median);
  * abutment and pier stations: `_solve`, from the published spans, both span orders, every road and track under the deck kept
    between the abutments and the piers clear of them;
  * girder depth: span / 22 (steel) or / 20 (concrete), capped, reduced to keep the published clearance over every road under it.
"""

import json
import math

from approach import crest
from bridgelib import *
import numpy as np
from site_h39 import SLOPE, _fill, _fit2, _smooth
from t2lib import *

TRACK = 4.5  # track centres (assumed, Canadian main line practice)

# The sim has the real embankments already, so an approach is drawn only near its deck, then dives into the ground and the sim's own road
# takes over (William, 2026-12-28).  Measured in the sim that day on 21 sites: within 45 m of a deck the ground is at most 0.26 m above our
# old road in nine places of ten; further out it is off by metres either way.
# m, road above the LiDAR bare earth.  Measured in the sim at Y70 and Y85 on 2026-12-29: 4 to 25 m from a deck the sim's ground is up to
# 0.5 m above that earth, so at 0.2 m its pale road showed through between the deck and the approach.
LIFT = 0.45
HOLD = 20.0  # m past the deck end before the road starts down
DIVE = 25.0  # m over which it goes under
UNDER = 0.6  # how far under the ground it ends
# Railways whose bank the sim lacks further out: {site: [[lat, lon, sim's ground (m)], ...]} along the track, measured in the sim
SIM_TRACK = json.loads((Path(__file__).parent / "sim-track.json").read_text())
NEAR_BANK = 72.0  # m from the deck within which a reading may be of our own approach
MEET = 0.9  # m under the real track at which the sim's own takes over
FILL = 0.6  # a road this far above the bare earth stands on fill that the ground lacks: drawn until it comes down

GRADE = 0.07  # steepest an approach leaves its deck
LIP = 0.07  # m it may step up in the first metre (0.22 before the deck ends were raised, 2026-12-29)
AHEAD = 12.0  # m it looks ahead, so it doesn't dip beside the abutment and then lag behind the rising ground


def eased(y, bare, s0, s1, decks):
    """Road level between s0 and s1: from each deck's level towards `y`, at least LIFT above the bare earth, no steeper than GRADE."""

    def walk(q, end):
        sg, v, out, last = (1 if end > q else -1), y(q), [], 0.0
        for d in [0.0, 1.0] + [3.0 * i for i in range(1, int(abs(end - q) / 3.0) + 2)]:
            s, g = q + sg * min(d, abs(end - q)), GRADE * (d - last)
            goal = max(
                max(y(p), bare(p) + LIFT)
                for p in (
                    s + sg * min(a, abs(end - s)) for a in (0.0, 3.0, 6.0, 9.0, AHEAD)
                )
            )
            # up to LIP in the first metre: the sim's ground is often just above the deck there
            v += max(-g, min(LIP if d == 1.0 else g, goal - v)) if d else 0.0
            out.append((s, v))
            last = d
        return profile(sorted(dict(out).items()))

    if s1 - s0 < 0.01 or not any(decks):
        return lambda s: max(y(s), bare(s) + LIFT)
    if not all(decks):
        return walk(s0, s1) if decks[0] else walk(s1, s0)
    a, b = walk(s0, s1), walk(s1, s0)
    return lambda s: a(s) + (b(s) - a(s)) * (s - s0) / (s1 - s0)


def lift_decks(r, brs, lay, bare, span, low=(0.0, 0.0), up=0.0):
    """Raise the ends of the decks on road `r` until its approaches need not climb above them (approach.crest), and fit r["y"] to that.
    span: first and last station with ground; low: how far the sim's ground lies under `bare` before and after the bridges (SIM_LOW).
    """
    old, ends = r["y"], []
    for i, d in enumerate(brs):
        L, yd, lifts = lay[d["name"]], d["ydeck"], []
        for a, sd, sg in (("a0", L["s0"], -1), ("a1", L["s1"], 1)):
            j, q = i + sg, L[a]
            last = not 0 <= j < len(brs)
            stop = (
                span[sg > 0] if last else lay[brs[j]["name"]]["a1" if sg < 0 else "a0"]
            )
            v, k = yd(sd), min(6.0, (L["s1"] - L["s0"]) / 2)
            goal = (
                lambda x, q=q, sg=sg, drop=low[sg > 0] if last else 0.0: bare(
                    q + sg * x
                )
                - drop
                + LIFT
                + up
            )
            lift, climb = crest(v, (v - yd(sd - sg * k)) / k, goal, abs(stop - q))
            if "level_of" in d:  # level with the deck beside it
                lift = 0.0
            lifts.append(lift)
            ends.append((q, lift, climb, v + lift))
        d["ydeck"] = lambda s, yd=yd, L=L, u=tuple(lifts): (
            yd(s)
            + u[0]
            + (u[1] - u[0]) * min(1.0, max(0.0, (s - L["s0"]) / (L["s1"] - L["s0"])))
        )
        L["y0"], L["y1"] = d["ydeck"](L["s0"]), d["ydeck"](L["s1"])

    def y(s):
        for e, x in ((ends[0], ends[0][0] - s), (ends[-1], s - ends[-1][0])):
            if x >= 0.0:
                v = old(s) + e[1] * max(0.0, 1.0 - x / 25.0)
                w = min(v, e[3] + e[2] * x)
                return w + (v - w) * min(1.0, max(0.0, (x - 32.0) / 30.0))
        for e, f in zip(ends, ends[1:]):
            if s <= f[0]:
                return (
                    old(s) + e[1] + (f[1] - e[1]) * (s - e[0]) / ((f[0] - e[0]) or 1.0)
                )

    r["y"] = y


def deck_lines(d, tlo, thi):
    """The deck's painted lines, for its approaches: [(offset as a share of the deck's width, swatch, dashed)], as girder_deck draws them."""
    wd, mid = thi - tlo, (tlo + thi) / 2
    c = d.get("carriage", wd - 0.9)
    tc, n = d.get("t_c", mid) - mid, d["lanes"]
    return [
        ((tc + c / 2) / wd, YELLOWR, False),
        ((tc - c / 2) / wd, WHITE, False),
    ] + [((tc - c / 2 + i * c / n) / wd, WHITE, True) for i in range(1, n)]


def deck_at(brs, lay, s0, s1):
    """The deck that the road from s0 to s1 meets, or None."""
    for d in brs:
        L = lay[d["name"]]
        if abs(s0 - L["a1"]) < 0.01 or abs(s1 - L["a0"]) < 0.01:
            return d


def short_segs(segs, y, bare):
    """Cut the drawn ranges [(s0, s1, _, (deck at s0, deck at s1))] to HOLD + DIVE from each deck end, longer where the road stands on fill
    that the ground lacks.  Returns [(s0, s1, (dives at s0, dives at s1), decks)]."""
    out = []
    for s0, s1, _f, (d0, d1) in segs:

        def reach(q, sg, end):
            s, lv = q, eased(y, bare, s0, s1, (sg > 0, sg < 0))
            while (end - s) * sg > 0 and lv(s) - bare(s) > FILL:
                s += sg * 3.0
            return max(abs(s - q) + DIVE, HOLD + DIVE)

        a = s0 + reach(s0, 1, s1) if d0 else s0
        b = s1 - reach(s1, -1, s0) if d1 else s1
        if d0 and d1 and a >= b:
            out.append((s0, s1, (False, False), (True, True)))
            continue
        if d0:
            out.append((s0, min(a, s1), (False, True), (True, False)))
        if d1:
            out.append((max(b, s0), s1, (True, False), (False, True)))
    return out


def _sag(cfg, r, y, end, dk):
    """How far a bank must run from the deck end `end` until the sim's track has come up to the real one, and how far the sim's lies under
    it at a station; None without measurements (sim-track.json) or where the sim's track is at the right level.  Readings within
    NEAR_BANK of the deck were taken on our own approach, so the first one past it stands for them.
    """
    pts = SIM_TRACK.get(cfg.CODE)
    if not pts:
        return None
    ax, fr, sg = r["ax"], Frame(cfg.LAT0, cfg.LON0), -1 if dk[1] else 1
    P = np.array([ax.at(s)[:2] for s in np.arange(0.0, ax.L, 1.0)])
    rows = []
    for la, lo, g in pts:
        e, n = fr.en(la, lo)
        d = np.hypot(P[:, 0] - e, P[:, 1] - n)
        s = float(d.argmin())
        if d.min() < 12.0 and sg * (s - end) > NEAR_BANK:
            rows.append((sg * (s - end), y(s) - (g - cfg.DATUM)))
    rows.sort()
    if not rows or rows[0][1] < MEET:
        return None
    n = next((q for q, d in rows if d < MEET), rows[-1][0])
    q, d = zip(*rows)
    return n, lambda s: float(np.interp(sg * (s - end), q, d))


def short_road(
    m,
    ax,
    s0,
    s1,
    y_fn,
    w_fn,
    bare,
    dives,
    decks,
    clip,
    slope,
    side_sw,
    rail=0,
    track_ax=None,
    under=UNDER,
    dive=DIVE,
    lines=None,
):
    """The road (or the ballast and track of a railway) from short_segs: at least LIFT above the ground, except in the first 10 m beside a
    deck, where it eases to the deck's level, and under the ground at the ends that dive.
    """
    rows, level = [], eased(y_fn, bare, s0, s1, decks)
    st = set(ax.stations(s0, s1, 5.0))
    if s1 - s0 > 3.0:
        st |= {q for q, d in ((s0 + 1.0, decks[0]), (s1 - 1.0, decks[1])) if d}
    for s in sorted(st):
        w, y, g = w_fn(s), level(s), bare(s)
        for q, d in ((s0, dives[0]), (s1, dives[1])):
            if d and abs(s - q) < dive:
                u = 1.0 - abs(s - q) / dive
                y -= u * u * (3 - 2 * u) * max(0.0, y - g + under)
        h = max(0.25, y - g + 0.3)
        f = min(
            [1.0]
            + [abs(s - q) / 12.0 for q, d in ((s0, decks[0]), (s1, decks[1])) if d]
        )
        rows.append(
            (
                s,
                w,
                y,
                h,
                [min(slope * h * f, max(0.3, clip(s, sg, w))) for sg in (1, -1)],
                y > g,
            )
        )
    for a, b in zip(rows[:-1], rows[1:]):
        c = ax.p3((a[0] + b[0]) / 2, 0, (a[2] + b[2]) / 2 - 6)
        m.poly(
            [
                ax.p3(a[0], -a[1] / 2, a[2]),
                ax.p3(b[0], -b[1] / 2, b[2]),
                ax.p3(b[0], b[1] / 2, b[2]),
                ax.p3(a[0], a[1] / 2, a[2]),
            ],
            BALLAST if rail else ASPHALT,
            c,
        )
        for sg, k in ((1, 0), (-1, 1)):
            (ta, tb), (wa, wb) = (a[1] / 2, b[1] / 2), (a[4][k], b[4][k])
            ya, yb = a[2] - min(a[3], wa / slope), b[2] - min(b[3], wb / slope)
            m.poly(
                [
                    ax.p3(a[0], sg * ta, a[2]),
                    ax.p3(b[0], sg * tb, b[2]),
                    ax.p3(b[0], sg * (tb + wb), yb),
                    ax.p3(a[0], sg * (ta + wa), ya),
                ],
                side_sw,
                c,
            )
            if (
                ya > a[2] - a[3] + 0.01 or yb > b[2] - b[3] + 0.01
            ):  # skirt under a shortened slope
                m.poly(
                    [
                        ax.p3(a[0], sg * (ta + wa), ya),
                        ax.p3(b[0], sg * (tb + wb), yb),
                        ax.p3(b[0], sg * (tb + wb), b[2] - b[3]),
                        ax.p3(a[0], sg * (ta + wa), a[2] - a[3]),
                    ],
                    side_sw,
                    c,
                )
            if not rail and a[5] and b[5]:
                for t, sw, dash in (
                    [((0.5 - 0.45 / a[1]) * sg, YELLOWR if sg > 0 else WHITE, False)]
                    if not lines
                    else lines if sg > 0 else ()
                ):
                    # dashes 3 m long every 9 m, counted from the deck
                    if dash:
                        q, w = (s0, 1) if decks[0] else (s1, -1)
                        n0 = int(min(abs(a[0] - q), abs(b[0] - q)) // 9.0)
                        n1 = int(max(abs(a[0] - q), abs(b[0] - q)) // 9.0)
                        parts = [
                            sorted((q + w * (9.0 * i + 4.0), q + w * (9.0 * i + 7.0)))
                            for i in range(n0, n1 + 1)
                        ]
                    else:
                        parts = [(a[0], b[0])]
                    for u, v in parts:
                        u, v = max(u, a[0]), min(v, b[0])
                        if v - u < 0.05:
                            continue
                        at = lambda s, k: a[k] + (b[k] - a[k]) * (s - a[0]) / (
                            b[0] - a[0]
                        )
                        m.poly(
                            [
                                ax.p3(s, t * at(s, 1) + e, at(s, 2) + 0.02)
                                for s, e in (
                                    (u, -0.08),
                                    (v, -0.08),
                                    (v, 0.08),
                                    (u, 0.08),
                                )
                            ],
                            sw,
                            c,
                        )
        if rail:
            _track(
                m,
                track_ax or ax,
                a[0],
                b[0],
                profile([(a[0], a[2]), (b[0], b[2])]),
                rail,
            )


def _track_t(n):
    """Track offsets: n tracks centred on the axis, or the offsets themselves (`rail` given as a tuple)."""
    if isinstance(n, tuple):
        return n
    return [(k - (n - 1) / 2) * TRACK for k in range(n)]


def _track(m, ax, s0, s1, y_fn, n):
    """Ties and rails on a ballast top at y_fn (ties as one band)."""
    for t in _track_t(n):
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - 1.3,
            t + 1.3,
            y_fn,
            lambda s: y_fn(s) + 0.12,
            TIMBER,
            step=12.0,
            caps=False,
        )
        for r in (-0.72, 0.72):
            ribbon(
                m,
                ax,
                s0,
                s1,
                t + r - 0.05,
                t + r + 0.05,
                lambda s: y_fn(s) + 0.12,
                lambda s: y_fn(s) + 0.28,
                RAILSTEEL,
                step=12.0,
            )


def rail_deck(
    m,
    ax,
    s0,
    s1,
    y_fn,
    w,
    ground,
    tracks,
    n_girders=4,
    depth=1.8,
    slab=0.45,
    girder_sw=None,
    edges=None,
    through=0.0,
):
    """Ballasted railway girder deck between s0 and s1 on abutments: y_fn is the ballast top.
    edges: (right, left) offsets of a deck that is off-centre from its track.
    through: height of the side girders above the ballast of a through plate girder bridge (they replace curbs, handrails and deck girders).
    """
    gsw = BLACKST if girder_sw is None else girder_sw
    lo, hi = edges or (-w / 2, w / 2)
    ribbon(
        m,
        ax,
        s0,
        s1,
        lo,
        hi,
        lambda s: y_fn(s) - slab,
        y_fn,
        CONC,
        step=12.0,
        sw_top=BALLAST,
        sw_bot=CONCD,
    )
    for sg, t in ((-1, lo), (1, hi)):  # ballast curbs and handrails
        if through:
            for a, b, y0, y1 in (
                (0.15, 0.25, -slab - depth, through),
                (0.0, 0.4, through, through + 0.06),
                (0.0, 0.4, -slab - depth - 0.06, -slab - depth),
            ):
                ribbon(
                    m,
                    ax,
                    s0,
                    s1,
                    t - (b if sg > 0 else -a),
                    t - (a if sg > 0 else -b),
                    lambda s, y0=y0: y_fn(s) + y0,
                    lambda s, y1=y1: y_fn(s) + y1,
                    gsw,
                    step=12.0,
                    caps=True,
                )
            continue
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - (0.3 if sg > 0 else 0.0),
            t + (0.0 if sg > 0 else 0.3),
            y_fn,
            lambda s: y_fn(s) + 0.45,
            CONC,
            step=12.0,
        )
        railing(
            m,
            ax,
            s0,
            s1,
            t - sg * 0.15,
            lambda s: y_fn(s) + 0.45,
            h=1.0,
            post_step=3.0,
            sw_post=gsw,
            rails=2,
            step=12.0,
            post_w=0.1,
        )
    _track(m, ax, s0, s1, y_fn, tracks)
    tg = [lo + 1.0 + i * (hi - lo - 2.0) / (n_girders - 1) for i in range(n_girders)]
    for t in () if through else tg:
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - 0.12,
            t + 0.12,
            lambda s: y_fn(s) - slab - depth,
            lambda s: y_fn(s) - slab,
            gsw,
            step=12.0,
            caps=True,
        )
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - 0.35,
            t + 0.35,
            lambda s: y_fn(s) - slab - depth - 0.1,
            lambda s: y_fn(s) - slab - depth,
            gsw,
            step=12.0,
        )
    for s, sg in ((s0, -1), (s1, 1)):
        yb = min(y_fn(s) - slab - depth - 1.0, ground(s) - 1.2)
        ribbon(
            m,
            ax,
            s - (1.8 if sg < 0 else 0.0),
            s + (0.0 if sg < 0 else 1.8),
            lo - 0.7,
            hi + 0.7,
            yb,
            y_fn(s) - slab,
            CONCD,
        )


class SkewAxis(Axis):
    """An axis whose cross-sections are sheared: lateral offset t sits `shift(s, t)` further along.  `lift(s, t)` corrects heights
    given for station s to that further point.  `lat(s, t)` maps the offset first.
    """

    def __init__(self, base, shift, lift, lat=lambda s, t: t):
        self.p, self.cum, self.L = base.p, base.cum, base.L
        self.shift, self.lift, self.lat = shift, lift, lat

    def en(self, s, t=0.0):
        t = self.lat(s, t)
        return super().en(s + self.shift(s, t), t)

    def p3(self, s, t, y):
        e, n = self.en(s, t)
        return (e, y + self.lift(s, self.lat(s, t)), n)


def _t_end(d, end):
    """Lateral extent (right, left) of a deck at its start (0) or end (1)."""
    t = d.get("t", (-d["wd"] / 2, d["wd"] / 2))
    return d.get("t1", t) if end else t


def _skew_deck(sub, k, yl, d):
    """The deck axis with both ends, piers and cross-frames turned by the skew: k metres along per metre to the left.  A deck with
    `t1` splays evenly from its extent `t` at the start to `t1` at the end."""
    if not k and "t1" not in d:
        return sub
    (a, b), (a1, b1) = _t_end(d, 0), _t_end(d, 1)

    def lat(s, t):
        u = max(0.0, min(1.0, s / sub.L))
        lo, hi = a + u * (a1 - a), b + u * (b1 - b)
        return lo + (t - a) * (hi - lo) / (b - a)

    return SkewAxis(
        sub,
        lambda s, t: k * t,
        lambda s, t: yl(s + k * t) - yl(s),
        lat if "t1" in d else (lambda s, t: t),
    )


def _skew_road(ax, s0, s1, ends, side=None):
    """The road axis between s0 and s1 with its ends turned to meet skewed decks, easing to square further off.
    ends: [(station, k, (deck edges), deck height function of the distance past that station)]; side(s) moves the whole section to the left first.
    """
    ends = [e for e in ends if e[1]]
    if not ends and not side:
        return ax
    room = (s1 - s0) / max(1, len(ends))

    def parts(s, t):
        for q, k, (lo, hi), y in ends:
            fade = min(room, max(30.0, 2.5 * abs(k) * max(-lo, hi)))
            f = max(0.0, 1.0 - abs(s - q) / fade)
            if f:
                yield f, k * max(lo, min(hi, t)), y

    return SkewAxis(
        ax,
        lambda s, t: sum(f * d for f, d, _ in parts(s, t)),
        lambda s, t: sum(f * (y(d) - y(0.0)) for f, d, y in parts(s, t)),
        (lambda s, t: t + side(s)) if side else (lambda s, t: t),
    )


def _skew_k(dax, xs, recs, fr):
    """Skew of a structure whose joints and piers run parallel to the first road or track under it."""
    s, _h, w, _b = xs[0]
    e0, n0, de, dn = dax.at(s)
    Q = [fr.en(*p) for p in recs[w]["nodes"]]

    def off(a, b):
        u = max(
            0.0,
            min(
                1.0,
                ((e0 - a[0]) * (b[0] - a[0]) + (n0 - a[1]) * (b[1] - a[1]))
                / (math.dist(a, b) ** 2 or 1.0),
            ),
        )
        return math.hypot(a[0] + u * (b[0] - a[0]) - e0, a[1] + u * (b[1] - a[1]) - n0)

    a, b = min(zip(Q, Q[1:]), key=lambda ab: off(*ab))
    qe, qn = b[0] - a[0], b[1] - a[1]
    return (qe * de + qn * dn) / (-qe * dn + qn * de)


def _records(cfg):
    g = json.load(
        open(
            ROOT / "docs/edmonton-bridges/reference" / cfg.F / "geometry.json",
            encoding="utf-8",
        )
    )
    out, stack = {}, [g]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            if "osm_way" in o and "nodes" in o:
                out[o["osm_way"]] = o
            stack += list(o.values())
        elif isinstance(o, list):
            stack += o
    return out


def chain(cfg, fr, ways):
    nodes, marks, cum = [], {}, 0.0
    for w in ways:
        pts = find_way(cfg.F, abs(w))
        if (
            w < 0
        ):  # a negative id: the way drawn against its node order (a two-way road mapped the other way)
            pts = pts[::-1]
        if nodes:
            assert (
                math.hypot(*[a - b for a, b in zip(fr.en(*pts[0]), fr.en(*nodes[-1]))])
                < 0.5
            ), ("chain break", w)
        nodes += pts if not nodes else pts[1:]
        marks[w] = cum
        cum += fr.axis(pts).L
    return fr.axis(nodes), marks


def _roads(cfg, fr):
    roads = {}
    for name, c in cfg.CHAINS.items():
        ax, marks = chain(cfg, fr, c["ways"])
        if c.get("off"):
            if isinstance(
                c["off"], tuple
            ):  # ((station, metres), ...): the shift changes along the line; stations from the start of way `off_way`
                q0 = marks[c["off_way"]]
                at = [q0 + q for q, _ in c["off"]]
                sh = lambda q, at=at, c=c: float(
                    np.interp(q, at, [o for _, o in c["off"]])
                )
                qs = sorted({*ax.cum, *(q for q in at if 0 < q < ax.L)})
                keep = [
                    q
                    for i, q in enumerate(qs)
                    if i == 0 or q - qs[i - 1] > 0.5 or q in ax.cum
                ]
                ax = Axis([ax.en(q, sh(q)) for q in keep])
            else:
                ax = Axis([ax.en(q, c["off"]) for q in ax.cum])
        roads[name] = dict(
            ax=ax,
            marks=marks,
            far=c["far"],
            inner=c.get("inner", False),
            main=c["far"] == cfg.MAIN_W,
            rail=c.get("rail", 0),
            near=c.get("near", getattr(cfg, "DSM_NEAR", 25.0)),
            app=c.get("app"),
            slope=c.get("slope", SLOPE),
            side_sw=c.get("side_sw", GRASS),
        )
    return roads


def _deck_nodes(cfg, d):
    """The deck's OSM line: its way, or the consecutive ways in d["ways"] (a deck mapped in parts)."""
    nodes = []
    for w in d.get("ways", [d["way"]]):
        pts = find_way(cfg.F, w)
        nodes += pts if not nodes else pts[1:]
    return nodes


def _halfw(tags, shoulder=None):
    """Half width of a road or track under a deck, shoulders included (assumed; `shoulder` overrides them for old structures that
    later roads were threaded through)."""
    if tags.get("railway"):
        return 2.5
    lanes = int(tags.get("lanes", "1") or 1)
    if shoulder is not None:
        return lanes * 3.7 / 2 + shoulder
    return lanes * 3.7 / 2 + (3.0 if tags.get("highway") == "motorway" else 2.0)


def _crossings(cfg, fr, dax, own, recs, shoulder=None):
    """Roads and tracks lower than the deck that cross its OSM line: [(s, half width along the deck, osm way, is_bridge)]."""
    me = recs[own]
    lay = int(
        me["tags"].get("layer") or (1 if me["tags"].get("bridge") else 0)
    )  # OSM leaves the layer off some cycleway bridges
    mine = {w for c in cfg.CHAINS.values() if own in c["ways"] for w in c["ways"]}
    cand = (
        [w for c in cfg.CHAINS.values() for w in c["ways"]]
        + [w for v in cfg.YH.values() for w in v]
        + cfg.RAIL
    )
    out = []
    P = dax.p
    for w in dict.fromkeys(cand):
        if w in mine or w not in recs:
            continue
        t = recs[w]["tags"]
        if int(t.get("layer", "0") or 0) >= lay:
            continue
        Q = [fr.en(*p) for p in recs[w]["nodes"]]
        for i, (a, b) in enumerate(zip(P, P[1:])):
            for c, e in zip(Q, Q[1:]):
                d1 = (b[0] - a[0], b[1] - a[1])
                d2 = (e[0] - c[0], e[1] - c[1])
                den = d1[0] * d2[1] - d1[1] * d2[0]
                if abs(den) < 1e-9:
                    continue
                u = ((c[0] - a[0]) * d2[1] - (c[1] - a[1]) * d2[0]) / den
                v = ((c[0] - a[0]) * d1[1] - (c[1] - a[1]) * d1[0]) / den
                if 0 <= u <= 1 and 0 <= v <= 1:
                    s = dax.cum[i] + u * math.hypot(*d1)
                    if 1.0 < s < dax.L - 1.0:
                        sin = abs(den) / (math.hypot(*d1) * math.hypot(*d2))
                        out.append(
                            (
                                s,
                                _halfw(t, shoulder) / max(0.3, sin),
                                w,
                                bool(t.get("bridge")),
                            )
                        )
    return sorted(out)


def _solve(spans, xs, L, shift=0.0):
    """Abutment a0 and span order: every crossing between the abutments (2 m spare), piers clear of the crossings, structure centred
    on the crossings, or on the OSM bridge line when the structure is nearly as long (the long flyovers).  Returns (a0, order, min
    pier clearance, uncovered metres)."""
    lo = min(s - h for s, h, *_ in xs)
    hi = max(s + h for s, h, *_ in xs)
    tot = sum(spans)
    mid = (
        L / 2 if tot > 0.8 * L else (lo + hi) / 2
    ) + shift  # shift: a LiDAR-checked nudge along the line (site file)
    best = None
    for order in (
        [tuple(spans), tuple(spans[::-1])] if len(spans) > 1 else [tuple(spans)]
    ):
        for k in range(int((tot + hi - lo + 40) / 0.25)):
            a0 = hi + 2 - tot - 10 + k * 0.25
            if a0 > lo:
                break
            a1 = a0 + tot
            unc = max(0.0, a0 - (lo - 2)) + max(0.0, (hi + 2) - a1)
            piers = list(np.cumsum(order)[:-1] + a0)
            clr = min([abs(p - s) - h for p in piers for s, h, *_ in xs] or [9.0])
            score = (-round(unc, 1), min(round(clr, 1), 1.0), -abs(a0 + tot / 2 - mid))
            if best is None or score > best[0]:
                best = (score, a0, order, clr, unc)
    return best[1], best[2], best[3], best[4]


def low_points(cfg, fr, roads):
    """KEEP_CLEAR (site file): slopes also stop short of the lower roads and tracks beside them (a retaining wall stands there).
    Points of every road and track of the site, 2 m apart: (e, n, level, half width, road id); None without the switch.
    """
    if not getattr(cfg, "KEEP_CLEAR", False):
        return None
    recs, out = _records(cfg), []
    for w in [w for v in cfg.YH.values() for w in v] + getattr(cfg, "RAIL", []):
        lax = fr.axis(find_way(cfg.F, w))
        for s in lax.stations(0.0, lax.L, 2.0):
            out.append((*lax.en(s), -1e3, _halfw(recs[w]["tags"], 1.5) + 1.0, -1))
    for r in roads.values():
        side = r.get("side")
        for s0, s1, _f, _t in r["segs"]:
            for s in r["ax"].stations(s0, s1, 2.0):
                e, n = r["ax"].en(s, side(s) if side else 0)
                out.append((e, n, r["y"](s), r["w0"](s) / 2 + 1.0, r["id"]))
    return np.array(out)


def low_gaps(low, myid, ax, s, yv, w, off=0.0):
    """Room for a slope to the left and right of station s (road level yv, width w, moved `off` to the left) beside lower roads."""
    if low is None:
        return 1e9, 1e9
    e, n, de, dn = ax.at(s)
    dx, dy = low[:, 0] - e, low[:, 1] - n
    abeam = (
        (low[:, 4] != myid) & (np.abs(de * dx + dn * dy) < 7.0) & (low[:, 2] < yv - 1.5)
    )
    lat = -dn * dx + de * dy - off
    out = []
    for sgn in (1, -1):
        i = abeam & (lat * sgn > 0) & (lat * sgn < 60.0)
        gap = (np.abs(lat[i]) - low[i, 3] - w / 2).min() if i.any() else 1e9
        out.append(max(0.3, gap))
    return out


def layout(cfg, fr, roads):
    """Abutment and pier stations along each deck way (s relative to the deck way start) and along its chain."""
    recs = _records(cfg)
    out = {}
    for d in cfg.DECKS:
        dax = fr.axis(_deck_nodes(cfg, d))
        if "over" in d:
            xs = [(q, h, 0, False) for q, h in d["over"]]
        else:
            xs = _crossings(cfg, fr, dax, d["way"], recs, d.get("shoulder"))
        assert xs, d["name"]
        # `skew`: "road" = joints parallel to the road or track below, or metres along per metre to the left; default square
        k = d.get("skew", 0.0)
        if k == "road":
            k = _skew_k(dax, xs, recs, fr)
        if "twin" in d and out[d["twin"]]["skewed"]:
            # the same structure, with its skew given (0.0 = square): carry the twin's joint and pier lines across to this deck line
            tw = out[d["twin"]]
            tax = fr.axis(
                _deck_nodes(cfg, [x for x in cfg.DECKS if x["name"] == d["twin"]][0])
            )
            st = []
            for q in [tw["s0"]] + tw["piers"] + [tw["s1"]]:
                e, n, de, dn = tax.at(q)
                ve, vn = tw["k"] * de - dn, tw["k"] * dn + de
                s = project(dax, e, n, 2000)[0]
                for _ in range(4):
                    pe, pn, ue, un = dax.at(s)
                    s += ((e - pe) * vn - (n - pn) * ve) / (ue * vn - un * ve)
                st.append(s)
            k = (ve * ue + vn * un) / (-ve * un + vn * ue)
            if st[0] > st[-1]:
                st = st[::-1]
            a0, a1, piers = st[0], st[-1], st[1:-1]
            order = tuple(round(b - a, 1) for a, b in zip(st, st[1:]))
            clr = min([abs(p - s) - h for p in piers for s, h, *_ in xs] or [9.0])
            unc = max(0.0, a0 - min(s - h for s, h, *_ in xs)) + max(
                0.0, max(s + h for s, h, *_ in xs) - a1
            )
        elif "twin" in d:
            # the same structure as the twin deck: project its abutments and piers onto this line
            tw = out[d["twin"]]
            tax = fr.axis(
                _deck_nodes(cfg, [x for x in cfg.DECKS if x["name"] == d["twin"]][0])
            )
            st = [
                project(dax, *tax.en(q, 0), 2000)[0]
                for q in [tw["s0"]] + tw["piers"] + [tw["s1"]]
            ]
            if st[0] > st[-1]:
                st = st[::-1]
            a0, a1, piers = st[0], st[-1], st[1:-1]
            clr = min([abs(p - s) - h for p in piers for s, h, *_ in xs] or [9.0])
            unc = max(0.0, a0 - min(s - h for s, h, *_ in xs)) + max(
                0.0, max(s + h for s, h, *_ in xs) - a1
            )
            order = tw["order"]
        else:
            if "a0" in d:
                # an abutment station measured on the 2018 LiDAR (site file): first returns over open ground start there
                a0, order = d["a0"], tuple(d["spans"])
                piers = list(np.cumsum(order)[:-1] + a0)
                clr = min([abs(p - s) - h for p in piers for s, h, *_ in xs] or [9.0])
                unc = max(0.0, a0 - min(s - h for s, h, *_ in xs)) + max(
                    0.0, max(s + h for s, h, *_ in xs) - (a0 + sum(order))
                )
            else:
                a0, order, clr, unc = _solve(d["spans"], xs, dax.L, d.get("shift", 0.0))
            a1 = a0 + sum(order)
            piers = list(np.cumsum(order)[:-1] + a0)
        base = roads[d["chain"]]["marks"][d["way"]]
        cross = [x[0] for x in xs if not x[3]]
        out[d["name"]] = dict(
            base=base,
            L=dax.L,
            cross=cross or [x[0] for x in xs],
            s0=a0,
            s1=a1,
            piers=[float(p) for p in piers],
            a0=base + a0,
            a1=base + a1,
            order=tuple(order),
            clr=clr,
            unc=unc,
            xs=xs,
            k=k,
            skewed="skew" in d,
        )
    return out


def sample(cfg):
    """Write the site's samples file (cfg.SAMPLES): DTM crown and side ground along every axis every cfg.STEP m (heights above
    cfg.DATUM), DSM along the chains, pavement under each deck and ground at each pier.
    """
    from lidar_pil import Grid

    base = ROOT / "docs/edmonton-bridges/reference" / cfg.F / "elevation"
    dtm, dsm = Grid(base / "dtm-2018-1m.tif"), Grid(base / "dsm-2018-1m.tif")
    fr = Frame(cfg.LAT0, cfg.LON0)

    def at(g, e, n):
        return g.at(*fr.ll(e, n))

    out = {}
    roads = _roads(cfg, fr)
    for name, r in roads.items():
        ax = r["ax"]
        w = 12.0 if r["main"] else cfg.RAMP_W
        ss = [min(ax.L, i * cfg.STEP) for i in range(int(ax.L / cfg.STEP) + 2)]
        rec = dict(ss=ss, crown=[], gl=[], gr=[])
        for s in ss:
            v = [
                x
                for x in (at(dtm, *ax.en(s, t)) for t in (-3, -1.5, 0, 1.5, 3))
                if x == x
            ]
            rec["crown"].append(round(max(v) - cfg.DATUM, 3) if v else None)
            for key, sg in (("gl", 1), ("gr", -1)):
                v = [
                    x
                    for x in (
                        at(dtm, *ax.en(s, sg * (w / 2 + d)))
                        for d in (10, 14, 18, 22, 26, 30)
                    )
                    if x == x
                ]
                rec[key].append(round(min(v) - cfg.DATUM, 3) if v else None)
        dv = [at(dsm, *ax.en(s, 0)) for s in ss]
        rec["dsm"] = [round(v - cfg.DATUM, 3) if v == v else None for v in dv]
        out[name] = rec
    lay = layout(cfg, fr, roads)
    br = {}
    for d in cfg.DECKS:
        L = lay[d["name"]]
        dax = fr.axis(_deck_nodes(cfg, d))
        pg = []
        for q in L["piers"]:
            foot = [
                x
                for x in (
                    at(dtm, *dax.en(q + L["k"] * t, t)) for t in (d["cols"] or [0.0])
                )
                if x == x
            ]
            pg.append(round(min(foot) - cfg.DATUM, 3) if foot else None)
        pv = []
        for cs in L["cross"]:
            e, n = dax.en(cs, 0)
            v = sorted(
                x
                for x in (at(dtm, e + a, n + b) for a in (-3, 0, 3) for b in (-3, 0, 3))
                if x == x
            )
            pv.append(round(v[len(v) // 2] - cfg.DATUM, 3) if v else None)
        if (
            "cut" in d
        ):  # `cut`: the ground under the deck was dug down to this level (above DATUM) after the LiDAR flight
            pg, pv = (
                [None if v is None else min(v, d["cut"]) for v in q] for q in (pg, pv)
            )
        br[d["name"]] = dict(pier_ground=pg, under_road=pv)
    out["bridges"] = br
    cfg.SAMPLES.write_text(json.dumps(out), encoding="utf-8")
    print("wrote", cfg.SAMPLES)


def build(cfg):
    fr = Frame(cfg.LAT0, cfg.LON0)
    smp = json.loads(cfg.SAMPLES.read_text(encoding="utf-8"))
    roads = _roads(cfg, fr)
    lay = layout(cfg, fr, roads)
    m = BMesh()
    # first pass: profiles, deck fits, widths
    for name, r in roads.items():
        sp, ax = smp[name], r["ax"]
        ss = sp["ss"]
        crown = _smooth(sp["crown"], 1)
        r["bare"] = profile([(s, c) for s, c in zip(ss, crown) if c is not None])
        r["gl"] = profile(list(zip(ss, _smooth(sp["gl"], 2))))
        r["gr"] = profile(list(zip(ss, _smooth(sp["gr"], 2))))
        ok = [
            s for s, c in zip(ss, sp["crown"]) if c is not None
        ]  # no LiDAR beyond the clip: end the road there
        r["ok"] = (min(ok), max(ok))
        brs = sorted(
            [d for d in cfg.DECKS if d["chain"] == name],
            key=lambda d: lay[d["name"]]["a0"],
        )
        r["brs"] = brs
        # APPROACH_T (site file): the approach road slides over to meet a deck that is off-centre on its OSM line (`t`)
        # APPROACH_HOLD (site file, default 0): metres the approach keeps the deck's full width before it narrows over 60 m
        r["side"] = None
        hold = getattr(cfg, "APPROACH_HOLD", 0.0)
        if getattr(cfg, "APPROACH_T", False) and any("t" in d for d in brs):

            def side(s, brs=brs, hold=hold):
                ds, c = min(
                    (
                        max(lay[d["name"]]["a0"] - s, s - lay[d["name"]]["a1"], 0.0),
                        sum(_t_end(d, s > lay[d["name"]]["a0"])) / 2,
                    )
                    for d in brs
                )
                return c * (1.0 - min(1.0, max(0.0, ds - hold) / 60.0))

            r["side"] = side
        if not brs:
            r["y"] = profile([(s, c - 0.1) for s, c in zip(ss, crown)])
            r["yap"] = r["y"]
            r["w0"] = lambda s, r=r: r["far"]
            continue
        pins = []
        for d in brs:
            L = lay[d["name"]]
            base = L["base"]
            pts = [
                (s - base, v)
                for s, v in zip(ss, sp["dsm"])
                if v is not None
                and base + max(4.0, L["s0"]) < s < base + min(L["L"], L["s1"]) - 4
            ]
            if "level" in d:
                # read off the LiDAR by hand (metres above the datum at the two ends), for a deck full of vehicles or too short to fit
                # three values (start, middle, end) give a vertical curve, for a long deck that rises too much for the fit below (R330)
                (ya, *ym, yb), sa, sb = d["level"], L["s0"], L["s1"]
                bow = 4 * (ym[0] - (ya + yb) / 2) if ym else 0.0
                pts = [
                    (
                        sa + (sb - sa) * i / 8,
                        ya + (yb - ya) * i / 8 + bow * (i / 8) * (1 - i / 8) + 0.12,
                    )
                    for i in range(9)
                ]
            # a flyover crossing above (NW2 and SE7 over the Henday decks) puts first returns 10 m up: keep those near the median
            # DECK_REF_PCT (site file, default 50): vehicles caught on a deck are always above it, so a busy deck uses a lower percentile
            med = float(
                np.percentile([p[1] for p in pts], getattr(cfg, "DECK_REF_PCT", 50))
            )
            near_med = [p for p in pts if abs(p[1] - med) < 1.5 or "level" in d]
            use = near_med if len(near_med) >= 8 else pts
            dropped = [p for p in pts if abs(p[1] - med) >= 1.5]
            if (
                len(near_med) >= 4
                and dropped
                and all(p[1] > med for p in dropped)
                and max(p[0] for p in near_med) - min(p[0] for p in near_med)
                < 0.6 * (max(p[0] for p in pts) - min(p[0] for p in pts))
            ):
                # the kept returns cover only part of the deck and everything dropped is above it (a vehicle over the rest): a straight
                # line, not a quadratic that swings at the uncovered end.  A long flyover's own crest drops points on both sides.
                ms = sum(p[0] for p in near_med) / len(near_med)
                co = np.polyfit(
                    [p[0] - ms for p in near_med], [p[1] for p in near_med], 1
                )
            else:
                co, ms = _fit2(use)
            d["ydeck"] = (
                lambda s, co=co, ms=ms: float(np.polyval(co, s - ms))
                - 0.12
                + getattr(
                    cfg, "DECK_LIFT", 0.0
                )  # DECK_LIFT (site file): m the decks stand higher, where the sim's ground shows through them
            )  # s along the deck way
            if "level_of" in d:
                # the level of the named deck beside it (its chain comes first), for a line whose own returns come from a railing
                o = [x for x in cfg.DECKS if x["name"] == d["level_of"]][0]
                pax, oax = (fr.axis(_deck_nodes(cfg, x)) for x in (d, o))
                d["ydeck"] = lambda s, o=o, pax=pax, oax=oax: o["ydeck"](
                    project(oax, *pax.en(s, 0), 2000)[0]
                )
            L["y0"], L["y1"] = d["ydeck"](L["s0"]), d["ydeck"](L["s1"])
            pins.append(L)
        near = lambda q: min([min(abs(q - L["a0"]), abs(q - L["a1"])) for L in pins])

        def capped(q, v):
            """A first return beside a deck, or the deck end's level where the return is higher than any road could climb (power lines)."""
            d, lv = min(
                (abs(q - L[a]), L[y])
                for L in pins
                for a, y in (("a0", "y0"), ("a1", "y1"))
            )
            inside = any(L["a0"] < q < L["a1"] for L in pins)
            return v if inside or v <= lv + 0.5 + 0.06 * d else lv + 0.1

        # bare earth under the deck ends is not the road: within 25 m of an abutment (DSM_NEAR, or a chain's `near`), where the first return is
        # well above it, use it
        crown = [
            (
                capped(q, ds - 0.12)
                if (
                    ds is not None
                    and c is not None
                    and ds - c > 0.4
                    and near(q) < r["near"]
                )
                else c
            )
            for q, c, ds in zip(ss, crown, sp["dsm"])
        ]
        apron = getattr(cfg, "APRON", 0.0)
        if apron:
            # APRON (site file): no samples under a deck or within this distance of one; the road runs straight from there to the deck
            kept = [
                (
                    None
                    if near(q) < apron or any(L["a0"] < q < L["a1"] for L in pins)
                    else c
                )
                for q, c in zip(ss, crown)
            ]
            if any(c is not None for c in kept):
                lvl = profile([(s, c) for s, c in zip(ss, kept) if c is not None])
                crown = [lvl(s) for s in ss]
        fit = getattr(cfg, "NEAR_FIT", 0.0)
        if fit:
            # NEAR_FIT (site file): within this distance of a deck end the road runs straight from the last bare-earth sample to the deck level, so
            # vehicles and sign gantries in the first returns cannot raise it
            ends = [
                e
                for L in pins
                for e in ((L["a0"], L["y0"] + 0.1), (L["a1"], L["y1"] + 0.1))
            ]
            kept = [
                (q, c)
                for q, c in zip(ss, crown)
                if c is not None
                and near(q) >= fit
                and not any(L["a0"] < q < L["a1"] for L in pins)
            ]
            lvl = profile(sorted(kept + ends))
            crown = [lvl(q) for q in ss]
        yap = profile([(s, c - 0.1) for s, c in zip(ss, _fill(crown))])
        corr = []
        for L in pins:
            corr += [
                (L["a0"], L["y0"] - yap(L["a0"])),
                (L["a1"], L["y1"] - yap(L["a1"])),
            ]
        r["yap"], r["corr"] = yap, corr

        def y_all(s, yap=yap, corr=corr):
            if s <= corr[0][0]:
                return yap(s) + corr[0][1] * max(0.0, 1 - (corr[0][0] - s) / 90.0)
            if s >= corr[-1][0]:
                return yap(s) + corr[-1][1] * max(0.0, 1 - (s - corr[-1][0]) / 90.0)
            for (sa, ca), (sb, cb) in zip(corr[:-1], corr[1:]):
                if s <= sb:
                    return yap(s) + ca + (cb - ca) * (s - sa) / ((sb - sa) or 1.0)

        r["y"] = y_all
        lift_decks(
            r,
            brs,
            lay,
            r["bare"],
            (ss[0], ss[-1]),
            getattr(cfg, "SIM_LOW", (0.0, 0.0)),
            getattr(cfg, "APP_LIFT", 0.0),
        )

        def w0(s, r=r, pins=pins, brs=brs, hold=hold):
            best = r["far"]
            for d, L in zip(brs, pins):
                ds = max(L["a0"] - s - hold, s - L["a1"] - hold, 0.0)
                lo, hi = _t_end(d, s > L["a0"])
                wd = hi - lo if "t1" in d else d["wd"]
                best = max(
                    best,
                    r["far"]
                    + (d.get("wap", wd) - r["far"]) * (1.0 - min(1.0, ds / 60.0)),
                )
            return best

        r["w0"] = w0
    cfg.LAST = (roads, lay)
    # drawn ranges per road
    for name, r in roads.items():
        ax = r["ax"]
        lo, hi = r["ok"]
        brs = r["brs"]
        fl = (40.0 if lo > 1 else 0.0, 40.0 if hi < ax.L - 7 else 0.0)
        if not brs:
            r["segs"] = [(lo, hi, fl, (False, False))]
            continue
        segs = []
        first, last = lay[brs[0]["name"]], lay[brs[-1]["name"]]
        mx = cfg.MAXAPP if r["main"] else 1e9
        mx0, mx1 = r["app"] or (mx, mx)
        fd0, fd1 = [2 * x / 3 for x in r["app"]] if r["app"] else (120.0, 120.0)
        s0 = max(lo, first["a0"] - mx0)
        segs.append(
            (
                s0,
                first["a0"],
                (fd0 if ((r["main"] or r["app"]) and s0 > lo + 1) else fl[0], 0.0),
                (False, True),
            )
        )
        for p, q in zip(brs[:-1], brs[1:]):
            segs.append(
                (lay[p["name"]]["a1"], lay[q["name"]]["a0"], (0.0, 0.0), (True, True))
            )
        s1 = min(hi, last["a1"] + mx1)
        segs.append(
            (
                last["a1"],
                s1,
                (0.0, fd1 if ((r["main"] or r["app"]) and s1 < hi - 1) else fl[1]),
                (True, False),
            )
        )
        r["segs"] = [x for x in segs if x[1] - x[0] > 1.0]
    # neighbour table: points of every drawn road at 3 m, with the level and half width there
    P = []
    for name, r in roads.items():
        r["id"] = hash(name) % 100003
        ax = r["ax"]
        for s0, s1, _f, _t in r["segs"]:
            for s in ax.stations(s0, s1, 3.0):
                e, n = ax.en(s, r["side"](s) if r["side"] else 0)
                P.append((e, n, r["y"](s), r["w0"](s) / 2, r["id"]))
    P = np.array(P)
    low_pts = low_points(cfg, fr, roads)

    def make_clip(r):
        ax, myid, y_fn = r["ax"], r["id"], r["y"]
        oth = P[P[:, 4] != myid]
        cache = {}

        def clip(s, sg, w):
            key = round(s, 3)
            if key not in cache:
                e, n, de, dn = ax.at(s)
                yv = y_fn(s)
                dx, dy = oth[:, 0] - e, oth[:, 1] - n
                d = np.hypot(dx, dy)
                near = (d < 60.0) & (np.abs(oth[:, 2] - yv) < 3.0)
                lat = -dn * dx + de * dy  # offset to the left of travel
                if r["side"]:
                    lat = lat - r["side"](s)
                cache[key] = []
                for sgn in (1, -1):
                    side = near & (lat * sgn > 0.2 * d)
                    if side.any():
                        gap = (np.abs(lat[side]) - oth[side, 3] - w / 2).min()
                        cache[key].append(max(0.3, gap / 2 - 0.15))
                    else:
                        cache[key].append(1e9)
                off = r["side"](s) if r["side"] else 0.0
                for j, gap in enumerate(low_gaps(low_pts, myid, ax, s, yv, w, off)):
                    cache[key][j] = min(cache[key][j], gap)
            return cache[key][0 if sg > 0 else 1]

        return clip

    for name, r in roads.items():
        clip = make_clip(r)
        for s0, s1, fd, tp in r["segs"]:
            # WALLED (site file): the fill between two decks stands between retaining walls
            walled = getattr(cfg, "WALLED", False) and all(tp)
            ends = []
            for d in r["brs"]:
                L = lay[d["name"]]
                for q, a in ((s0, "s1"), (s1, "s0")):
                    if abs(q - L["base"] - L[a]) < 0.01:
                        ends.append(
                            (
                                q,
                                L["k"],
                                (
                                    _t_end(d, a == "s1")
                                    if r["side"]
                                    else (-d["wd"] / 2, d["wd"] / 2)
                                ),
                                lambda x, d=d, c=L[a]: d["ydeck"](c + x),
                            )
                        )
            rax = _skew_road(r["ax"], s0, s1, ends, r["side"])
            # the lines of the deck it joins
            d = deck_at(r["brs"], lay, s0, s1)
            lines = (
                deck_lines(d, *d.get("t", (-d["wd"] / 2, d["wd"] / 2)))
                if d and not r["rail"]
                else None
            )
            # APP_LIFT (site file): m the approaches stand higher than usual, where patches of the sim's ground still show
            up = getattr(cfg, "APP_LIFT", 0.0)
            y_app = (
                (lambda s, r=r: max(r["y"](s), r["bare"](s) + LIFT + up))
                if up
                else r["y"]
            )
            # APP_WHOLE (site file): the approaches run all the way down, where the sim's ground has none of the fill
            whole, ground = getattr(cfg, "APP_WHOLE", False), r["bare"]
            if whole:
                ground = lambda s, r=r: min(r["bare"](s), r["gl"](s), r["gr"](s))
            # SIM_LOW (site file): m the sim's ground lies under the LiDAR's before and after the bridge (measured in the sim): the
            # approach is an embankment on that ground, with a longer way down
            low = getattr(cfg, "SIM_LOW", (0.0, 0.0))
            for a, b, dv, dk in (
                [(s0, s1, (not tp[0], not tp[1]), tp)]
                if whole
                else short_segs([(s0, s1, fd, tp)], y_app, ground)
            ):
                drop = low[0] if dk[1] else low[1] if dk[0] else 0.0
                dive, g_sim = DIVE, ground
                if drop:
                    dive = min(max(DIVE, 11.0 * drop), s1 - s0 - 4.0)
                    n = min(s1 - s0, dive + HOLD)
                    a, b = (s1 - n, s1) if dk[1] else (s0, s0 + n)
                    g_sim = lambda s, g=ground, k=drop: g(s) - k
                # CAUSEWAY (site file): (level of the sim's ground, metres before, metres after): the approach is a bank at the road's own
                # level for that far, where the sim has the causeway too low; None = no bank on that side; "join" = up to the next bridge
                bank = getattr(cfg, "CAUSEWAY", None)
                n = bank and (bank[1] if dk[1] else bank[2])
                if n:
                    dive, g_sim = DIVE, lambda s, g=bank[0]: g
                    if n == "join":
                        a, b, dv = s0, s1, (False, False)
                    else:
                        n = min(s1 - s0, n + DIVE)
                        a, b = (s1 - n, s1) if dk[1] else (s0, s0 + n)
                # sim-track.json: the sim's ground along the track past the approaches; where it sags below the real one, the bank runs
                # on until the two meet
                sag = _sag(cfg, r, y_app, s1 if dk[1] else s0, dk) if drop else None
                if sag:
                    n = min(s1 - s0, sag[0])
                    if n > b - a:
                        a, b = (s1 - n, s1) if dk[1] else (s0, s0 + n)
                        g_sim = lambda s, f=sag[1], y=y_app: y(s) - f(s)
                        dive = min(max(DIVE, 11.0 * sag[1](a if dk[1] else b)), n / 3)
                short_road(
                    m,
                    rax,
                    a,
                    b,
                    y_app,
                    r["w0"],
                    g_sim,
                    dv,
                    dk,
                    (lambda s, sg, w: 0.3) if walled else clip,
                    min(r["slope"], 2.0),
                    CONC if walled else r["side_sw"],
                    r["rail"],
                    r["ax"] if r["side"] else None,
                    # APP_UNDER (site file): deeper where the sim draws its ground below the LiDAR's
                    getattr(cfg, "APP_UNDER", UNDER),
                    dive,
                    lines,
                )
    # decks
    rep = []
    for d in cfg.DECKS:
        r = roads[d["chain"]]
        ax, L = r["ax"], lay[d["name"]]
        sub = Axis([ax.en(s, 0) for s in ax.stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        square = sub
        sub = _skew_deck(sub, L["k"], yl, d)
        sm = smp["bridges"][d["name"]]
        slab = 0.3
        under_y = max(v for v in sm["under_road"] if v is not None)
        top = min(yl(q - L["s0"]) for q in (L["piers"] or [(L["s0"] + L["s1"]) / 2]))
        dspan = min(
            d["dmax"],
            max(
                1.6,
                max(d["spans"])
                / (12.0 if d.get("rail") else 22.0 if d["gsw"] == "RUST" else 20.0),
            ),
        )
        # the published clearance over each road under the deck caps the girder depth; where the LiDAR deck cannot give it (the
        # clearance is quoted over a lower road than the one at a crossing), keep the span-based depth
        room = min(
            yl(cs - L["s0"]) - slab - pv
            for cs, pv in zip(L["cross"], sm["under_road"])
            if pv is not None
        )
        allowed = room - d["clr"] - 0.1
        depth = dspan if allowed < 1.6 else min(dspan, allowed)
        g0 = (
            lambda s, r=r, L=L, sub=sub: r["yap"](L["a0"] if s < sub.L / 2 else L["a1"])
            - 0.1
        )
        inner = d.get("inner", +1 if r["inner"] else 0)
        tlo, thi = d.get(
            "t", (-d["wd"] / 2, d["wd"] / 2)
        )  # `t`: lateral extent off the OSM line (one structure, two lines)
        if d.get("draw"):
            pq = [q - L["s0"] for q in L["piers"]]
            d["draw"](m, sub, yl, tlo, thi, d, pq, sm["pier_ground"], g0)
        elif d.get("rail"):
            rail_deck(
                m,
                sub,
                0.0,
                sub.L,
                yl,
                d["wd"],
                g0,
                d["rail"],
                n_girders=d["n"],
                depth=depth,
                slab=slab,
                girder_sw=globals()[d["gsw"]],
                edges=(tlo, thi),
                through=d.get("through", 0.0),
            )
        else:
            girder_deck(
                m,
                sub,
                0.0,
                sub.L,
                yl,
                tlo,
                thi,
                g0,
                n_girders=d["n"],
                depth=depth,
                slab=slab,
                inner=inner,
                sidewalk=d.get("sidewalk", 0),
                sidewalk_w=d.get("sidewalk_w", 2.0),
                rail_sw=d.get("rail_sw", getattr(cfg, "RAIL_SW", None)),
                left_sign=+1,
                carriage=d.get("carriage", d["wd"] - 0.9),
                lanes=d["lanes"],
                lamp_step=d["lamps"],
                girder_sw=globals()[d["gsw"]],
                t_c=d.get("t_c", (tlo + thi) / 2),
                bare=d.get("bare"),
            )
        deck, deck_ax = d, sub
        for i, (q, pg) in enumerate(
            [] if d.get("draw") else zip(L["piers"], sm["pier_ground"])
        ):
            d = dict(deck, **deck.get("piers", {}).get(i, {}))
            sub = square if d.get("square") else deck_ax
            qq = q - L["s0"]
            ys = yl(qq) - slab - depth - 0.15
            gy = (pg if pg is not None else under_y) - 0.4
            cols = d["cols"] or [0.0]
            if d.get("legs"):
                # slant-legged rigid frame (`legs` = horizontal run per metre of drop): each leg leaves the deck at the pier station and
                # lands outward, away from the main span, on the side slope; a thin steel plate leg under each outer girder line
                gsw = globals()[d["gsw"]]
                out = 1.0 if qq > sub.L / 2 else -1.0
                h = ys - gy
                for t in d.get("leg_t", (tlo + 1.2, thi - 1.2)):
                    beam(
                        m,
                        sub.p3(qq, t, ys),
                        sub.p3(qq + out * d["legs"] * h, t, gy),
                        1.4,
                        0.5,
                        gsw,
                    )
                    prism(
                        m,
                        nose_plan(
                            sub,
                            qq + out * d["legs"] * h,
                            t,
                            1.2,
                            0.8,
                            0.0,
                            (False, False),
                        ),
                        gy - 0.6,
                        gy + 0.4,
                        CONC,
                    )
                continue
            if d.get("wall"):
                # solid wall pier (`wall` = half thickness at the base, at the top, height of the flare under the girders), from 0.8 m
                # inside the outer edge to the inner edge
                bt, tt, fh = d["wall"]
                wc, hw = (tlo + 0.8 + thi) / 2, (thi - tlo - 0.8) / 2
                base = nose_plan(sub, qq, wc, bt, hw, 0.0, (False, False))
                prism(m, base, gy, ys - fh, CONC)
                frustum(
                    m,
                    base,
                    nose_plan(sub, qq, wc, tt, hw, 0.0, (False, False)),
                    ys - fh,
                    ys,
                    CONC,
                )
                continue
            if d.get("shafts"):
                # rectangular shafts straight up to the beams, no cap (`shafts` = half thickness, [(right, left) edges of each])
                ht, edges = d["shafts"]
                for a, b in edges:
                    prism(
                        m,
                        nose_plan(
                            sub, qq, (a + b) / 2, ht, (b - a) / 2, 0.0, (False, False)
                        ),
                        gy,
                        ys + 0.05,
                        CONC,
                    )
                continue
            for t in cols:
                e, nn = sub.en(qq, t)
                cyl(m, e, nn, d["r"], d["r"], gy, ys - 1.2, CONC, n=14)
            if len(cols) > 1:
                # `cap_mid`: the cap is centred on the columns, for a deck that is off-centre on its OSM line
                tm = (min(cols) + max(cols)) / 2 if d.get("cap_mid") else 0.0
                prism(
                    m,
                    nose_plan(
                        sub, qq, tm, 0.9, max(cols) - tm + 1.2, 0.0, (False, False)
                    ),
                    ys - 1.2,
                    ys,
                    CONCD,
                )
            else:  # hammerhead: a cap as wide as the girders, tapering to the column
                half = d["wd"] / 2 - 1.0
                prism(
                    m,
                    nose_plan(sub, qq, cols[0], 1.1, half, 0.0, (False, False)),
                    ys - 0.6,
                    ys,
                    CONC,
                )
                frustum(
                    m,
                    nose_plan(sub, qq, cols[0], 1.1, d["r"] + 0.2, 0.0, (False, False)),
                    nose_plan(sub, qq, cols[0], 1.1, half, 0.0, (False, False)),
                    ys - 1.8,
                    ys - 0.6,
                    CONC,
                )
        rep.append(
            (
                d["name"],
                d["ab"],
                L["order"],
                round(L["s0"], 1),
                round(L["s1"], 1),
                round(L["L"], 1),
                round(float(L["clr"]), 1),
                round(L["unc"], 1),
                round(depth, 2),
                round(under_y + cfg.DATUM, 2),
                round(top + cfg.DATUM, 2),
                round(room - depth, 1),
                d["clr"],
            )
        )
    print(
        "decks (name, Alberta, span order, abut0, abut1, osm way length, pier clearance, uncovered, girder depth, road under, "
        "deck top, least soffit clearance over a road under it, published clearance):"
    )
    for x in rep:
        print("  ", x)
    return dict(
        code=cfg.CODE,
        title=cfg.TITLE,
        lat0=cfg.LAT0,
        lon0=cfg.LON0,
        alt=cfg.DATUM,
        parts=[(cfg.MODEL, m)],
        frame=fr,
        views=cfg.VIEWS,
        preview=dict(span=cfg.PREVIEW_SPAN, water=False),
    )
