"""Plain bridges from a data table: creek and river bridges, overpasses, footbridges and railway spans around Edmonton and along Highway 2.

plain_bridges.json holds one record per code, each with its decks.  A deck: `nodes` (lat, lon: the OSM line with 155 m before and after),
`a0` (deck start on that line), `L`, `spans`, `t` (right, left edge from the line), `lev` (deck level at start, middle and end), `prof`
([station, ground right, centre, left]), `skew` (metres along per metre to the left), `type` (Alberta's span codes), `kind` (road, rail,
path), `lanes`, `walk` (side of a footway), `surf`.  Sourced: plan (OSM), spans, width and skew (Alberta's bridge file, `ab`), levels and edges
(LiDAR where `lid`; otherwise the sim's own ground, in metres from the anchor, measured 2026-12-28).  `shift`: metres the line was moved sideways onto the road in the sim's photo.  Assumed: girder count and depth, pier form, colours, railings.  docs/edmonton-bridges/plain-bridges.md lists them all.

Without LiDAR (`lid` false) the model stands on the sim's own ground at the start of its first deck.
"""

import json
import math
from pathlib import Path

from approach import DIVE, FILL, GRADE, HOLD, SIDE, SLOPE, UNDER, crest
from bridgelib import *
from interchange import AHEAD, LIFT, LIP, _skew_deck, _track, rail_deck
from railspan import open_girders
from t2lib import girder_deck

DATA = {
    r["code"]: r
    for r in json.loads(
        (Path(__file__).resolve().parent / "plain_bridges.json").read_text(
            encoding="utf-8"
        )
    )
}
for (
    _r
) in (
    DATA.values()
):  # a deck can be hidden by itself (`hidden` on the deck), a whole site by `hidden` on the record
    _r["decks"] = [d for d in _r["decks"] if not d.get("hidden")] or _r["decks"]
STEEL = {
    "WG",
    "RB",
    "RG",
    "CB",
    "CBC",
    "CBT",
    "RM",
    "FM",
    "DT",
    "TH",
    "PT",
    "SSC",
    "SSF",
    "LF",
}


def order():
    return [c.lower() for c in DATA]


def on_ground():
    return {c.lower(): 0.1 for c, r in DATA.items() if not r["decks"][0]["lid"]}


def _interp(prof, col):
    P = [(p[0], p[col]) for p in prof]

    def f(s):
        if s <= P[0][0]:
            return P[0][1]
        for (a, u), (b, v) in zip(P, P[1:]):
            if s <= b:
                return u + (v - u) * (s - a) / (b - a)
        return P[-1][1]

    return f


TAPER = 8.0  # m


