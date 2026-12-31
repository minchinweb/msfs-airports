"""Timber railway trestle: a ballasted timber deck on framed or pile bents, for interchange.py's `draw` deck option.

A deck may give `timber` = dict(post, beam (swatches), rail (sides with a pipe handrail, +1 left, -1 right), refuge (True: small
platforms beside the track), bare (True: a disused railway deck with no track), open (True: ties straight on the stringers, no ballast), caps (how far the bent caps stick out past the deck),
deep = [(from, to, depth)]: deep girders over a road, cap = swatch of the bent caps, storey (height between the horizontal members of the bents)).
Form from the Street View photographs of M427 (June 2025), Z425 (May 2026) and the Z433 trestle (August 2025).  Without the deck's
`rail` it carries a plank road with guardrails (Z423).  Assumed: member sizes,
five posts a bent, outer posts battered 1:8.
"""

from bridgelib import *
from interchange import _track


def timber_deck(m, ax, y, lo, hi, d, piers, pg, ground):
    o = dict(
        post=BLACKST, beam=BLACKST, rail=(), refuge=True, storey=4.0, caps=0.1, deep=()
    )
    o.update(d.get("timber", {}))
    post, wood, L, c = o["post"], o["beam"], ax.L, (lo + hi) / 2
    ribbon(
        m,
        ax,
        0,
        L,
        lo + 0.25,
        hi - 0.25,
        lambda s: y(s) - 0.35,
        y,
        wood,
        step=12.0,
        sw_top=(
            BALLAST
            if d.get("rail") and not o.get("bare") and not o.get("open")
            else TIMBER
        ),
    )
    for t in (lo, hi - 0.25):  # side timbers holding the ballast
        ribbon(
            m,
            ax,
            0,
            L,
            t,
            t + 0.25,
            lambda s: y(s) - 0.4,
            lambda s: y(s) + 0.2,
            wood,
            step=12.0,
        )
    for t in (c - 0.8, c + 0.8, lo + 0.45, hi - 0.45):  # stringers
        w = 0.4 if abs(t - c) < 1 else 0.2
        ribbon(
            m,
            ax,
            0,
            L,
            t - w,
            t + w,
            lambda s: y(s) - 0.95,
            lambda s: y(s) - 0.35,
            wood,
            step=12.0,
        )
    for a, b, h in o["deep"]:
        for t in (lo + 0.45, c - 0.8, c + 0.8, hi - 0.45):
            ribbon(
                m,
                ax,
                a,
                b,
                t - 0.23,
                t + 0.23,
                lambda s, h=h: y(s) - 0.36 - h,
                lambda s: y(s) - 0.36,
                BLACKST,
                step=12.0,
            )
    if o.get("bare"):
        pass
    elif d.get("rail"):
        _track(m, ax, 0, L, y, (0.0,))
    else:  # a road: guardrail on posts at both sides, more stringers
        for t in (lo + 0.35, hi - 0.35):
            ribbon(
                m,
                ax,
                0,
                L,
                t - 0.04,
                t + 0.04,
                lambda s: y(s) + 0.4,
                lambda s: y(s) + 0.72,
                RAILSTEEL,
                step=12.0,
            )
            k = int(L / 2.5)
            for i in range(k + 1):
                q, e = 0.2 + (L - 0.4) * i / k, 0.15 if t > c else -0.15
                beam(
                    m,
                    ax.p3(q, t + e, y(q) - 0.3),
                    ax.p3(q, t + e, y(q) + 0.78),
                    0.2,
                    0.2,
                    wood,
                )
        for t in (c - 1.9, c + 1.9):
            ribbon(
                m,
                ax,
                0,
                L,
                t - 0.2,
                t + 0.2,
                lambda s: y(s) - 0.95,
                lambda s: y(s) - 0.35,
                wood,
                step=12.0,
            )
    for s in (0.15, L - 0.15):  # bulkheads that hold the fill back
        gy = min(y(s) - 1.6, ground(s) - 1.6)
        ribbon(
            m,
            ax,
            s - 0.15,
            s + 0.15,
            lo - 0.6,
            hi + 0.6,
            gy,
            lambda q: y(q) - 0.36,
            wood,
        )
    n_post = 5 if hi - lo < 6 else 7
    half = (hi - lo) / 2 - 0.35
    bents = []
    for q, g in zip(piers, pg):
        top, foot = y(q) - 1.33, g - 0.6
        beam(
            m,
            ax.p3(q, lo - o["caps"], top + 0.18),
            ax.p3(q, hi + o["caps"], top + 0.18),
            0.36,
            0.36,
            o.get("cap", wood),
        )
        h = top - foot
        out = lambda t, yy, top=top: c + t * (
            1 + max(0.0, top - yy) / 8 / half if abs(t) == half else 1
        )
        for t in [half * (2 * i / (n_post - 1) - 1) for i in range(n_post)]:
            beam(
                m, ax.p3(q, out(t, foot), foot), ax.p3(q, t + c, top), 0.32, 0.32, post
            )
        # storeys measured down from the cap, so the members of neighbouring bents line up
        ys = [top - 0.3]
        while ys[-1] - o["storey"] > foot + 1.4:
            ys.append(ys[-1] - o["storey"])
        ys.append(max(foot + 0.9, ys[-1] - o["storey"]))
        for a, b in zip(ys, ys[1:]):
            if a - b < 0.9:
                continue
            for sg in (1, -1):
                beam(
                    m,
                    ax.p3(q + 0.22 * sg, out(half * sg, a), a),
                    ax.p3(q + 0.22 * sg, out(-half * sg, b), b),
                    0.25,
                    0.1,
                    wood,
                )
        for a in ys[1:-1]:
            beam(
                m,
                ax.p3(q, out(-half, a) - 0.3, a),
                ax.p3(q, out(half, a) + 0.3, a),
                0.3,
                0.62,
                wood,
            )
        bents.append((q, ys, out))
    clear = [
        any(a < (p[0] + q[0]) / 2 < b for a, b, _ in o["deep"])
        for p, q in zip(bents, bents[1:])
    ]  # bays over a road: nothing across them
    odd = (
        clear.index(True) + 1 if any(clear) else 0
    )  # the bays beside the road are braced
    for i, ((qa, ya, oa), (qb, yb, ob)) in enumerate(zip(bents, bents[1:])):
        if clear[i]:
            continue
        n = min(len(ya), len(yb))
        for t in (-half, half):
            for a, b in zip(
                ya[1 : n - 1], yb[1 : n - 1]
            ):  # girts from bent to bent at each storey
                beam(
                    m,
                    ax.p3(qa, oa(t, a) + t / half * 0.25, a),
                    ax.p3(qb, ob(t, b) + t / half * 0.25, b),
                    0.28,
                    0.14,
                    wood,
                )
            if (i + odd) % 2:
                continue
            for k in range(n - 1):  # every other bay braced along the track
                if min(ya[k] - ya[k + 1], yb[k] - yb[k + 1]) < 0.9:
                    continue
                e = t / half * 0.24
                beam(
                    m,
                    ax.p3(qa, oa(t, ya[k]) + e, ya[k]),
                    ax.p3(qb, ob(t, yb[k + 1]) + e, yb[k + 1]),
                    0.24,
                    0.1,
                    wood,
                )
                beam(
                    m,
                    ax.p3(qa, oa(t, ya[k + 1]) + e * 1.5, ya[k + 1]),
                    ax.p3(qb, ob(t, yb[k]) + e * 1.5, yb[k]),
                    0.24,
                    0.1,
                    wood,
                )
    if o["refuge"]:
        k = int(L // 30)
        for i in range(k):
            s, sg = L * (i + 0.5) / k, 1 if i % 2 else -1
            e = hi if sg > 0 else lo
            a, b = sorted((e + sg * 0.02, e + sg * 1.3))
            ribbon(
                m,
                ax,
                s - 0.8,
                s + 0.8,
                a,
                b,
                lambda q: y(q) - 0.12,
                lambda q: y(q) + 0.02,
                wood,
            )
            for q in (s - 0.7, s + 0.7):
                beam(
                    m,
                    ax.p3(q, e + sg * 1.2, y(q)),
                    ax.p3(q, e + sg * 1.2, y(q) + 1.1),
                    0.1,
                    0.1,
                    wood,
                )
            beam(
                m,
                ax.p3(s - 0.7, e + sg * 1.2, y(s) + 1.1),
                ax.p3(s + 0.7, e + sg * 1.2, y(s) + 1.1),
                0.1,
                0.1,
                wood,
            )
    for sg in o["rail"]:
        railing(
            m,
            ax,
            0.2,
            L - 0.2,
            (hi if sg > 0 else lo) - sg * 0.12,
            lambda s: y(s) + 0.2,
            h=1.1,
            post_step=2.5,
            sw_post=RAILSTEEL,
            rails=2,
            step=12.0,
            post_w=0.07,
        )
