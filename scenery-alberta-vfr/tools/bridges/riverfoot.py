"""Shared builder for the footbridges over the North Saskatchewan (R300, R301, R303, R313, R314, R315).

Each deck is straight, so a site gives the two ends of its centreline (A, Z: fitted to the 2018 LiDAR over the water) and measures
everything from A in metres along it (s) and across it (t, positive to the left).  A site file (site_r313.py is a short one) gives:
  F, WAY       reference folder and the OSM way of the deck
  A, Z         centreline ends, lat/lon
  DATUM        river level in the LiDAR (terrain.py flattens the river to it)
  ENDS, PIERS  stations of the deck ends and of the piers
  LEVELS       [(s, metres above sea level)] of the deck top, read from the LiDAR
  WD, DECK_SW  deck width between the railings, swatch of the deck
  VIEWS        [(s0, s1, t0, t1)] lookout platforms; one that spans the deck sticks out on both sides
  LAMPS        (first, last, count, side) lamp posts, or None
  KIND         "deck" (trusses below), "through" (box trusses round the deck), "ribbon" (stressed ribbon), "suspension"
The kinds read their own values from the site; see the functions below.
"""

from bridgelib import *


class Line(Axis):
    """A straight axis that runs on past both ends."""

    def stations(self, s0, s1, step):
        n = max(1, math.ceil((s1 - s0) / step)) if step else 1
        return [s0 + (s1 - s0) * i / n for i in range(n + 1)]


def _extrude(m, ax, s0, s1, pts, sw):
    """Convex outline [(t, y)] across the deck, run from s0 to s1."""
    c = ax.p3(
        (s0 + s1) / 2,
        sum(p[0] for p in pts) / len(pts),
        sum(p[1] for p in pts) / len(pts),
    )
    for a, b in zip(pts, pts[1:] + pts[:1]):
        m.poly([ax.p3(s0, *a), ax.p3(s1, *a), ax.p3(s1, *b), ax.p3(s0, *b)], sw, c)
    for s in (s0, s1):
        m.poly([ax.p3(s, *p) for p in pts], sw, c)


def _wall(m, ax, s, hs, y0, y1, tb, tt, sw):
    """Pier wall 2*hs thick, half-width tb at the foot and tt at the top."""
    _extrude(m, ax, s - hs, s + hs, [(-tb, y0), (tb, y0), (tt, y1), (-tt, y1)], sw)


def _rails(m, ax, s0, s1, t, yd, gaps, sw):
    """Railing along one edge, left out at the gaps."""
    a = s0
    for g0, g1 in sorted(gaps) + [(s1, s1)]:
        if g0 - a > 0.5:
            railing(
                m,
                ax,
                a,
                g0,
                t,
                yd,
                h=1.2,
                post_step=2.5,
                sw_post=sw,
                step=8.0,
                rails=4,
                post_w=0.09,
            )
        a = max(a, g1)


def _views(m, ax, cfg, yd, half, sw):
    """Lookouts: planks beyond the deck edge, with a railing round them.  Returns the railing gaps {side: [(s0, s1)]}."""
    gaps = {1: [], -1: []}
    for s0, s1, t0, t1 in cfg.VIEWS:
        for sg, t in ((1, t1), (-1, t0)):
            if sg * t <= half + 0.3:
                continue
            gaps[sg].append((s0, s1))
            a, b = sorted((sg * half, t))
            ribbon(
                m,
                ax,
                s0,
                s1,
                a,
                b,
                lambda s: yd(s) - 0.35,
                lambda s: yd(s) - 0.02,
                sw,
                sw_top=cfg.DECK_SW,
            )
            railing(
                m,
                ax,
                s0,
                s1,
                t - sg * 0.08,
                yd,
                h=1.2,
                post_step=2.0,
                sw_post=sw,
                rails=4,
                post_w=0.09,
            )
            for s in (s0 + 0.06, s1 - 0.06):
                for h in (0.0, 0.3, 0.6, 1.2):
                    beam(
                        m,
                        ax.p3(s, sg * half, yd(s) + h),
                        ax.p3(s, t, yd(s) + h),
                        0.09,
                        0.09,
                        sw,
                    )
                beam(
                    m,
                    ax.p3(s, sg * (half - 0.3), yd(s) - 1.5),
                    ax.p3(s, t - sg * 0.3, yd(s) - 0.36),
                    0.15,
                    0.15,
                    sw,
                )
    return gaps


