"""R323 Vinca Bridge (1967): Highway 38 over the North Saskatchewan River south-east of Redwater, one two-lane deck on two deep
steel plate girders.  Reference: docs/edmonton-bridges/reference/R323-vinca/.

Alberta Transportation Structure-Export.csv, 74233-1: five spans 49.7, 62.5, 62.5, 62.5, 49.7 m (286.9 m), span type WG, gross deck
10.1 m, clear roadway 8.5 m, concrete piers.  Plan: OSM way 26656665 (SE -> NW, 305.8 m); the spans are centred on it, and the 9.5 m
left at each end is the length of the concrete wingwalls.  Deck top: quadratic through the 2018 LiDAR first returns.
Form and colours, from the photographs in Alberta's October 2020 project slides: two sea-green girders with bearing stiffeners and
X bracing, a concrete deck overhanging them, brown-grey steel railings with upright bars, solid wall piers with bevelled ends that
flare towards the water, long concrete wingwalls carrying the railing.
Scaled from two of those photographs against the LiDAR deck-to-water height (15.1 m): girder depth 3.6 m, bearings 0.55 m, pier
flare starting 3.3 m above the water.
Assumed: girder spacing 5.5 m, pier width and thickness, bracing panels, slab 0.25 m and fascia 0.5 m, railing post spacing,
road markings.  No lamps (none in the photographs).
s = 0 at the SE end, t positive = SW.  Datum 588.55 m: the 2018 LiDAR water surface.
"""

import approach
from bridgelib import *
from t2lib import *

CODE, TITLE = "R323", "Vinca Bridge, Highway 38"
DATUM = 588.55
F, WAY = "R323-vinca", 26656665
SPANS = [49.7, 62.5, 62.5, 62.5, 49.7]  # 74233-1
DECK_W, CLEAR_W = 10.1, 8.5  # 74233-1
SLAB, FASCIA = 0.25, 0.5  # ASSUMED
DEPTH, BEARING, FLARE = 3.6, 0.55, 3.3  # scaled from the photographs
TG = 2.75  # girder offset from the axis, ASSUMED
P_TOP, P_MID, P_BOT = (0.9, 3.4), (1.05, 3.6), (1.35, 4.7)  # pier half sizes, ASSUMED
BEVEL = 0.6
RAILC = CONCD  # brown-grey painted steel


def _pier(m, ax, s, ytop, yb):
    rings = [
        (yb, P_BOT),
        (0.0, P_BOT),
        (FLARE, P_MID),
        (ytop, P_TOP),
    ]
    plan = lambda h: nose_plan(ax, s, 0.0, h[0], h[1], BEVEL)
    for (y0, a), (y1, b) in zip(rings[:-1], rings[1:]):
        frustum(m, plan(a), plan(b), y0, y1, PIERBEIGE)


