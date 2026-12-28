"""Open-deck steel girder railway spans, and railway bridges on the sim's own ground (sites without LiDAR).

open_girders is an interchange.py `draw` deck: ties straight on two plate girders, concrete piers and abutments, pipe handrails.  The deck may
give `steel` = dict(sw (girder swatch), depth, rail (sides with a handrail, +1 left, -1 right)).
mixed is a `draw` deck of timber trestle and girder spans: `kinds` = one letter a span ("t" trestle, "g" deck girders), `steel` = dict(sw, depth),
`pier` = "conc" (concrete shafts under the girders' ends) or "timber" (double bents).
on_ground builds a whole site for gen_bridges.ON_GROUND: the origin is on the bank 4 m before the deck, the track level at the ground there.
Form from Street View of Z446, Z447 (May 2026) and Z466 (June 2026).  Assumed: member sizes.
"""

from bridgelib import *
from interchange import _track, rail_deck
from trestle import timber_deck


def girders(m, ax, a, b, y, lo, hi, depth, sw, rail=(1, -1)):
    """One open-deck span: ties as a slab with rails, two plate girders with flanges and stiffeners, handrails."""
    c = (lo + hi) / 2
    ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 0.3, y, TIMBER, step=12.0)
    _track(m, ax, a, b, y, (0.0,))
    for t in (c - 1.0, c + 1.0):
        ribbon(m, ax, a + 0.05, b - 0.05, t - 0.06, t + 0.06, lambda s: y(s) - 0.3 - depth, lambda s: y(s) - 0.3, sw, step=12.0)
        for u in (0.36, depth + 0.3):
            ribbon(m, ax, a + 0.05, b - 0.05, t - 0.22, t + 0.22, lambda s, u=u: y(s) - u, lambda s, u=u: y(s) - u + 0.05, sw, step=12.0)
        e, n = (0.14 if t > c else -0.14), max(2, int((b - a) / 1.8))
        for i in range(n + 1):
            q = a + 0.2 + (b - a - 0.4) * i / n
            beam(m, ax.p3(q, t + e, y(q) - 0.25 - depth), ax.p3(q, t + e, y(q) - 0.36), 0.08, 0.14, sw)
    for sg in rail:
        railing(m, ax, a + 0.1, b - 0.1, (hi if sg > 0 else lo) - sg * 0.1, y, h=1.1, post_step=2.5, sw_post=RAILSTEEL, rails=2, step=12.0, post_w=0.07)


def open_girders(m, ax, y, lo, hi, d, piers, pg, ground):
    o = dict(sw=BLACKST, depth=1.8, rail=(1, -1))
    o.update(d.get("steel", {}))
    st = [0.0, *piers, ax.L]
    for a, b in zip(st, st[1:]):
        girders(m, ax, a, b, y, lo, hi, o["depth"], o["sw"], o["rail"])
    c = (lo + hi) / 2
    for q, g in zip(piers, pg):
        prism(m, nose_plan(ax, q, c, 0.7, 2.0, 0.5), g - 0.6, y(q) - 0.32 - o["depth"], CONC)
    for s, sg in ((0.0, -1), (ax.L, 1)):  # abutment with a bearing seat under the girder ends
        a, b = sorted((s, s + sg * 1.6))
        foot = min(y(s) - o["depth"] - 1.4, ground(s) - 1.4)
        ribbon(m, ax, a, b, lo - 0.9, hi + 0.9, foot, y(s) - 0.02, CONC)
        a, b = sorted((s, s - sg * 0.7))
        ribbon(m, ax, a, b, lo - 0.4, hi + 0.4, foot, y(s) - 0.32 - o["depth"], CONC)


def mixed(m, ax, y, lo, hi, d, piers, pg, ground):
    o = dict(sw=BLACKST, depth=1.8)
    o.update(d.get("steel", {}))
    st, kinds, c = [0.0, *piers, ax.L], d["kinds"], (lo + hi) / 2
    i = 0
    while i < len(kinds):
        j = i
        while j < len(kinds) and kinds[j] == kinds[i]:
            j += 1
        a, b = st[i], st[j]
        if kinds[i] == "g":
            for k in range(i, j):
                girders(m, ax, st[k], st[k + 1], y, lo, hi, o["depth"], o["sw"])
        else:
            sub = Axis([ax.en(a, 0.0), ax.en(b, 0.0)])
            timber_deck(m, sub, lambda s, a=a: y(s + a), lo, hi, d, [q - a for q in piers[i : j - 1]], pg[i : j - 1], lambda s, a=a: y(s + a))
        i = j
    for k, (q, g) in enumerate(zip(piers, pg)):  # the piers at both ends of the girder spans
        if "g" not in kinds[k : k + 2]:
            continue
        top = y(q) - 0.33 - o["depth"]
        if d.get("pier", "conc") == "conc":
            prism(m, nose_plan(ax, q, c, 0.75, 2.2, 0.5), g - 0.6, top, CONC)
            sg = (kinds[k + 1] == "g") - (kinds[k] == "g")
            if sg:  # a stub that carries the trestle's end beside the girder's bearing
                ribbon(m, ax, *sorted((q + 0.06 * sg, q - 0.7 * sg)), c - 1.9, c + 1.9, lambda s: top - 0.05, lambda s: y(s) - 0.97, CONC)
        else:
            for e in (-0.45, 0.45):
                beam(m, ax.p3(q + e, lo - 0.1, top - 0.2), ax.p3(q + e, hi + 0.1, top - 0.2), 0.38, 0.38, BLACKST)
                for i in range(6):
                    t = c + (hi - lo - 0.7) * (i / 5 - 0.5)
                    beam(m, ax.p3(q + e, c + (t - c) * 1.25, g - 0.6), ax.p3(q + e, t, top - 0.39), 0.34, 0.34, BLACKST)


def on_ground(code, title, model, folder, way, spans, kind, a0=0.0, tracks=(0.0,), t=(-2.4, 2.4), drop=5.0, depth=0.8, off=0.0, timber=None):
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
        timber_deck(m, sub, y, *t, dict(rail=tracks, timber=timber or {}), piers, foot, lambda s: -0.6)
    else:
        rail_deck(m, sub, 0.0, L, y, 0.0, lambda s: -1.0, tracks, n_girders=max(4, int(t[1] - t[0]) - 1), depth=depth, slab=0.3, girder_sw=CONC, edges=t)
        for p in piers:
            ribbon(m, sub, p - 0.45, p + 0.45, t[0] + 0.1, t[1] - 0.1, -1.2 - depth, -0.42 - depth, CONC)
            n = max(3, int((t[1] - t[0]) / 1.8))
            for i in range(n):
                u = t[0] + 0.6 + (t[1] - t[0] - 1.2) * i / (n - 1)
                beam(m, sub.p3(p, u, -drop - 1.0), sub.p3(p, u, -1.15 - depth), 0.35, 0.35, RUST)
    return dict(code=code, title=title, lat0=lat, lon0=lon, alt=740.0, parts=[(model, m)], frame=fr, axis=ax, views=[("a", 205.0, 25.0), ("b", 120.0, 20.0)], preview=dict(span=L * 2, water=False))