def _lamps(m, ax, cfg, yd, half):
    if cfg.LAMPS:
        a, b, n, sg = cfg.LAMPS
        for i in range(n):
            s = a + (b - a) * i / (n - 1)
            e, _y, z = ax.p3(s, sg * (half + 0.05), 0.0)
            _e, _n, de, dn = ax.at(s)
            lamp(m, e, z, yd(s), 4.6, 1.4, dn * sg, -de * sg)


def _abutment(m, ax, s0, s1, half, gr, top):
    lo = min(gr(s0), gr(s1), top - 0.5) - 1.5
    ribbon(m, ax, s0, s1, -half, half, lo, top, CONCD)


def _truss(m, ax, cfg, yd, half, gr):
    """Trusses: KIND deck (DEPTH below the deck, planes under its edges) or through (TOPS above the deck, chords outside it).

    PANEL panel length; TOPS [(s, metres above the deck)] top chord; LEAN how far the chords lean in per metre above 5 m.
    """
    steel, (s0, s1) = cfg.STEEL, cfg.ENDS
    marks = [s0] + list(cfg.PIERS) + [s1]
    if cfg.KIND == "deck":
        up, low, off = lambda s: yd(s) - 0.42, lambda s: yd(s) - cfg.DEPTH, half - 0.25
        tp = profile([(s0, 0.0), (s1, 0.0)])
    else:
        tp = profile(cfg.TOPS)
        up, low, off = lambda s: yd(s) + tp(s), lambda s: yd(s) - 0.55, half + 0.2
    lean = lambda s: off - getattr(cfg, "LEAN", 0.0) * max(0.0, tp(s) - 5.0)
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        n = max(2, 2 * round((b - a) / cfg.PANEL / 2))
        S = [a + (b - a) * i / n for i in range(n + 1)]
        top = [ax.p3(s, 1, 0) for s in S]
        for sg in (-1, 1):
            T = [ax.p3(s, sg * lean(s), up(s)) for s in S]
            B = [ax.p3(s, sg * off, low(s)) for s in S]
            for i in range(n):
                if cfg.KIND == "deck" or not (
                    k == 0
                    and i == 0
                    and cfg.INCLINED
                    or k == len(marks) - 2
                    and i == n - 1
                    and cfg.INCLINED
                ):
                    beam(m, T[i], T[i + 1], 0.28, 0.3, steel)
                beam(m, B[i], B[i + 1], 0.28, 0.3, steel)
                p, q = (B[i], T[i + 1]) if i % 2 == 0 else (T[i], B[i + 1])
                beam(m, p, q, 0.18, 0.2, steel)
            for i in range(n + 1):
                end = (k == 0 and i == 0) or (k == len(marks) - 2 and i == n)
                if (i > 0 or k == 0) and not (
                    end and cfg.KIND == "through" and cfg.INCLINED
                ):
                    beam(m, T[i], B[i], 0.16, 0.18, steel)
        for i, s in enumerate(
            S
        ):  # floor beams, and the bracing between the top (or, below the deck, the bottom) chords
            if i == 0 and k:
                continue
            beam(
                m,
                ax.p3(s, -off, low(s) if cfg.KIND == "deck" else yd(s) - 0.4),
                ax.p3(s, off, low(s) if cfg.KIND == "deck" else yd(s) - 0.4),
                0.18,
                0.2,
                steel,
            )
            y, w = (up, lean) if cfg.KIND == "through" else (low, lambda _s: off)
            end = cfg.KIND == "through" and cfg.INCLINED and s in (s0, s1)
            if cfg.KIND == "through" and not end:
                beam(m, ax.p3(s, -w(s), y(s)), ax.p3(s, w(s), y(s)), 0.16, 0.16, steel)
            if (
                i < n
                and not end
                and not (cfg.KIND == "through" and cfg.INCLINED and S[i + 1] == s1)
            ):
                sg = 1 if i % 2 else -1
                beam(
                    m,
                    ax.p3(s, sg * w(s), y(s)),
                    ax.p3(S[i + 1], -sg * w(S[i + 1]), y(S[i + 1])),
                    0.12,
                    0.12,
                    steel,
                )
    hs, tb, tt = cfg.PIER
    for p in cfg.PIERS:
        y = low(p) - 0.17
        _wall(m, ax, p, hs, min(-3.0, gr(p) - 3.0), y - 0.01, tb, tt, PIERBEIGE)
        for sg in (
            (-1, 1) if tt > off + 0.6 else ()
        ):  # the pier rises past the chords on both sides
            a, b = sorted((sg * (off + 0.2), sg * tt))
            ribbon(
                m, ax, p - hs + 0.02, p + hs - 0.02, a, b, y - 0.5, y + 1.3, PIERBEIGE
            )
    for a, b in ((s0 - 0.6, s0 + 0.7), (s1 - 0.7, s1 + 0.6)):
        _abutment(m, ax, a, b, half + 0.6, gr, low((a + b) / 2) - 0.17)


