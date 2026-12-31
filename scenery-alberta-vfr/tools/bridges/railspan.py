"""Open-deck steel girder railway spans, and railway bridges on the sim's own ground (sites without LiDAR).

open_girders is an interchange.py `draw` deck: ties straight on two plate girders, concrete piers and abutments, pipe handrails.  The deck may
give `steel` = dict(sw (girder swatch), depth, rail (sides with a handrail, +1 left, -1 right)).
mixed is a `draw` deck of several kinds of spans: `kinds` = one letter a span ("t" timber trestle, "g" deck girders, "w" the girders over a
steel tower, "x" a deck truss, "h" a through truss, "f" earth fill down to `bank` = [(station, level)]), `steel` = dict(sw, depth, truss (its height), rail, track (False: no rails left)),
`pier` = "conc" (concrete shafts under the girders' ends) or "timber" (double bents).
on_ground builds a whole site for gen_bridges.ON_GROUND: the origin is on the bank 4 m before the deck, the track level at the ground there.
Form from Street View of Z446, Z447 (May 2026) and Z466 (June 2026).  Assumed: member sizes.
"""

from bridgelib import *
from interchange import _track, rail_deck
import numpy as np
from trestle import timber_deck


def girders(m, ax, a, b, y, lo, hi, depth, sw, rail=(1, -1), track=True):
    """One open-deck span: ties as a slab with rails, two plate girders with flanges and stiffeners, handrails."""
    c = (lo + hi) / 2
    ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 0.3, y, TIMBER, step=12.0)
    if track:
        _track(m, ax, a, b, y, (0.0,))
    for t in (c - 1.0, c + 1.0):
        ribbon(
            m,
            ax,
            a + 0.05,
            b - 0.05,
            t - 0.06,
            t + 0.06,
            lambda s: y(s) - 0.3 - depth,
            lambda s: y(s) - 0.3,
            sw,
            step=12.0,
        )
        for u in (0.36, depth + 0.3):
            ribbon(
                m,
                ax,
                a + 0.05,
                b - 0.05,
                t - 0.22,
                t + 0.22,
                lambda s, u=u: y(s) - u,
                lambda s, u=u: y(s) - u + 0.05,
                sw,
                step=12.0,
            )
        e, n = (0.14 if t > c else -0.14), max(2, int((b - a) / 1.8))
        for i in range(n + 1):
            q = a + 0.2 + (b - a - 0.4) * i / n
            beam(
                m,
                ax.p3(q, t + e, y(q) - 0.25 - depth),
                ax.p3(q, t + e, y(q) - 0.36),
                0.08,
                0.14,
                sw,
            )
    for sg in rail:
        railing(
            m,
            ax,
            a + 0.1,
            b - 0.1,
            (hi if sg > 0 else lo) - sg * 0.1,
            y,
            h=1.1,
            post_step=2.5,
            sw_post=RAILSTEEL,
            rails=2,
            step=12.0,
            post_w=0.07,
        )


def open_girders(m, ax, y, lo, hi, d, piers, pg, ground):
    o = dict(sw=BLACKST, depth=1.8, rail=(1, -1))
    o.update(d.get("steel", {}))
    st = [0.0, *piers, ax.L]
    for a, b in zip(st, st[1:]):
        girders(m, ax, a, b, y, lo, hi, o["depth"], o["sw"], o["rail"])
    c = (lo + hi) / 2
    for q, g in zip(piers, pg):
        prism(
            m,
            nose_plan(ax, q, c, 0.7, 2.0, 0.5),
            g - 0.6,
            y(q) - 0.32 - o["depth"],
            CONC,
        )
    for s, sg in (
        (0.0, -1),
        (ax.L, 1),
    ):  # abutment with a bearing seat under the girder ends
        a, b = sorted((s, s + sg * 1.6))
        foot = min(y(s) - o["depth"] - 1.4, ground(s) - 1.4)
        ribbon(m, ax, a, b, lo - 0.9, hi + 0.9, foot, y(s) - 0.02, CONC)
        a, b = sorted((s, s - sg * 0.7))
        ribbon(m, ax, a, b, lo - 0.4, hi + 0.4, foot, y(s) - 0.32 - o["depth"], CONC)


