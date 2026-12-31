"""Shared builder for the footbridges over a road: one narrow deck with hoop screens, on girders or trusses.

A site file (site_w379.py is a short one) gives:
  F, WAY       reference folder and the OSM way of the deck
  T0           metres the deck lies left of the OSM line (from the LiDAR and the aerial)
  WD           deck width between the screens
  ENDS         stations of the deck ends (they may lie beyond the OSM way)
  PIERS        stations of the piers
  KIND         "girder" (concrete edge girders), "half" (half-through trusses), "through" (box trusses), "deck" (trusses below)
  TOP          metres from the deck to what the LiDAR sees on top (hoops or top chords): deck level = LiDAR top - TOP
  RAMPS        [(end 0/1, OSM way, metres)] approach paths; each leaves the deck level and falls at 1:12 at most to the 2018 ground
  STEEL        swatch of the steel
Optional, for "girder":
  SHIFT        (east, north) metres that move the OSM line onto the deck
  DEPTH        may be a function of the station
  HOOPS        (s0, s1) the part with hoop screens; plain railings elsewhere (None: railings all along)
  MAST         (station, height above sea level, stay anchors s0, s1): a cable-stayed deck, one mast leg and stay on each side

sample() reads the 2018 LiDAR: the highest return across the deck every 3 m, and the bare earth on the deck and ramps.
"""

import json
import sys

from bridgelib import *

GRADE = 1 / 12.0


def _axes(cfg):
    fr = Frame(cfg.LAT0, cfg.LON0)
    ax = fr.axis(find_way(cfg.F, cfg.WAY))
    s0, s1 = cfg.ENDS
    ss = [s0] + [c for c in ax.cum if s0 < c < s1] + [s1]
    de, dn = getattr(cfg, "SHIFT", (0.0, 0.0))
    main = Axis([(e + de, n + dn) for e, n in (ax.en(s, cfg.T0) for s in ss)])
    ramps = []
    for end, way, length in cfg.RAMPS:
        node = ax.p[-1 if end else 0]
        p = list(fr.axis(find_way(cfg.F, way)).p)
        if math.dist(p[0], node) > math.dist(p[-1], node):
            p.reverse()
        start = main.p[-1 if end else 0]
        near = [q for q in p if math.dist(q, node) > 2.5]
        a = Axis([start] + near)
        ramps.append((end, a, min(length, a.L)))
    return fr, main, ramps