def _ribbon(m, ax, cfg, yd, half, gr):
    """Stressed ribbon: the plazas at both ends (PLAZAS: outlines [(s, t)]), piers and the folded-plate canopies over them (CANOPY)."""
    for o in cfg.PLAZAS:
        ss = [s for s, _t in o]
        top = yd(sum(ss) / len(ss)) - 0.04
        prism(
            m,
            [ax.en(s, t) for s, t in o],
            min(gr(min(ss)), gr(max(ss))) - 1.5,
            top,
            CONCD,
            sw_top=GREY,
        )
        for (sa, ta), (sb, tb) in zip(
            o, o[1:]
        ):  # railing along the outer edges, not across the ends
            if abs(ta) > half + 0.1 or abs(tb) > half + 0.1:
                a, b = ax.p3(sa, ta * 0.98, top), ax.p3(sb, tb * 0.98, top)
                n = max(1, round(math.dist(a, b) / 2.5))
                for h in (0.4, 0.8, 1.2):
                    beam(
                        m,
                        (a[0], a[1] + h, a[2]),
                        (b[0], b[1] + h, b[2]),
                        0.08,
                        0.08,
                        RAILSTEEL,
                    )
                for i in range(n + 1):
                    q = tuple(a[j] + (b[j] - a[j]) * i / n for j in range(3))
                    beam(m, q, (q[0], q[1] + 1.2, q[2]), 0.08, 0.08, RAILSTEEL)
    ln, ti, to, hi, ho = cfg.CANOPY
    for p in cfg.PIERS:
        y = yd(p) - cfg.DEPTH
        _wall(m, ax, p, 0.9, min(-3.0, gr(p) - 3.0), y - 0.6, 3.6, 3.0, CONC)
        ribbon(
            m,
            ax,
            p - 3.5,
            p + 3.5,
            -half + 0.1,
            half - 0.1,
            lambda s: y - 0.62 + 0.55 * abs(s - p) / 3.5,
            lambda s: yd(s) - cfg.DEPTH - 0.02,
            CONC,
            step=1.75,
        )
        for sg in (-1, 1):
            c = [(p - ln, ti, hi), (p, to, ho), (p + ln, ti, hi), (p, ti, hi - 0.25)]
            T = [ax.p3(s, sg * t, h - cfg.DATUM) for s, t, h in c]
            U = [(x, v - 0.22, z) for x, v, z in T]
            mid = tuple(sum(q[j] for q in T + U) / 8 for j in range(3))
            for i, j, k in ((0, 1, 3), (1, 2, 3)):
                m.poly([T[i], T[j], T[k]], WHITEST, (mid[0], mid[1] - 9, mid[2]))
                m.poly([U[i], U[j], U[k]], WHITEST, (mid[0], mid[1] + 9, mid[2]))
            for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
                m.poly([T[i], T[j], U[j], U[i]], WHITEST, mid)
            foot = ax.p3(p, sg * (half + 0.15), y - 0.4)
            head = ax.p3(p, sg * (half + 0.35), hi - 0.5 - cfg.DATUM)
            beam(m, foot, head, 0.4, 0.4, RAILSTEEL)
            for s, t, h in (
                (p - ln * 0.55, ti + 0.4, hi - 0.45),
                (p + ln * 0.55, ti + 0.4, hi - 0.45),
                (p, to - 2.2, ho + 0.15),
            ):
                k = ax.p3(p, sg * (half + 0.27), hi - 2.6 - cfg.DATUM)
                beam(m, k, ax.p3(s, sg * t, h - cfg.DATUM), 0.18, 0.18, RAILSTEEL)