def _truss(m, ax, a, b, y, lo, hi, h, sw, rail, track=True):
    """One deck truss span: ties and rails on two truss planes, with floor beams, bottom struts and sway frames."""
    c = (lo + hi) / 2
    ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 0.3, y, TIMBER, step=12.0)
    if track:
        _track(m, ax, a, b, y, (0.0,))
    n = max(4, 2 * round((b - a) / 12.0))
    top, bot = (lambda s: y(s) - 0.75), (lambda s: y(s) - 0.75 - h)
    for t in (c - TRUSS_T, c + TRUSS_T):
        S = truss_plane(
            m,
            ax,
            t,
            a + 0.3,
            b - 0.3,
            top,
            bot,
            n,
            chord=(0.5, 0.6),
            web=(0.32, 0.4),
            sw=sw,
        )
    for i, q in enumerate(S):
        beam(
            m,
            ax.p3(q, c - TRUSS_T, top(q) + 0.1),
            ax.p3(q, c + TRUSS_T, top(q) + 0.1),
            0.3,
            0.5,
            sw,
        )
        beam(
            m,
            ax.p3(q, c - TRUSS_T, bot(q)),
            ax.p3(q, c + TRUSS_T, bot(q)),
            0.25,
            0.3,
            sw,
        )
        if i % 2 == 0:
            beam(
                m,
                ax.p3(q, c - TRUSS_T, top(q)),
                ax.p3(q, c + TRUSS_T, bot(q)),
                0.16,
                0.16,
                sw,
            )
            beam(
                m,
                ax.p3(q + 0.17, c + TRUSS_T, top(q)),
                ax.p3(q + 0.17, c - TRUSS_T, bot(q)),
                0.16,
                0.16,
                sw,
            )
    for sg in rail:
        railing(
            m,
            ax,
            a + 0.1,
            b - 0.1,
            (hi if sg > 0 else lo) - sg * 0.1,
            y,
            h=1.1,
            post_step=2.5,
            sw_post=RAILSTEEL,
            rails=2,
            step=12.0,
            post_w=0.07,
        )


TRUSS_T = 1.7  # truss planes and tower legs, either side of the track


def _tower(m, ax, qa, qb, ga, gb, ta, tb, c, sw):
    """A steel tower: two bents of two battered legs on concrete pedestals, braced across and along the track."""
    T = {}
    for q, g, top in ((qa, ga, ta), (qb, gb, tb)):
        foot = g + 0.5
        if (
            top - foot < 1.5
        ):  # the ground is already up at the girders: a low concrete seat, no legs
            prism(
                m,
                nose_plan(ax, q, c, 0.75, 2.2, 0.0, (False, False)),
                min(g, top) - 1.0,
                top,
                CONC,
            )
            continue
        n = max(1, round((top - foot) / 8.5))
        lev = [top + (foot - top) * i / n for i in range(n + 1)]
        w = lambda yy, top=top: TRUSS_T + (top - yy) / 6.0  # legs battered 1 in 6
        for sg in (1, -1):
            beam(
                m,
                ax.p3(q, c + sg * w(foot), foot),
                ax.p3(q, c + sg * w(top), top),
                0.5,
                0.5,
                sw,
            )
            prism(
                m,
                nose_plan(ax, q, c + sg * w(foot), 0.8, 0.8, 0.0, (False, False)),
                g - 1.0,
                foot + 0.1,
                CONC,
            )
        beam(
            m,
            ax.p3(q, c - w(top) - 0.3, top - 0.25),
            ax.p3(q, c + w(top) + 0.3, top - 0.25),
            0.45,
            0.5,
            sw,
        )
        for i, (u, v) in enumerate(zip(lev, lev[1:])):
            if i:
                beam(m, ax.p3(q, c - w(u), u), ax.p3(q, c + w(u), u), 0.3, 0.3, sw)
            beam(
                m,
                ax.p3(q + 0.12, c - w(u), u),
                ax.p3(q + 0.12, c + w(v), v),
                0.2,
                0.2,
                sw,
            )
            beam(
                m,
                ax.p3(q - 0.12, c + w(u), u),
                ax.p3(q - 0.12, c - w(v), v),
                0.2,
                0.2,
                sw,
            )
        T[q] = (lev, w)
    if len(T) < 2:
        return
    (la, wa), (lb, wb) = T[qa], T[qb]
    n = min(len(la), len(lb)) - 1
    pick = lambda lev, i: lev[0] + (lev[-1] - lev[0]) * i / n
    for sg in (1, -1):
        P = [
            (
                ax.p3(qa, c + sg * wa(pick(la, i)), pick(la, i)),
                ax.p3(qb, c + sg * wb(pick(lb, i)), pick(lb, i)),
            )
            for i in range(n + 1)
        ]
        for i in range(n):
            (A0, B0), (A1, B1) = P[i], P[i + 1]
            if i:
                beam(m, A0, B0, 0.3, 0.3, sw)
            beam(m, A0, B1, 0.2, 0.2, sw)
            beam(m, B0, A1, 0.2, 0.2, sw)


