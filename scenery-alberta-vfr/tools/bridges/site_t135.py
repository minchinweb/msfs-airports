"""T135 Anthony Henday Drive LRT bridge (Capital Line South, under construction in 2026, modelled finished): two steel network arches
over the Henday, a girder span at each end, and the track embankments.  Reference: docs/edmonton-bridges/reference/T135-heritage-valley/.

From the design-build agreement, Schedule 5 Part 4 (4-1.5, 4-3.2.1): two steel network arch spans with a post-tensioned concrete deck,
two precast-girder approach spans, inclined hangers, 49 deg skew, a rectangular chamfered hammerhead pier in the median, two-column or
hammerhead piers at the outer ends of the arches, direct-fixation track, at least 6.2 m over the mainline and ramps.
Plan: OSM way 1287491491 (tagged bridge, 201.6 m, SW -> NE) and the track ways that join it.
From the City's concept renderings (2024 and spring 2026 booklets): white vertical ribs, cross struts between them, crossed hangers,
shallow deck with railings outside the ribs, two round columns under the outer caps, centre catenary poles.
Assumed (the drawings, Appendix 4-1.5A, are not in the published PDF): arch spans 72 m with piers at 24.8, 96.8 and 168.8 m, chosen so
that the median pier is centred between the carriageways and the outer piers clear the ramps; arch rise 15 m (scaled from the train
in the rendering); deck 13.6 m wide and 1.5 m deep; track centres 4.3 m; deck level set by the clearance; 4.5 % approach grades;
3:1 embankment slopes; every member size.
S = metres along the line from the bridge's SW end, t positive = NW.  Datum 680.00 m.
"""

import math

from bridgelib import *
from lidar_pil import Grid

CODE, TITLE = "T135", "Anthony Henday Drive LRT bridge"
DATUM = 680.0
F = "T135-heritage-valley"
SOUTH, BRIDGE, NORTH = 1287491490, 1287491491, 1287491492
PIERS = (24.8, 96.8, 168.8)
RISE, RIB_T = 15.0, 5.6  # arch rise above the deck; rib plane offset
DECK_W, DECK_D = 13.6, 1.5
APP_W, APP_D = 11.4, 1.9  # girder spans: width, girders plus slab
TRACK = 2.15  # track offset from the centreline
CREST_S, CREST = 100.8, 12.85  # deck top at the crest, above the datum
G_BR, G_APP = 0.030, 0.045  # grade at the bridge ends, and beyond
SLOPE, FORM_W = 3.0, 10.6  # embankment
OCS = 5.6


def _axis():
    s, b, n = (find_way(F, w) for w in (SOUTH, BRIDGE, NORTH))
    return s + b[1:] + n[1:], len(s) - 1