def _suspension(m, ax, cfg, yd, half, gr):
    """Three-span suspension bridge: round platforms (ROUNDS: s, t, radius) at the towers and beyond the ends, two cables.

    CAP level of the top of the tower caps, SHELTER level of the plate on one leg of each tower, SAG cable height above the deck at mid-span.
    """
    s0, s1 = cfg.ENDS
    for i, (s, t, r) in enumerate(cfg.ROUNDS):
        end = not s0 < s < s1
        top = yd(s) + 0.05
        ring = [
            (s + r * math.cos(a), t + r * math.sin(a))
            for a in (2 * math.pi * k / 28 for k in range(28))
        ]
        prism(
            m, [ax.en(*q) for q in ring], gr(s) - 1.5 if end else top - 0.5, top, CONC
        )
        for (sa, ta), (sb, tb) in zip(ring, ring[1:] + ring[:1]):
            if min(abs(ta), abs(tb)) < half and not (end and abs(sa - s) < r * 0.5):
                continue  # the way through
            a, b = ax.p3(sa, ta, top), ax.p3(sb, tb, top)
            for h in (0.4, 0.8, 1.2):
                beam(
                    m, (a[0], a[1] + h, a[2]), (b[0], b[1] + h, b[2]), 0.09, 0.09, DARK
                )
            beam(m, a, (a[0], a[1] + 1.2, a[2]), 0.09, 0.09, DARK)
    for s, sg in zip(cfg.PIERS, cfg.LEGSIDE):
        soff, foot, cap = yd(s) - 0.5, min(-3.0, gr(s) - 3.0), cfg.CAP - cfg.DATUM
        sill = 5.8
        _wall(m, ax, s, 1.5, foot, sill, 6.0, 5.2, CONC)
        for q in (-1, 1):
            _extrude(
                m,
                ax,
                s - 1.4,
                s + 1.4,
                [
                    (q * 2.4, sill - 0.1),
                    (q * 5.15, sill - 0.1),
                    (q * 4.7, soff - 1.2),
                    (q * 2.4, soff - 1.2),
                ],
                CONC,
            )
            leg = [ax.p3(s, q * 4.35, yd(s) + 0.04), ax.p3(s, q * 3.5, cap - 2.1)]
            for w in (
                0.45,
                0.0,
            ):  # an eight-sided column: two square bars, one turned by 45 degrees
                a, b = leg
                beam(
                    m, a, b, 0.86, 0.86, NAVY, (1.0, 0.0, 0.0) if w else (1.0, 0.0, 1.0)
                )
        _extrude(
            m,
            ax,
            s - 1.45,
            s + 1.45,
            [
                (-4.9, soff - 1.25),
                (4.9, soff - 1.25),
                (4.9, soff - 0.02),
                (-4.9, soff - 0.02),
            ],
            CONC,
        )
        _extrude(
            m,
            ax,
            s - 1.3,
            s + 1.3,
            [
                (-4.6, cap - 2.2),
                (4.6, cap - 2.2),
                (6.3, cap - 0.7),
                (6.0, cap),
                (-6.0, cap),
                (-6.3, cap - 0.7),
            ],
            CONC,
        )
        y = cfg.SHELTER - cfg.DATUM
        a, b = sorted((sg * 3.2, sg * 12.0))
        ribbon(m, ax, s - 2.1, s + 2.1, a, b, y - 0.25, y, SLATE)
    ca, cb = cfg.CAP - cfg.DATUM - 0.9, cfg.PIERS
    mid = sum(cb) / 2

    def cable(s):
        if cb[0] <= s <= cb[1]:  # parabola between the towers
            lo = yd(mid) + cfg.SAG
            return lo + (ca - lo) * ((s - mid) / (cb[1] - mid)) ** 2
        a, b = (cb[0], s0) if s < cb[0] else (cb[1], s1)
        u = (s - a) / (b - a)
        lo = yd(b) + 0.6
        return ca + (lo - ca) * u - 2.6 * 4 * u * (1 - u) * 0.5

    def side(s):  # the cables come in from the caps to the deck edges
        d = min(abs(s - p) for p in cb)
        return half + 0.12 + 1.6 * max(0.0, 1 - d / 40.0) ** 2

    for a, b in ((s0, cb[0]), (cb[0], cb[1]), (cb[1], s1)):
        n = round((b - a) / 3.45)
        S = [a + (b - a) * i / n for i in range(n + 1)]
        for q in (-1, 1):
            P = [ax.p3(s, q * side(s), cable(s)) for s in S]
            for u, v in zip(P, P[1:]):
                beam(m, u, v, 0.14, 0.14, RAILSTEEL)
            for s, u in zip(S[1:-1], P[1:-1]):
                if cable(s) - yd(s) > 0.4 and min(abs(s - p) for p in cb) > 2.0:
                    beam(
                        m,
                        u,
                        ax.p3(s, q * (half + 0.12), yd(s) - 0.1),
                        0.05,
                        0.05,
                        RAILSTEEL,
                    )
    for a, b in (
        (s0 - 7.5, s0),
        (s1, s1 + 7.5),
    ):  # walled walks between the deck and the round plazas
        top = lambda s: yd(s) - 0.02
        ribbon(m, ax, a, b, -half + 0.6, half - 0.6, min(gr(a), gr(b)) - 1.5, top, CONC)
        for q in (-1, 1):
            u, v = sorted((q * (half - 0.6), q * (half + 0.3)))
            ribbon(
                m, ax, a, b, u, v, min(gr(a), gr(b)) - 1.5, lambda s: yd(s) + 1.0, CONC
            )