def _through(m, ax, a, b, y, lo, hi, sw):
    """One through truss span with a polygonal top chord: ties and rails between the trusses, on floor beams."""
    ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 0.3, y, TIMBER, step=12.0)
    _track(m, ax, a, b, y, (0.0,))
    n = 2 * round((b - a) / 15.0)
    through_truss_span(
        m,
        ax,
        a + 0.4,
        b - 0.4,
        2.9,
        y((a + b) / 2) - 0.8,
        n,
        lambda f: 8.5 + 3.0 * min(1.0, 4 * f, 4 * (1 - f)),
        sw=sw,
        chord=(0.5, 0.6),
        web=(0.32, 0.4),
        portal_clear=7.0,
    )


def _bank(m, ax, a, b, y, lo, hi, prof, track=True):
    """Earth fill with ballast on top, sloped 1 in 1.6 down to the ground `prof` = [(station, level)]."""
    xs, gs = zip(*prof)
    g = lambda s: float(np.interp(s, xs, gs)) - 0.8
    ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 0.7, y, BALLAST, step=12.0)
    if track:
        _track(m, ax, a, b, y, (0.0,))
    ss = ax.stations(a, b, 12.0)
    for q, r in zip(ss, ss[1:]):
        for sg, e in ((1, hi), (-1, lo)):
            run = lambda s: max(0.5, (y(s) - 0.35 - g(s)) * 1.6)
            m.poly(
                [
                    ax.p3(q, e - sg * 0.1, y(q) - 0.35),
                    ax.p3(r, e - sg * 0.1, y(r) - 0.35),
                    ax.p3(r, e + sg * run(r), g(r)),
                    ax.p3(q, e + sg * run(q), g(q)),
                ],
                GRASS,
                ax.p3((q + r) / 2, 0.0, g(q)),
            )

    for q, sg in ((a, 1), (b, -1)):  # the ends of the earth
        q += 0.1 * sg
        run = max(0.5, (y(q) - 0.35 - g(q)) * 1.6)
        m.poly(
            [
                ax.p3(q, lo + 0.1, y(q) - 0.35),
                ax.p3(q, hi - 0.1, y(q) - 0.35),
                ax.p3(q, hi + run, g(q)),
                ax.p3(q, lo - run, g(q)),
            ],
            GRASS,
            ax.p3(q + 5 * sg, 0.0, g(q)),
        )


def mixed(m, ax, y, lo, hi, d, piers, pg, ground):
    o = dict(sw=BLACKST, depth=1.8, truss=8.0, rail=(1, -1), track=True)
    o.update(d.get("steel", {}))
    st, kinds, c, sw = [0.0, *piers, ax.L], d["kinds"], (lo + hi) / 2, o["sw"]
    under = lambda k: {
        "t": 0.97,
        "x": 0.75 + o["truss"] + 0.32,
        "f": 0.0,
        "h": 1.25,
    }.get(
        k, 0.33 + o["depth"]
    )  # deck top to the underside
    i = 0
    while i < len(kinds):
        j = i
        while j < len(kinds) and kinds[j] == kinds[i]:
            j += 1
        a, b = st[i], st[j]
        for k in range(i, j):
            if kinds[k] in "gw":
                girders(
                    m,
                    ax,
                    st[k],
                    st[k + 1],
                    y,
                    lo,
                    hi,
                    o["depth"],
                    sw,
                    o["rail"],
                    o["track"],
                )
            elif kinds[k] == "x":
                _truss(
                    m,
                    ax,
                    st[k],
                    st[k + 1],
                    y,
                    lo,
                    hi,
                    o["truss"],
                    sw,
                    o["rail"],
                    o["track"],
                )
            elif kinds[k] == "h":
                _through(m, ax, st[k], st[k + 1], y, lo, hi, sw)
            elif kinds[k] == "f":
                _bank(
                    m,
                    ax,
                    st[k],
                    st[k + 1],
                    y,
                    lo - 0.6,
                    hi + 0.6,
                    d["bank"],
                    o["track"],
                )
            if kinds[k] == "w":
                _tower(
                    m,
                    ax,
                    st[k],
                    st[k + 1],
                    pg[k - 1],
                    pg[k],
                    y(st[k]) - under("w"),
                    y(st[k + 1]) - under("w"),
                    c,
                    sw,
                )
        if kinds[i] == "t":
            sub = Axis([ax.en(q, 0.0) for q in ax.stations(a, b, None)])
            dd = dict(d)
            dd["timber"] = dict(
                d.get("timber", {}),
                deep=[
                    (u - a, v - a, h)
                    for u, v, h in d.get("timber", {}).get("deep", ())
                    if a <= u < b
                ],
            )
            timber_deck(
                m,
                sub,
                lambda s, a=a: y(s + a),
                lo,
                hi,
                dd,
                [q - a for q in piers[i : j - 1]],
                pg[i : j - 1],
                lambda s, a=a: y(s + a),
            )
        i = j
    for k, (q, g) in enumerate(
        zip(piers, pg)
    ):  # the piers at the ends of the steel spans; towers have their own
        p, r = kinds[k], kinds[k + 1]
        if "w" in (p, r) or (p == r and p in "tf"):
            continue
        if "f" in (p, r):  # an abutment that holds the fill
            sg = 1 if p == "f" else -1  # towards the span
            z = under(r if sg > 0 else p)
            ribbon(
                m,
                ax,
                *sorted((q + 0.05 * sg, q - 1.4 * sg)),
                lo - 1.2,
                hi + 1.2,
                g - 1.0,
                lambda s: y(s) - 0.12,
                CONC
            )
            ribbon(
                m,
                ax,
                *sorted((q - 0.06 * sg, q + 0.9 * sg)),
                lo - 0.6,
                hi + 0.6,
                g - 1.0,
                lambda s: y(s) - z,
                CONC
            )
            continue
        z = max(under(p), under(r))
        if d.get("pier", "conc") == "conc" or p == r == "x":
            prism(m, nose_plan(ax, q, c, 0.75, 2.2, 0.5), g - 0.6, y(q) - z, CONC)
            for sg, v in ((-1, under(p)), (1, under(r))):
                if (
                    z - v > 0.05
                ):  # a stub that carries the shallower span beside the other one's bearing
                    ribbon(
                        m,
                        ax,
                        *sorted((q - 0.06 * sg, q + 0.7 * sg)),
                        c - 1.9,
                        c + 1.9,
                        lambda s: y(q) - z - 0.05,
                        lambda s, v=v: y(s) - v,
                        CONC
                    )
        else:
            for e in (-0.45, 0.45):
                beam(
                    m,
                    ax.p3(q + e, lo - 0.1, y(q) - z - 0.2),
                    ax.p3(q + e, hi + 0.1, y(q) - z - 0.2),
                    0.38,
                    0.38,
                    BLACKST,
                )
                for i in range(6):
                    t = c + (hi - lo - 0.7) * (i / 5 - 0.5)
                    beam(
                        m,
                        ax.p3(q + e, c + (t - c) * 1.25, g - 0.6),
                        ax.p3(q + e, t, y(q) - z - 0.39),
                        0.34,
                        0.34,
                        BLACKST,
                    )