def sample(cfg):
    from lidar_pil import Grid

    d = ROOT / "docs/edmonton-bridges/reference" / cfg.F / "elevation"
    dsm, dtm = Grid(str(d / "dsm-2018-1m.tif")), Grid(str(d / "dtm-2018-1m.tif"))
    fr, main, ramps = _axes(cfg)
    at = lambda g, e, n: float(g.at(*fr.ll(e, n)))
    n = int(main.L // 3)
    ss = [main.L * i / n for i in range(n + 1)]
    tops = [
        max(at(dsm, *main.en(s, t)) for t in (-1.0, -0.5, 0.0, 0.5, 1.0)) for s in ss
    ]
    out = dict(
        ss=[round(s, 2) for s in ss],
        top=[round(v, 2) for v in tops],
        ground=[round(at(dtm, *main.en(s)), 2) for s in ss],
        ramps=[
            [round(at(dtm, *a.en(u)), 2) for u in range(0, int(ln) + 1, 2)]
            for _e, a, ln in ramps
        ],
    )
    cfg.SAMPLES.write_text(json.dumps(out) + "\n", encoding="utf-8")
    print("wrote", cfg.SAMPLES)


def _fit(cfg, smp, L):
    """Deck level: a parabola through the LiDAR tops, twice trimmed (trees at the ends, lamp posts), or straight pieces (LEVELS)."""
    if getattr(cfg, "LEVELS", None):
        return profile([(s - cfg.ENDS[0], y - cfg.DATUM) for s, y in cfg.LEVELS])
    a, b = getattr(cfg, "FIT", (0.0, L))
    pts = [(s, y) for s, y in zip(smp["ss"], smp["top"]) if a <= s <= b]
    for _ in range(3):
        # least squares y = c0 + c1 x + c2 x^2 by normal equations
        x = [(s - L / 2) / (L / 2) for s, _y in pts]
        A = [[sum(v ** (i + j) for v in x) for j in range(3)] for i in range(3)]
        B = [sum(y * v**i for v, (_s, y) in zip(x, pts)) for i in range(3)]
        for i in range(3):
            for k in range(i + 1, 3):
                f = A[k][i] / A[i][i]
                A[k] = [p - f * q for p, q in zip(A[k], A[i])]
                B[k] -= f * B[i]
        c = [0.0] * 3
        for i in (2, 1, 0):
            c[i] = (B[i] - sum(A[i][j] * c[j] for j in range(i + 1, 3))) / A[i][i]
        fn = lambda s: sum(c[i] * ((s - L / 2) / (L / 2)) ** i for i in range(3))
        pts = [(s, y) for s, y in pts if abs(y - fn(s)) < 0.45] or pts
    return lambda s: fn(s) - cfg.TOP - cfg.DATUM


def _hoops(m, ax, s0, s1, yd, half, h, h0, step=2.5):
    """Curved screens: posts from h0 above the deck, bent inward at the top, with light rails.  The mesh itself is left out."""
    k = max(1, round((s1 - s0) / step))
    bent = [(half, h0), (half, h - 0.55), (half - 0.3, h - 0.12), (half - 0.75, h)]
    for i in range(k + 1):
        s = s0 + (s1 - s0) * i / k
        for sg in (-1, 1):
            q = [ax.p3(s, sg * t, yd(s) + y) for t, y in bent]
            for a, b in zip(q, q[1:]):
                beam(m, a, b, 0.07, 0.07, RAILSTEEL)
    for sg in (-1, 1):
        for t, y in (
            (half, max(h0, 1.1)),
            (half, (max(h0, 1.1) + h - 0.55) / 2),
            (half, h - 0.55),
            (half - 0.75, h),
        ):
            ribbon(
                m,
                ax,
                s0,
                s1,
                sg * t - 0.03,
                sg * t + 0.03,
                lambda s: yd(s) + y - 0.03,
                lambda s: yd(s) + y + 0.03,
                RAILSTEEL,
                step=6.0,
            )


def build(cfg):
    smp = json.loads(cfg.SAMPLES.read_text(encoding="utf-8"))
    fr, ax, ramps = _axes(cfg)
    L, half, steel = ax.L, cfg.WD / 2, getattr(cfg, "STEEL", RUST)
    yd = _fit(cfg, smp, L)
    gr = profile([(s, g - cfg.DATUM) for s, g in zip(smp["ss"], smp["ground"])])
    m = BMesh()
    piers = [p - cfg.ENDS[0] for p in cfg.PIERS]
    marks = [0.0] + piers + [L]
    ribbon(
        m,
        ax,
        0.0,
        L,
        -half,
        half,
        lambda s: yd(s) - 0.2,
        yd,
        CONC,
        step=4.0,
        sw_top=getattr(cfg, "DECK_SW", CONC),
    )
    soffit = {}
    if cfg.KIND == "girder":
        dep = cfg.DEPTH if callable(cfg.DEPTH) else lambda s: cfg.DEPTH
        for sg in (-1, 1):
            a, b = sorted((sg * (half + 0.02), sg * (half - 0.42)))
            ribbon(
                m,
                ax,
                0.0,
                L,
                a,
                b,
                lambda s: yd(s) - dep(s),
                lambda s: yd(s) + 0.15,
                PIERBEIGE,
                step=4.0,
            )
        soffit = lambda s: yd(s) - dep(s)
        h0, h1 = 0.3, L - 0.3
        if hasattr(cfg, "HOOPS"):
            h0, h1 = (q - cfg.ENDS[0] for q in cfg.HOOPS) if cfg.HOOPS else (0.3, 0.3)
        if h1 > h0:
            _hoops(m, ax, h0, h1, yd, half - 0.1, cfg.TOP, 0.15)
        for a, b in ((0.3, h0), (h1, L - 0.3)):
            if b - a > 1.0:
                for sg in (-1, 1):
                    railing(
                        m,
                        ax,
                        a,
                        b,
                        sg * (half - 0.2),
                        lambda s: yd(s) + 0.15,
                        h=1.1,
                        post_step=2.5,
                        sw_post=RAILSTEEL,
                        step=4.0,
                        rails=4,
                        post_w=0.08,
                    )
        if getattr(cfg, "MAST", None):
            sm, top, sa, sb = cfg.MAST
            sm, sa, sb, top = (
                sm - cfg.ENDS[0],
                sa - cfg.ENDS[0],
                sb - cfg.ENDS[0],
                top - cfg.DATUM,
            )
            for sg in (-1, 1):
                t = sg * (half + 0.25)
                beam(
                    m, ax.p3(sm, t, gr(sm) - 1.0), ax.p3(sm, t, top), 0.45, 0.45, steel
                )
                for q in (sa, sb):
                    beam(
                        m,
                        ax.p3(sm, t, top - 0.4),
                        ax.p3(q, t, yd(q) - 0.1),
                        0.12,
                        0.12,
                        steel,
                    )
            for y in (top - 0.5, soffit(sm) - 0.25):
                beam(
                    m,
                    ax.p3(sm, -half - 0.25, y),
                    ax.p3(sm, half + 0.25, y),
                    0.4,
                    0.4,
                    steel,
                )
    else:
        if cfg.KIND == "deck":  # haunched trusses below the deck
            hd = cfg.HAUNCH
            low = (
                lambda s: yd(s)
                - cfg.DEPTH
                - (hd - cfg.DEPTH) * max(0.0, 1 - min(abs(s - p) for p in piers) / 11.0)
            )
            up = lambda s: yd(s) - 0.35
        else:
            low = lambda s: yd(s) - cfg.BELOW
            up = lambda s: yd(s) - cfg.BELOW + cfg.DEPTH
        soffit = lambda s: low(s) - 0.15
        off = half + 0.17 if cfg.KIND != "deck" else half - 0.2
        for a, b in zip(marks, marks[1:]):
            n = max(2, round((b - a) / cfg.PANEL))
            for sg in (-1, 1):
                S = truss_plane(
                    m,
                    ax,
                    sg * off,
                    a,
                    b,
                    up,
                    low,
                    n,
                    "warren",
                    (0.25, 0.28),
                    (0.14, 0.14),
                    steel,
                )
            for s in S:
                y = low(s) if cfg.KIND != "half" else yd(s) - 0.32
                beam(m, ax.p3(s, -off, y), ax.p3(s, off, y), 0.2, 0.2, steel)
                if cfg.KIND == "through":
                    beam(
                        m,
                        ax.p3(s, -off, up(s)),
                        ax.p3(s, off, up(s)),
                        0.16,
                        0.16,
                        steel,
                    )
        if cfg.KIND == "through":
            for sg in (-1, 1):
                for h in (0.4, 0.8, 1.2):
                    ribbon(
                        m,
                        ax,
                        0.0,
                        L,
                        sg * (half - 0.06) - 0.03,
                        sg * (half - 0.06) + 0.03,
                        lambda s: yd(s) + h - 0.03,
                        lambda s: yd(s) + h + 0.03,
                        RAILSTEEL,
                        step=6.0,
                    )
        else:
            _hoops(m, ax, 0.3, L - 0.3, yd, half - 0.1, cfg.TOP, 0.0)
    for p in piers:
        if getattr(cfg, "MAST", None):
            break
        e, _y, z = ax.p3(p, 0.0, 0.0)
        g, top = gr(p) - 1.5, soffit(p)
        if cfg.KIND == "girder":
            ribbon(
                m,
                ax,
                p - 0.45,
                p + 0.45,
                -half * 0.55,
                half * 0.55,
                g,
                top - 0.4,
                PIERBEIGE,
            )
            ribbon(m, ax, p - 0.5, p + 0.5, -half, half, top - 0.45, top, PIERBEIGE)
        else:  # braced steel bents
            for ds in (-0.8, 0.8):
                for sg in (-1, 1):
                    beam(
                        m,
                        ax.p3(p + ds, sg * half, g),
                        ax.p3(p + ds * 0.5, sg * half, top),
                        0.28,
                        0.28,
                        steel,
                    )
            h = g + 1.6
            while h < top - 1.0:
                q = min(h + 2.2, top - 0.2)
                for ds in (-0.65, 0.65):
                    beam(
                        m,
                        ax.p3(p + ds, -half, h),
                        ax.p3(p + ds, half, q),
                        0.12,
                        0.12,
                        steel,
                    )
                h = q
    for s0, s1 in ((-0.2, 0.9), (L - 0.9, L + 0.2)):  # abutments
        s = max(0.0, min(L, (s0 + s1) / 2))
        lo = min(gr(s), yd(s)) - 1.5
        hi = soffit(s) if cfg.KIND != "half" else yd(s) - 0.45
        if hi > lo + 0.2:
            ribbon(m, ax, s0, s1, -half - 0.3, half + 0.3, lo, hi - 0.01, CONCD)
    for (end, a, ln), gs in zip(ramps, smp["ramps"]):
        y0 = yd(L if end else 0.0)
        g = profile([(2.0 * i, v - cfg.DATUM) for i, v in enumerate(gs)])
        ys, y, u = [(0.0, y0)], y0, 0.0
        while u < ln:  # follow the ground, no steeper than GRADE
            u = min(ln, u + 1.0)
            y = max(y - GRADE, min(y + GRADE, g(u) + 0.08))
            ys.append((u, y))
        yr = profile(ys)
        meet = next((q for q, v in ys if q > 3 and abs(v - g(q)) < 0.1), ln)
        ln = min(ln, meet + 1.0)
        ribbon(
            m,
            a,
            0.21,
            ln,
            -half + 0.01,
            half - 0.01,
            lambda s: min(g(s), yr(s)) - 1.0,
            lambda s: yr(s) - 0.02,
            CONCD,
            step=2.0,
            sw_top=CONC,
        )
        high = next((q for q, v in ys if v - g(q) < 0.5), ln)
        if high > 3.0:
            _hoops(
                m,
                a,
                0.6,
                min(high, ln - 0.2),
                lambda s: yr(s) - 0.02,
                half - 0.1,
                2.0,
                0.0,
            )
        print("  ramp at end %d: %.0f m, fall %.1f m" % (end, ln, y0 - yr(ln)))
    fit = [yd(s) + cfg.TOP + cfg.DATUM - t for s, t in zip(smp["ss"], smp["top"])]
    fit = sorted(fit)
    print(
        "footbridge %s: L %.1f, deck %.2f / %.2f / %.2f, least clearance over the lowest ground %.1f, top minus LiDAR median %.2f"
        % (
            cfg.CODE,
            L,
            yd(0) + cfg.DATUM,
            yd(L / 2) + cfg.DATUM,
            yd(L) + cfg.DATUM,
            min(soffit(p) - gr(p) for p in [L * i / 40 for i in range(12, 29)]),
            fit[len(fit) // 2],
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
        preview=dict(span=L + 45.0, water=False),
    )


def main(cfg):
    if "--sample" in sys.argv:
        sample(cfg)