def _setup():
    nodes, k = _axis()
    fr0 = Frame(*nodes[k])
    a, b = fr0.en(*nodes[k]), fr0.en(*nodes[k + 1])
    lat0, lon0 = fr0.ll((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    fr = Frame(lat0, lon0)
    ax = fr.axis(nodes)
    o = ax.cum[k]
    L = ax.cum[k + 1] - o
    dtm = Grid(ROOT / "docs/edmonton-bridges/reference" / F / "elevation/dtm-2018-1m.tif")  # fmt: skip

    def ground(S, t=0.0):
        v = dtm.at(*fr.ll(*ax.en(o + S, t)))
        return v - DATUM

    def y(S):
        """Deck top: a crest curve over the bridge, then a constant grade."""
        d = abs(S - CREST_S)
        h = L / 2
        if d <= h:
            return CREST - G_BR * d * d / (2 * h)
        return CREST - G_BR * h / 2 - G_APP * (d - h)

    return fr, ax, o, L, ground, y, lat0, lon0


def _run_out(ground, y, S, sg):
    """Station where the falling grade comes down to 0.4 m above the ground."""
    while y(S) - ground(S) > 0.4:
        S += 2.0 * sg
    return S


def _arch(m, P, s0, s1, y):
    n = 28
    mid, half = (s0 + s1) / 2, (s1 - s0) / 2 - 1.2
    base = lambda s: y(s) + 0.1
    rib = lambda s: base(s) + RISE * (1 - ((s - mid) / half) ** 2)
    ss = [mid - half + 2 * half * i / n for i in range(n + 1)]
    for t in (-RIB_T, RIB_T):
        for a, b in zip(ss[:-1], ss[1:]):
            beam(m, P(a, t, rib(a)), P(b, t, rib(b)), 0.8, 1.1, WHITEST)
        # two families of hangers, inclined opposite ways and crossing
        for lean in (-1, 1):
            for i in range(12):
                foot = mid - half + 2 * half * (i + 0.5 + 0.15 * lean) / 12
                s, h = foot, 0.0
                while h < rib(s) - base(foot) and abs(s - mid) < half:
                    h += 0.1
                    s = foot + lean * h * math.tan(math.radians(27.0))
                if h < 1.5:
                    continue
                tt = t + lean * 0.1  # the two families pass side by side
                beam(m, P(foot, tt, base(foot) - 0.1), P(s, tt, base(foot) + h), 0.13, 0.13, WHITEST)  # fmt: skip
        # tie beam knuckles at the springings
        for s in (s0 + 1.4, s1 - 1.4):
            ribbon(m, P.ax, P.o + s - 1.1, P.o + s + 1.1, t - 0.65, t + 0.65, y(s) - 0.05, y(s) + 1.1, WHITEST)  # fmt: skip
    # cross struts between the ribs (Vierendeel), clear of the trains
    for u in (-0.62, -0.42, -0.21, 0.0, 0.21, 0.42, 0.62):
        s = mid + u * half
        beam(m, P(s, -RIB_T, rib(s)), P(s, RIB_T, rib(s)), 0.6, 0.6, WHITEST)


def _hammerhead(m, ax, s, ytop, g, columns):
    """Cap with chamfered bottom corners across the deck, on a chamfered shaft or on two round columns."""
    yt, yc = ytop, ytop - 1.9
    plan = lambda half_t, half_s: nose_plan(ax, s, 0.0, half_s, half_t, 0.35)
    prism(m, plan(6.2, 1.3), yt - 1.0, yt, CONC)
    frustum(m, plan(4.6 if columns else 3.4, 1.3), plan(6.2, 1.3), yc, yt - 1.0, CONC)
    if columns:
        for t in (-3.0, 3.0):
            e, n = ax.en(s, t)
            cyl(m, e, n, 0.8, 0.8, g - 1.5, yc + 0.1, CONC, n=16)
    else:
        prism(m, plan(2.5, 1.0), g - 1.5, yc + 0.1, CONC)


def _track(m, ax, a, b, y, on_deck):
    """Two tracks on plinths (deck) or on ballast; y = deck / formation top."""
    lift = 0.0 if on_deck else 0.02
    for tc in (-TRACK, TRACK):
        ribbon(m, ax, a, b, tc - 1.2, tc + 1.2, y, lambda s: y(s) + 0.15 + lift, CONCD, step=8.0, caps=False)  # fmt: skip
        for r in (-0.72, 0.72):
            ribbon(m, ax, a, b, tc + r - 0.04, tc + r + 0.04, lambda s: y(s) + 0.1, lambda s: y(s) + 0.33, RAILSTEEL, step=8.0, caps=False)  # fmt: skip


def _embankment(m, ax, o, a, b, ground, y):
    """Ballasted formation from station a to b with side slopes down to the 2018 ground."""
    n = max(2, int(abs(b - a) / 6.0))
    w = FORM_W / 2
    rows = []
    for i in range(n + 1):
        S = a + (b - a) * i / n
        toes = []
        for sg in (-1, 1):
            d = max(0.3, y(S) - ground(S, sg * w))
            for _ in range(8):
                d = max(0.3, y(S) - ground(S, sg * (w + SLOPE * d)) + 0.3)
            toes.append(d)
        rows.append((S, y(S), toes))
    for (S0, y0, d0), (S1, y1, d1) in zip(rows[:-1], rows[1:]):
        c = ax.p3(o + (S0 + S1) / 2, 0, (y0 + y1) / 2 - 8)
        m.poly([ax.p3(o + S0, -w, y0), ax.p3(o + S1, -w, y1), ax.p3(o + S1, w, y1), ax.p3(o + S0, w, y0)], BALLAST, c)  # fmt: skip
        for j, sg in enumerate((-1, 1)):
            m.poly(
                [
                    ax.p3(o + S0, sg * w, y0),
                    ax.p3(o + S1, sg * w, y1),
                    ax.p3(o + S1, sg * (w + SLOPE * d1[j]), y1 - d1[j]),
                    ax.p3(o + S0, sg * (w + SLOPE * d0[j]), y0 - d0[j]),
                ],
                GRASS,
                c,
            )
    return rows[0][2]


def _head_slope(m, ax, o, S, sg, ydeck, ytop, g, side):
    """Fill in front of an abutment: a 2:1 face towards the road (direction sg) under the girders, and a fan each side that
    starts on the embankment's own side slope, just outside the girders, so the two meet without a gap.
    """
    w = FORM_W / 2 + 0.6
    yc = ydeck - 0.6 / SLOPE  # the side slope's height at offset w
    b = g - 0.3
    front = 2.0 * (ytop - b)
    c = ax.p3(o + S, 0, g - 5)
    pt = lambda ds, t, yy: ax.p3(o + S + sg * ds, t, yy)
    m.poly([pt(0, -w, ytop), pt(0, w, ytop), pt(front, w, b), pt(front, -w, b)], GRASS, c)  # fmt: skip
    for j, sd in enumerate((-1, 1)):
        out = ax.p3(o + S, sd * (w + 10), g)  # this cheek faces in, under the girders
        m.poly([pt(0, sd * w, ytop), pt(0, sd * w, yc), pt(front, sd * w, b)], GRASS, out)  # fmt: skip
        r, yt = FORM_W / 2 + SLOPE * side[j] - w, ydeck - side[j]  # embankment toe
        arc = []
        for k in range(7):
            q = k / 6
            a = q * math.pi / 2
            arc.append((front * math.cos(a), r * math.sin(a), b + (yt - b) * q))
        for (x0, t0, y0), (x1, t1, y1) in zip(arc[:-1], arc[1:]):
            m.poly([pt(0, sd * w, yc), pt(x0, sd * (w + t0), y0), pt(x1, sd * (w + t1), y1)], GRASS, c)  # fmt: skip


def build():
    fr, ax, o, L, ground, y, lat0, lon0 = _setup()
    ys = lambda s: y(s - o)  # the same level against the axis station
    m = BMesh()

    class P:
        """Point on the bridge: station from the SW end, offset, height."""

        def __call__(self, S, t, yy):
            return ax.p3(o + S, t, yy)

    P = P()
    P.ax, P.o = ax, o
    p0, p1, p2 = PIERS
    # arch decks: slab with a shallow edge beam, haunch soffit
    for a, b in ((p0, p1), (p1, p2)):
        A, B = o + a + 0.03, o + b - 0.03
        ribbon(m, ax, A, B, -DECK_W / 2, DECK_W / 2, lambda s: ys(s) - 0.55, ys, CONC, step=8.0, sw_bot=CONCD)  # fmt: skip
        ribbon(m, ax, A, B, -DECK_W / 2 + 0.9, DECK_W / 2 - 0.9, lambda s: ys(s) - DECK_D, lambda s: ys(s) - 0.5, CONC, step=8.0, sw_bot=CONCD)  # fmt: skip
        _arch(m, P, a, b, y)
    # girder spans at the ends
    for a, b in ((0.0, p0), (p2, L)):
        A, B = o + a + 0.03, o + b - 0.03
        ribbon(m, ax, A, B, -APP_W / 2, APP_W / 2, lambda s: ys(s) - 0.35, ys, CONC, step=8.0, sw_bot=CONCD)  # fmt: skip
        for i in range(5):
            t = -4.6 + 2.3 * i
            ribbon(m, ax, A, B, t - 0.45, t + 0.45, lambda s: ys(s) - APP_D, lambda s: ys(s) - 0.3, CONC, step=8.0, sw_bot=CONCD)  # fmt: skip
    # railings: along the deck edges, outside the ribs
    for a, b, w in ((0.0, p0, APP_W), (p0, p2, DECK_W), (p2, L, APP_W)):
        for sg in (-1, 1):
            railing(m, ax, o + a, o + b, sg * (w / 2 - 0.15), ys, h=1.2, post_step=3.0, sw_post=RAILSTEEL, rails=3, step=8.0, post_w=0.08)  # fmt: skip
    # piers
    _hammerhead(m, ax, o + p0, y(p0) - APP_D - 0.25, ground(p0), True)
    _hammerhead(m, ax, o + p1, y(p1) - DECK_D - 0.25, ground(p1), False)
    _hammerhead(m, ax, o + p2, y(p2) - APP_D - 0.25, ground(p2), True)
    for p, d in ((p0, APP_D), (p1, DECK_D), (p2, APP_D)):
        for t in (-4.4, 4.4):
            ribbon(m, ax, o + p - 0.9, o + p + 0.9, t - 0.4, t + 0.4, y(p) - d - 0.3, y(p) - min(d, DECK_D) + 0.1, CONCD)  # fmt: skip
    # abutments, embankments, head slopes
    sS, sN = _run_out(ground, y, -2.0, -1), _run_out(ground, y, L + 2.0, 1)
    for S, sg, end in ((0.0, 1, sS), (L, -1, sN)):
        g = ground(S)
        a, b = sorted((o + S, o + S - sg * 1.6))
        ribbon(m, ax, a, b, -APP_W / 2, APP_W / 2, g - 1.0, y(S) - 0.35, CONC)
        side = _embankment(m, ax, o, S, end, ground, lambda q: y(q) - 0.02)
        _head_slope(m, ax, o, S, sg, y(S) - 0.02, y(S) - APP_D - 0.6, g, side)
        a, b = sorted((o + S, o + end))
        _track(m, ax, a, b, ys, False)
    _track(m, ax, o, o + L, ys, True)
    # centre catenary poles with an arm over each track, and the contact wires
    poles = [sS + 6 + i * 36.0 for i in range(int((sN - sS - 8) // 36) + 1)]
    for S in poles:
        beam(m, P(S, 0, y(S)), P(S, 0, y(S) + 7.4), 0.28, 0.28, GREY)
        beam(m, P(S, -TRACK, y(S) + 6.6), P(S, TRACK, y(S) + 6.6), 0.12, 0.12, GREY)
    for a, b in zip(poles[:-1], poles[1:]):
        for t in (-TRACK, TRACK):
            beam(m, P(a, t, y(a) + 0.33 + OCS), P(b, t, y(b) + 0.33 + OCS), 0.04, 0.04, LAMP)  # fmt: skip
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=DATUM,
        parts=[("br_t135_henday_lrt", m)],
        frame=fr,
        axis=ax,
        stations=(sS, sN),
    )


def check():
    """Clearance over each road (highest 2018 ground across its width) and the ground at the piers."""
    _fr, ax, o, L, ground, y, _a, _b = _setup()
    roads = (("ramp S", 34, 49), ("eastbound", 56, 84), ("westbound", 110, 137), ("ramp N", 144, 158))  # fmt: skip
    for nm, a, b in roads:
        c = min(
            (y(S) - DECK_D - ground(S, t), S, t)
            for S in range(a, b)
            for t in range(-6, 7)
        )
        print("%-10s least clearance %.2f m at S %d t %d" % ((nm,) + c))
    for p in PIERS:
        print("pier %.1f ground %.2f deck %.2f" % (p, ground(p) + DATUM, y(p) + DATUM))
    sS, sN = _run_out(ground, y, -2.0, -1), _run_out(ground, y, L + 2.0, 1)
    print("L %.1f, embankments from S %.0f to %.0f" % (L, sS, sN))