def on_ground(
    code,
    title,
    model,
    folder,
    way,
    spans,
    kind,
    a0=0.0,
    tracks=(0.0,),
    t=(-2.4, 2.4),
    drop=5.0,
    depth=0.8,
    off=0.0,
    timber=None,
):
    """`kind`: "timber" (trestle bents) or "slab" (short concrete spans on piles).  `drop`: how far the supports go below the track."""
    A, B = find_way(folder, way)
    ax = Frame(*A).axis([A, B])
    lat, lon = Frame(*A).ll(*ax.en(a0 - 4.0, off))
    fr = Frame(lat, lon)
    ax = fr.axis([A, B])
    L = sum(spans)
    sub = Axis([ax.en(a0, off), ax.en(a0 + L, off)])
    m, y, piers, q = BMesh(), lambda s: 0.0, [], 0.0
    for w in spans[:-1]:
        q += w
        piers.append(q)
    if kind == "timber":
        foot = [-drop * min(1.0, 0.3 + 2.4 * min(p, L - p) / L) for p in piers]
        timber_deck(
            m,
            sub,
            y,
            *t,
            dict(rail=tracks, timber=timber or {}),
            piers,
            foot,
            lambda s: -0.6
        )
    else:
        rail_deck(
            m,
            sub,
            0.0,
            L,
            y,
            0.0,
            lambda s: -1.0,
            tracks,
            n_girders=max(4, int(t[1] - t[0]) - 1),
            depth=depth,
            slab=0.3,
            girder_sw=CONC,
            edges=t,
        )
        for p in piers:
            ribbon(
                m,
                sub,
                p - 0.45,
                p + 0.45,
                t[0] + 0.1,
                t[1] - 0.1,
                -1.2 - depth,
                -0.42 - depth,
                CONC,
            )
            n = max(3, int((t[1] - t[0]) / 1.8))
            for i in range(n):
                u = t[0] + 0.6 + (t[1] - t[0] - 1.2) * i / (n - 1)
                beam(
                    m,
                    sub.p3(p, u, -drop - 1.0),
                    sub.p3(p, u, -1.15 - depth),
                    0.35,
                    0.35,
                    RUST,
                )
    return dict(
        code=code,
        title=title,
        lat0=lat,
        lon0=lon,
        alt=740.0,
        parts=[(model, m)],
        frame=fr,
        axis=ax,
        views=[("a", 205.0, 25.0), ("b", 120.0, 20.0)],
        preview=dict(span=L * 2, water=False),
    )