def build(cfg):
    fr = Frame(cfg.LAT0, cfg.LON0)
    ax = Line([fr.en(*cfg.A), fr.en(*cfg.Z)])
    half, (s0, s1) = cfg.WD / 2, cfg.ENDS
    yd = profile([(s, y - cfg.DATUM) for s, y in cfg.LEVELS])
    gr = profile([(s, y - cfg.DATUM) for s, y in cfg.GROUND])
    m = BMesh()
    rail = getattr(cfg, "RAIL_SW", cfg.STEEL)
    thick = (
        cfg.DEPTH
        if cfg.KIND == "ribbon"
        else 0.45 if cfg.KIND == "suspension" else 0.25
    )
    cuts = getattr(cfg, "CUTS", [])
    a = s0
    for c0, c1 in cuts + [(s1, s1)]:
        ribbon(
            m,
            ax,
            a,
            c0,
            -half,
            half,
            lambda s: yd(s) - thick,
            yd,
            cfg.EDGE_SW,
            step=5.0,
            sw_top=cfg.DECK_SW,
        )
        a = c1
    {"deck": _truss, "through": _truss, "ribbon": _ribbon, "suspension": _suspension}[
        cfg.KIND
    ](m, ax, cfg, yd, half, gr)
    gaps = _views(m, ax, cfg, yd, half, cfg.STEEL)
    for sg in (-1, 1):
        _rails(m, ax, s0, s1, sg * (half - 0.07), yd, gaps[sg] + cuts, rail)
    _lamps(m, ax, cfg, yd, half)
    for a, b in getattr(
        cfg, "APPROACH", ()
    ):  # path on a bank or crib between the truss and the ground
        ribbon(
            m,
            ax,
            a,
            b,
            -half,
            half,
            lambda s: min(gr(s), yd(s)) - 1.5,
            lambda s: yd(s) - 0.02,
            CONCD,
            step=3.0,
            sw_top=cfg.DECK_SW,
        )
        for sg in (-1, 1):
            _rails(m, ax, a + 0.2, b - 0.2, sg * (half - 0.07), yd, [], rail)
    print(
        "river footbridge %s: %.1f m, deck %.2f / %.2f / %.2f, %.1f m above the river at the middle"
        % (
            cfg.CODE,
            s1 - s0,
            yd(s0) + cfg.DATUM,
            yd((s0 + s1) / 2) + cfg.DATUM,
            yd(s1) + cfg.DATUM,
            yd((s0 + s1) / 2),
        )
    )
    return dict(
        code=cfg.CODE,
        title=cfg.TITLE,
        lat0=cfg.LAT0,
        lon0=cfg.LON0,
        alt=cfg.DATUM,
        parts=[(cfg.MODEL, m)],
        frame=fr,
        views=[("a", 25.0, 8.0), ("b", 60.0, 30.0)],
        preview=dict(span=s1 - s0 + 40.0, water=True),
    )