def _road(m, ax, sg, y0, d, lo, hi, gnd, k, sw, lines=()):
    """The approach from the deck's end: eases to the ground, holds, then dives (as approach.py).  sg: +1 after the deck, -1 before it."""
    L = d["L"]
    lid = gnd is not None
    base = ax.a0 + (L if sg > 0 else 0.0)
    room = (ax.L - base if sg > 0 else base) - 0.5
    # "walled": the approach stands between walls, where a slope would spread over a ramp beside it
    out_, face = (0.02, CONCD) if d.get("walled") else (SLOPE, GRASS)
    # "wapp": {"-1": [lo, hi]}: the sim's road is narrower than the deck; the approach narrows to that in TAPER metres
    lo1, hi1 = d.get("wapp", {}).get(str(sg), (lo, hi))
    wide = lambda q: min(1.0, q / TAPER)
    lo_ = lambda q: lo + (lo1 - lo) * wide(q)
    hi_ = lambda q: hi + (hi1 - hi) * wide(q)
    S = lambda q: base + sg * q
    rows, y = [], y0
    drop = y0 - gnd[1](L + 8.0 if sg > 0 else -8.0) if lid else 0.0
    if sg in d.get("noapp", ()):  # it runs on into another deck
        return
    n = int(min(room, (150.0 if drop > 4.0 else 80.0) if lid else 18.0) / 4.0)
    # the railway abutment's top shows, so the ballast starts behind it
    Q = [1.6 if d["kind"] == "rail" else 0.0] + [4.0 * i for i in range(1, n + 1)]
    if lid and d["kind"] == "road" and n:
        Q.insert(1, 1.0)
    up = 0.12 if d["kind"] == "path" else LIFT
    want = [gnd[1](q + L if sg > 0 else -q) + up if lid else 0.0 for q in Q]
    for i, q in enumerate(Q):
        if lid:
            st = q + L if sg > 0 else -q
            c, l, r = gnd[1](st), gnd[2](st), gnd[0](st)
        else:
            c = l = r = 0.0
        if i:
            g = GRADE * (q - rows[-1][0] if q == 1.0 or rows[-1][0] == 1.0 else 4.0)
            # up to LIP in the first metre: the sim's ground is often just above the deck there
            y += max(
                -g * (1.3 if drop > 4.0 else 1.0),
                min(
                    LIP if q == 1.0 else g,
                    max(w for p, w in zip(Q[i:], want[i:]) if p - q <= AHEAD) - y,
                ),
            )
        rows.append([q, y, c, l, r])
    if len(rows) < 3:
        return
    hold = 4.0 if not lid else (8.0 if d["kind"] == "path" else HOLD)
    dive = 12.0 if not lid else DIVE
    on = next((r[0] for r in rows if r[0] >= hold and r[1] - r[2] <= FILL), rows[-1][0])
    rows = [r for r in rows if r[0] <= on + dive]
    end = rows[-1][0]
    out = []
    for q, yv, c, l, r in rows:
        sink = 0.0
        if end - q < dive:
            u = 1 - (end - q) / dive
            low = max(
                c - 3.5, min(c, l, r)
            )  # the lower edge, or it stays out of the ground as a tongue where the road is banked
            sink = u * u * (3 - 2 * u) * max(0.0, yv - low + d.get("under", UNDER))
        y = yv - sink - (0.03 if q < 4 else 0.0)
        out.append((q, y, max(0.3, y - l + 0.3), max(0.3, y - r + 0.3)))

    def p3(q, t, y):
        s = S(q) + k * t * max(0.0, 1.0 - q / 24.0)
        return ax.p3(s, t, y)

    for a, b in zip(out, out[1:]):
        c = ax.p3(S((a[0] + b[0]) / 2), (lo + hi) / 2, (a[1] + b[1]) / 2 - 6)
        m.poly(
            [
                p3(a[0], lo_(a[0]), a[1]),
                p3(b[0], lo_(b[0]), b[1]),
                p3(b[0], hi_(b[0]), b[1]),
                p3(a[0], hi_(a[0]), a[1]),
            ],
            sw,
            c,
        )
        for edge, side, j in ((hi_, 1, 2), (lo_, -1, 3)):
            ha, hb = min(a[j], SIDE), min(b[j], SIDE)
            toe = [
                p3(b[0], edge(b[0]) + side * out_ * hb, b[1] - hb),
                p3(a[0], edge(a[0]) + side * out_ * ha, a[1] - ha),
            ]
            m.poly(
                [p3(a[0], edge(a[0]), a[1]), p3(b[0], edge(b[0]), b[1]), *toe], face, c
            )
            if max(a[j], b[j]) > SIDE + 0.05:
                foot = [
                    p3(a[0], edge(a[0]) + side * out_ * ha, a[1] - a[j] - 0.01),
                    p3(b[0], edge(b[0]) + side * out_ * hb, b[1] - b[j] - 0.01),
                ]
                m.poly(toe[::-1] + foot[::-1], CONCD, c)
    # the deck's lines, dashes 3 m long every 9 m counted from the deck
    for t, sw_, dash in lines:
        if not lo1 < t < hi1:
            continue
        for a, b in zip(out, out[1:]):
            for i in range(int(a[0] // 9.0), int(b[0] // 9.0) + 1) if dash else (0,):
                u, v = (9.0 * i + 4.0, 9.0 * i + 7.0) if dash else (a[0], b[0])
                u, v = max(u, a[0]), min(v, b[0])
                if v - u > 0.05:
                    at = lambda q: a[1] + (b[1] - a[1]) * (q - a[0]) / (b[0] - a[0])
                    m.poly(
                        [
                            p3(q, t + e, at(q) + 0.02)
                            for q, e in ((u, -0.08), (v, -0.08), (v, 0.08), (u, 0.08))
                        ],
                        sw_,
                        ax.p3(S((u + v) / 2), t, at((u + v) / 2) - 6),
                    )
    if d["kind"] == "rail":
        ln = S(0.0), S(max(4.0, end - 6.0))
        yq = lambda s: _interp([(r[0], r[1]) for r in out], 1)(abs(s - base))
        _track(m, ax, min(ln), max(ln), yq, (0.0,))


def _piers(m, sub, d, y, under, piers, foot, lo, hi):
    """under: depth from the deck top to the girders' soles."""
    w, c = hi - lo, (lo + hi) / 2
    over = any(x[2] in ("road", "rail") for x in d["x"])
    piles = (
        "TIMBER" in d["psh"]
        or "STEEL" in d["psh"]
        or not d["ab"]
        and not over
        and max(d["spans"]) < 16
    )
    for q, g in zip(piers, foot):
        top = y(q) - under - 0.02
        h = top - g
        if d["kind"] == "path":
            sw = TIMBER if "TT" in d["type"] else CONC
            for t in (c - w / 4, c + w / 4) if h > 5 or sw == TIMBER else (c,):
                beam(m, sub.p3(q, t, g - 1.0), sub.p3(q, t, top - 0.3), 0.4, 0.4, sw)
            beam(
                m,
                sub.p3(q, lo + 0.1, top - 0.2),
                sub.p3(q, hi - 0.1, top - 0.2),
                0.45,
                0.4,
                sw,
            )
            continue
        cap = 0.75 if not piles else 0.6
        prism(
            m,
            nose_plan(sub, q, c, 0.5, w / 2 - 0.5, 0.0, (False, False)),
            top - cap,
            top,
            TIMBER if "TIMBER" in d["psh"] else CONC,
        )
        if piles and h < 14:
            n = max(4, round((w - 1.2) / 1.7) + 1)
            for i in range(n):
                t = lo + 0.8 + (w - 1.6) * i / (n - 1)
                beam(
                    m,
                    sub.p3(q, t, g - 1.0),
                    sub.p3(q, t, top - cap + 0.05),
                    0.34,
                    0.34,
                    TIMBER if "TIMBER" in d["psh"] else RUST,
                )
        elif over and h < 14:
            n = max(2, round(w / 5.0))
            for i in range(n):
                e, z = sub.en(q, lo + w * (i + 0.5) / n)
                cyl(m, e, z, 0.5, 0.5, g - 0.6, top - cap + 0.05, CONC, n=10)
        elif h > 22:  # tall: two tapered shafts with a tie
            for t in (c - w * 0.3, c + w * 0.3):
                b, a = nose_plan(sub, q, t, 1.3, 1.5, 0.0, (False, False)), nose_plan(
                    sub, q, t, 0.7, 1.0, 0.0, (False, False)
                )
                frustum(m, b, a, g - 1.0, top - cap + 0.05, CONC)
            for f in (0.45,) if h < 40 else (0.33, 0.66):
                yy = g + h * f
                beam(
                    m,
                    sub.p3(q, c - w * 0.3, yy),
                    sub.p3(q, c + w * 0.3, yy),
                    0.9,
                    1.3,
                    CONC,
                )
        else:
            prism(
                m,
                nose_plan(sub, q, c, 0.45, w / 2 - 1.4, 0.7),
                g - 1.0,
                top - cap + 0.05,
                CONC,
            )


def _pony(m, sub, a, b, y, lo, hi, h, sw, chord, web):
    n = max(4, 2 * round((b - a) / (2 * max(1.6, h * 1.1))))
    n = min(n, 16)
    for t in (lo, hi):
        truss_plane(
            m,
            sub,
            t,
            a + 0.15,
            b - 0.15,
            h,
            lambda s: y(s) - 0.15,
            n,
            chord=chord,
            web=web,
            sw=sw,
            top_fn=lambda f: y(a + (b - a) * f)
            + h * (0.55 + 0.45 * min(1.0, 4 * f, 4 * (1 - f))),
            counters=False,
        )


def _path(m, sub, y, d, lo, hi, piers, foot, ground):
    L, big = d["L"], max(d["spans"])
    timber = "TT" in d["type"]
    dep = (
        0.35
        if big < 18
        else min(1.6, big / 26) if "WG" in d["type"] or big > 36 else 0.45
    )
    ribbon(
        m,
        sub,
        0.0,
        L,
        lo,
        hi,
        lambda s: y(s) - 0.2,
        y,
        TIMBER if timber else CONC,
        step=8.0,
    )
    sw = TIMBER if timber else RUST
    for t in (lo + 0.35, hi - 0.35):
        ribbon(
            m,
            sub,
            0.0,
            L,
            t - 0.14,
            t + 0.14,
            lambda s: y(s) - 0.2 - dep,
            lambda s: y(s) - 0.2,
            sw,
            step=8.0,
        )
    st = [0.0, *piers, L]
    if big > 17 and not timber and dep < 0.5:
        for a, b in zip(st, st[1:]):
            _pony(
                m,
                sub,
                a,
                b,
                y,
                lo - 0.12,
                hi + 0.12,
                1.5,
                RUST,
                (0.16, 0.16),
                (0.09, 0.09),
            )
    else:
        for t in (lo + 0.08, hi - 0.08):
            railing(
                m,
                sub,
                0.0,
                L,
                t,
                y,
                h=1.3,
                post_step=2.5,
                sw_post=TIMBER if timber else RAILSTEEL,
                rails=3,
                step=8.0,
                post_w=0.09,
            )
    for s in (0.0, L):
        a, b = (s - 1.0, s) if s == 0 else (s, s + 1.0)
        ribbon(
            m,
            sub,
            a,
            b,
            lo - 0.3,
            hi + 0.3,
            min(y(s) - dep - 0.8, ground(s) - 1.2),
            y(s) - 0.25,
            CONCD,
        )
    return 0.2 + dep


def deck(m, fr, d, alt):
    base = fr.axis([tuple(p) for p in d["nodes"]])
    base.a0 = d["a0"]
    L, (lo, hi), k = d["L"], d["t"], d["skew"]
    e = [v - (alt if d["lid"] else 0.0) for v in d["lev"]]
    y = (
        lambda s: e[0]
        + (e[2] - e[0]) * s / L
        + (e[1] - (e[0] + e[2]) / 2) * 4 * s / L * (1 - s / L)
    )
    pts = [
        base.at(d["a0"])[:2],
        *[p for p, c in zip(base.p, base.cum) if d["a0"] + 1.0 < c < d["a0"] + L - 1.0],
        base.at(d["a0"] + L)[:2],
    ]
    sub = Axis(pts)
    prof = [[p[0], *(v - (alt if d["lid"] else 0.0) for v in p[1:])] for p in d["prof"]]
    G = [_interp(prof, i) for i in (1, 2, 3)] if prof else None
    if (
        G
    ):  # the deck is the high point: raise its ends until the approaches need not climb above them (y reads `e`)
        need = 0.12 if d["kind"] == "path" else LIFT
        q, ups = min(6.0, L / 2), []
        for s, sg in ((0.0, -1), (L, 1)):
            room = (base.L - d["a0"] - L if sg > 0 else d["a0"]) - 0.5
            goal = lambda x, s=s, sg=sg: G[1](s + sg * x) + need
            grade = (y(s) - y(s - sg * q)) / q
            on = sg in d.get("noapp", ())  # it runs on into another deck
            ups.append(0.0 if on else crest(y(s), grade, goal, max(0.0, room))[0])
        e = [e[0] + ups[0], e[1] + sum(ups) / 2, e[2] + ups[1]]
    ground = (lambda s: min(G[1](s), y(s) - 0.4)) if G else (lambda s: -1.0)
    piers, q = [], 0.0
    for w in d["spans"][:-1]:
        q += w
        piers.append(q)
    low = lambda q: min(g(q) for g in G) if G else d.get("foot", -7.0)
    foot = [low(q) for q in piers]
    ks = _skew_deck(sub, k, y, dict(t=(lo, hi), wd=hi - lo))
    span = max(d["spans"])
    typ = set(d["type"].replace(",", " ").split())
    w, c = hi - lo, (lo + hi) / 2
    surf = {"gravel": PIERBEIGE, "wood": TIMBER}.get(d["surf"], ASPHALT)
    lines = []
    st = [0.0, *piers, L]
    long_ = max(range(len(d["spans"])), key=lambda i: d["spans"][i])
    if d["kind"] == "path":
        under = _path(m, ks, y, d, lo, hi, piers, foot, ground)
        _piers(m, ks, d, y, under, piers, foot, lo, hi)
        surf = CONC if surf == ASPHALT else surf
    elif d["kind"] == "rail" and d["hw"] in ("light_rail", "subway"):
        dep = max(0.8, span / 18)
        rail_deck(
            m,
            ks,
            0.0,
            L,
            y,
            w,
            ground,
            1,
            n_girders=4,
            depth=dep,
            girder_sw=CONC,
            edges=(lo, hi),
        )
        _piers(m, ks, d, y, 0.55 + dep, piers, foot, lo, hi)
        surf = BALLAST
    elif d["kind"] == "rail":
        open_girders(
            m,
            ks,
            y,
            lo,
            hi,
            dict(steel=dict(depth=min(2.6, max(0.9, span / 12)))),
            piers,
            foot,
            ground,
        )
        if "TH" in typ:
            for a, b in zip(st, st[1:]):
                ax2 = Axis([ks.en(a, c), ks.en(b, c)])
                through_truss_span(
                    m,
                    ax2,
                    0.0,
                    b - a,
                    w / 2 + 0.3,
                    y((a + b) / 2) - 0.6,
                    max(6, 2 * round((b - a) / 14)),
                    lambda f_: 9.0,
                    sw=GREY,
                    chord=(0.5, 0.55),
                    web=(0.28, 0.34),
                )
        surf = BALLAST
    else:
        truss = typ & {"TH", "PT", "DT"}
        steel = bool(typ & STEEL) or not typ and span > 34
        timber = "TT" in typ and not truss
        s_ = (
            span
            if not truss
            else max([v for i, v in enumerate(d["spans"]) if i != long_] or [9.0])
        )
        dep = (
            min(3.4, max(0.7, s_ / 25))
            if steel and not truss
            else (
                0.6
                if truss and "DT" not in typ
                else 1.6 if truss else max(0.45, s_ / 21)
            )
        )
        new = (int(d["yr"][:4]) if d["yr"][:4].isdigit() else 1980) >= 1974
        gsw = TIMBER if timber else (RUST if new else GREY) if steel else CONC
        n = max(4, min(9, round(w / (2.6 if steel else 1.9))))
        carriage = min(
            w - 1.4 - (2.2 if d["walk"] else 0.0),
            d["lanes"] * 3.7 if d["lanes"] > 1 else 4.6,
        )
        tc = c - (1.1 * d["walk"] if d["walk"] else 0.0)
        inner = d.get("inner") or []
        girder_deck(
            m,
            ks,
            0.0,
            L,
            y,
            lo,
            hi,
            ground,
            n_girders=n,
            depth=dep,
            slab=0.25,
            inner=inner[0] if inner else 0,
            sidewalk=d["walk"] or 0,
            sidewalk_w=1.9,
            carriage=carriage,
            lamp_step=0.0,
            girder_sw=gsw,
            lanes=d["lanes"],
            t_c=tc,
            paint=d["surf"] == "paved" and w > 6.5,
            top_sw=surf,
        )
        if d["surf"] == "paved" and w > 6.5:  # the same lines on the approaches
            half, n_ = carriage / 2, d["lanes"]
            lines = [(tc + half, YELLOWR, False), (tc - half, WHITE, False)]
            lines += [
                (tc - half + i * carriage / n_, WHITE, True) for i in range(1, n_)
            ]
        under = 0.25 + dep + 0.12
        _piers(m, ks, d, y, under, piers, foot, lo, hi)
        a, b = st[long_], st[long_ + 1]
        tsw = GREY if not new else RUST
        if "TH" in typ:
            tt = w / 2 + 0.45
            ax2 = Axis([ks.en(a, c), ks.en(b, c)])
            f = lambda s: y(a + s)
            through_truss_span(
                m,
                ax2,
                0.0,
                b - a,
                tt,
                f((b - a) / 2) - 0.55,
                max(6, 2 * round((b - a) / 12)),
                lambda f_: 7.2,
                sw=tsw,
                chord=(0.4, 0.45),
                web=(0.22, 0.28),
            )
        elif "PT" in typ:
            _pony(
                m, ks, a, b, y, lo - 0.3, hi + 0.3, 3.0, tsw, (0.35, 0.35), (0.2, 0.2)
            )
        elif "DT" in typ:
            for i, v in enumerate(d["spans"]):
                if v > 45:
                    a, b = st[i], st[i + 1]
                    h, top = max(4.5, v / 11), y((a + b) / 2) - under - 0.45
                    N = max(6, 2 * round(v / 13))
                    for t in (c - w * 0.32, c + w * 0.32):
                        S = truss_plane(
                            m,
                            ks,
                            t,
                            a + 0.4,
                            b - 0.4,
                            lambda s: y(s) - under - 0.4,
                            lambda s: y(s) - under - 0.4 - h,
                            N,
                            chord=(0.55, 0.6),
                            web=(0.35, 0.4),
                            sw=tsw,
                        )
                    for j, s in enumerate(S):
                        beam(
                            m,
                            ks.p3(s, c - w * 0.32, y(s) - under - 0.4 - h),
                            ks.p3(s, c + w * 0.32, y(s) - under - 0.4 - h),
                            0.3,
                            0.35,
                            tsw,
                        )
                        if j % 2 == 0:
                            for p, r in ((0.4, 0.4 + h), (0.4 + h, 0.4)):
                                beam(
                                    m,
                                    ks.p3(
                                        s + (0.2 if p > r else 0),
                                        c - w * 0.32,
                                        y(s) - under - p,
                                    ),
                                    ks.p3(
                                        s + (0.2 if p > r else 0),
                                        c + w * 0.32,
                                        y(s) - under - r,
                                    ),
                                    0.2,
                                    0.2,
                                    tsw,
                                )
    for sg in (-1, 1):
        s = 0.0 if sg < 0 else L
        _road(m, base, sg, y(s), d, lo, hi, G, k, surf, lines)


# The creek's surface under a deck, where the sim's water stops at the road in the aerial (it draws no water polygons of ours).
# (level, s0, s1 along the deck from its start, t0, t1 across it): from bank to bank and from water to water
CREEK = {"Z518": (613.35, 4.0, 15.5, -7.0, 6.0)}


def _creek(m, ax, a0, alt, level, s0, s1, t0, t1):
    y = level - alt
    m.mat = "glass"  # the palette colour with a gloss
    m.poly(
        [ax.p3(a0 + s, t, y) for s, t in ((s0, t0), (s1, t0), (s1, t1), (s0, t1))],
        BLACKST,
        ax.p3(a0 + (s0 + s1) / 2, 0.0, y - 1.0),
    )
    m.mat = None


def build(code):
    r = DATA[code]
    D = r["decks"]
    if D[0]["lid"]:
        la, lo = r["centre"]
        alt = math.floor(min(min(d["lev"]) for d in D) * 10) / 10
    else:  # on the bank, 10 m before the first deck
        f = Frame(*D[0]["nodes"][0])
        la, lo = f.ll(*f.axis([tuple(p) for p in D[0]["nodes"]]).en(D[0]["a0"] - 10.0))
        alt = r.get("alt", 700.0)
    fr = Frame(la, lo)
    m = BMesh()
    for d in D:
        deck(m, fr, d, alt)
    ax = fr.axis([tuple(p) for p in D[0]["nodes"]])
    if code in CREEK:
        _creek(m, ax, D[0]["a0"], alt, *CREEK[code])
    return dict(
        code=code,
        title=r["title"],
        lat0=la,
        lon0=lo,
        alt=alt,
        parts=[(r["model"], m)],
        frame=fr,
        axis=ax,
        views=[("a", r.get("az", 205.0), 24.0)],
        preview=dict(span=max(50.0, max(d["L"] for d in D) * 1.6), water=False),
    )