def build():
    fr0, ax0, _ = load_axis(F, WAY, False)
    mid = ax0.at(ax0.L / 2)
    lat0, lon0 = fr0.ll(mid[0], mid[1])
    fr, ax, _ = load_axis(F, WAY, False, origin=(lat0, lon0))
    L = ax.L
    s0 = (L - sum(SPANS)) / 2
    s1 = s0 + sum(SPANS)
    y = deck_quad(F, WAY, DATUM, False, L)
    ground = ground_fn(F, WAY, DATUM, False, L)
    m = BMesh()
    w = DECK_W / 2
    # deck slab over the spans and the wingwalls, with a deeper edge, curbs and railings
    ribbon(
        m, ax, 0.0, L, -w, w, lambda s: y(s) - SLAB, y, CONC, step=12.0,
        sw_top=ASPHALT, sw_bot=CONCD,
    )  # fmt: skip
    for sg in (-1, 1):
        lo, hi = sorted((sg * (w + 0.05), sg * (w - 0.3)))
        ribbon(
            m, ax, 0.0, L, lo, hi, lambda s: y(s) - FASCIA, lambda s: y(s) - 0.02,
            CONC, step=12.0,
        )  # fmt: skip
        lo, hi = sorted((sg * w, sg * CLEAR_W / 2))
        ribbon(m, ax, 0.0, L, lo, hi, y, lambda s: y(s) + 0.25, CONC, step=12.0)
        railing(
            m, ax, 0.0, L, sg * (w - 0.2), lambda s: y(s) + 0.25, h=1.0,
            post_step=3.0, sw_post=RAILC, rails=4, step=12.0, post_w=0.16,
        )  # fmt: skip
    # yellow centre line and white edge lines
    for t, sw in ((0.0, YELLOWR), (-3.7, WHITE), (3.7, WHITE)):
        ribbon(
            m, ax, 0.0, L, t - 0.07, t + 0.07, y, lambda s: y(s) + 0.02, sw,
            step=12.0, caps=False,
        )  # fmt: skip
    # two plate girders: web, flanges, stiffeners
    yt = lambda s: y(s) - SLAB
    yb = lambda s: yt(s) - DEPTH
    sup = [s0 + sum(SPANS[:i]) for i in range(len(SPANS) + 1)]
    for t in (-TG, TG):
        ribbon(m, ax, s0, s1, t - 0.06, t + 0.06, yb, yt, SEAGREEN, step=12.0)
        ribbon(
            m, ax, s0, s1, t - 0.3, t + 0.3, lambda s: yb(s) - 0.06,
            lambda s: yb(s) + 0.02, SEAGREEN, step=12.0,
        )  # fmt: skip
        for s in sup[1:-1]:
            ribbon(
                m, ax, s - 0.2, s + 0.2, t - 0.28, t + 0.28, lambda q: yb(q) + 0.02,
                lambda q: yt(q) - 0.02, SEAGREEN,
            )  # fmt: skip
            ribbon(
                m, ax, s - 0.35, s + 0.35, t - 0.35, t + 0.35,
                lambda q: yb(q) - BEARING - 0.1, lambda q: yb(q) - 0.06, SEAGREEN,
            )  # fmt: skip
    # cross frames and bottom lateral bracing
    for a, b in zip(sup[:-1], sup[1:]):
        n = max(1, round((b - a) / 7.0))
        S = [a + (b - a) * i / n for i in range(n + 1)]
        for i, s in enumerate(S):
            for h in (0.35, DEPTH - 0.35):
                beam(
                    m, ax.p3(s, -TG, yb(s) + h), ax.p3(s, TG, yb(s) + h), 0.25, 0.25,
                    SEAGREEN,
                )  # fmt: skip
            if i < n:
                x_brace(m, ax, s, S[i + 1], -TG, TG, yb(s) + 0.3, 0.2, 0.2, SEAGREEN)
    for s in sup[1:-1]:
        _pier(m, ax, s, yb(s) - BEARING, min(-5.0, ground(s) - 1.5))
    # abutments: a solid block across the deck and out to the end of the wingwalls
    for a, b in ((0.0, s0), (s1, L)):
        base = min(ground(a), ground(b), yb(s0)) - 1.5
        ribbon(
            m, ax, a, b, -w + 0.35, w - 0.35, base, lambda s: y(s) - SLAB - 0.02, CONC
        )
    # the road carries on into the terrain
    for s, sg in ((0.0, -1), (L, 1)):
        approach.approach(
            m,
            fr,
            F,
            WAY,
            ax,
            s,
            sg,
            y(s),
            DECK_W,
            DATUM,
            maxlen=50.0,
            lines=[(0.0, YELLOWR, False), (-3.7, WHITE, False), (3.7, WHITE, False)],
        )
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=DATUM,
        parts=[("br_r323_vinca", m)],
        frame=fr,
        axis=ax,
    )


def check():
    """Deck level against the 2018 DSM, pier stations and ground, for the handoff."""
    r = build()
    ax, L = r["axis"], r["axis"].L
    y = deck_quad(F, WAY, DATUM, False, L)
    g = ground_fn(F, WAY, DATUM, False, L)
    for c, _d, dsm in _rows_of():
        print("s %5.0f  deck %.2f  dsm %.2f  diff %+.2f" % (c, y(c) + DATUM, dsm, y(c) + DATUM - dsm))  # fmt: skip
    s = (L - sum(SPANS)) / 2
    for sp in SPANS[:-1]:
        s += sp
        soffit = y(s) - SLAB - DEPTH - 0.06
        print("pier s %.1f  ground %.2f  soffit %.2f above water" % (s, g(s), soffit))


def _rows_of():
    import t2lib

    return t2lib._rows(F, WAY)
