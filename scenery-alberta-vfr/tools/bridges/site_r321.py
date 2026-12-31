"""R321 Highway 15 North Saskatchewan River bridges at Fort Saskatchewan: the 1957 deck-truss bridge (north-westbound), the 2022
steel-girder twin (south-eastbound) and the 2023 path hung under the twin.  Reference: docs/edmonton-bridges/reference/
R321-highway-15-fort-saskatchewan/.

Alberta Transportation Structure-Export.csv, file 74452:
  74452-1 (1957, OSM 174950733): 8 spans, nominal 353.8 m; the export lists 18.3, 48.8, 48.8, 61, 61 and the rest is INFERRED as
  48.8, 48.8, 18.3 (the remainder is exactly that, giving a symmetric layout).  Span types DT and RB, read here as deck truss and
  rolled-beam end spans (ASSUMED reading).  Gross deck width 11.3 m, clear 9.8 m, concrete piers.
  74452-2 (2022, OSM 685010204): spans 47, 59, 70, 95, 66 m from the SE end (337 m), WG weathering steel, gross 14.15 m,
  rectangular concrete pier shafts.
  74452-3 (2023, OSM 1187907637): path spans 10.1, 58.6, 70, 95, 43.6 m (277.3 m), 4.2 m clear, on the twin's piers; "underslung"
  (Canadian Consulting Engineer; Global News: "underneath the new highway bridge").
Deck tops: quadratic through the 2018 LiDAR first returns along the old deck (619.97 SE end, 620.84 crest, 620.04 NW end).
The 2018 survey predates the twin; the twin is ASSUMED to share the old deck's grade.  Path: straight between the 2018 bare-earth
heights at the ends of its way (as at R319), hangers to the twin's girders.
Assumed, not published: truss planes at +/-3.8 m and 6.5 m deep (Pratt, about 6 m panels), steel colour, 1.0 m stringers and
rolled beams; old piers solid concrete walls with round noses; the twin's girders 3.6 m deep, five lines; its piers two
rectangular columns under a cap; the path deck 0.6 m deep with 1.2 m railings, hangers every 8.5 m; no lamps (none checked).
Axes run SE -> NW (s = 0 at the SE end), t positive = SW (left of the axis direction).  Datum 599.90 m: 2018 LiDAR water surface.
"""

import approach
from bridgelib import *
from t2lib import *

CODE, TITLE = "R321", "Highway 15 North Saskatchewan River bridges, Fort Saskatchewan"
DATUM = 599.90
F = "R321-highway-15-fort-saskatchewan"
OLD, NEW, PATH = 174950733, 685010204, 1187907637
OSPANS = [
    18.3,
    48.8,
    48.8,
    61.0,
    61.0,
    48.8,
    48.8,
    18.3,
]  # 74452-1; last three INFERRED
NSPANS = [47.0, 59.0, 70.0, 95.0, 66.0]  # 74452-2, from the SE end
O_W, N_W = 11.3, 14.15  # gross deck widths (Alberta)
TT, TRUSS_D, STRINGER = 3.8, 6.5, 1.0  # ASSUMED
N_DEPTH, SLAB = 3.6, 0.3  # ASSUMED
COLS, CAP_D = (
    -6.3,
    3.5,
), 2.0  # ASSUMED, in the twin's own t; the path (t -2.5 to -2.9) passes between
PATH_W, PATH_DEPTH = 4.2 + 0.6, 0.6
OLDST = DGREY  # ASSUMED colour of the 1957 steel


def _old(m, fr):
    _f, ax, _ = load_axis(F, OLD, False, origin=(fr.lat0, fr.lon0))
    L = ax.L
    s0 = (L - sum(OSPANS)) / 2
    s1 = s0 + sum(OSPANS)
    y = deck_quad(F, OLD, DATUM, False, L)
    ground = ground_fn(F, OLD, DATUM, False, L)
    # deck, stringers / rolled beams 1.0 m deep; median (inner) side faces the twin, SW = +t; travel SE -> NW, so its left is +t
    girder_deck(
        m,
        ax,
        s0,
        s1,
        y,
        -O_W / 2,
        O_W / 2,
        ground,
        n_girders=4,
        depth=STRINGER,
        slab=SLAB,
        inner=+1,
        sidewalk=0,
        left_sign=+1,
        carriage=7.4,
        lanes=2,
        girder_sw=OLDST,
        lamp_step=0,
    )
    sup = [s0 + sum(OSPANS[:i]) for i in range(len(OSPANS) + 1)]
    ttop = lambda s: y(s) - SLAB - STRINGER - 0.2
    for a, b in zip(
        sup[1:-2], sup[2:-1]
    ):  # truss spans: all but the two 18.3 m end spans
        npan = max(6, round((b - a) / 6.1))
        yt = ttop((a + b) / 2)
        yb = yt - TRUSS_D
        for t in (-TT, TT):
            truss_plane(
                m,
                ax,
                t,
                a,
                b,
                yt,
                yb,
                npan,
                kind="pratt",
                chord=(0.7, 0.8),
                web=(0.35, 0.45),
                sw=OLDST,
                sw_web=OLDST,
            )
        S = [a + (b - a) * i / npan for i in range(npan + 1)]
        for s in S:
            beam(m, ax.p3(s, -TT, yt), ax.p3(s, TT, yt), 0.8, 0.4, OLDST)
            beam(m, ax.p3(s, -TT, yb), ax.p3(s, TT, yb), 0.3, 0.3, OLDST)
        for i in range(npan):
            x_brace(m, ax, S[i], S[i + 1], -TT, TT, yb, 0.25, 0.25, OLDST)
    # piers: solid round-nosed concrete walls under the trusses; the two at the truss ends also carry the rolled beams
    for i, s in enumerate(sup[1:-1], start=1):
        yb = ttop(s) - TRUSS_D - 0.5
        base = min(-5.0, ground(s) - 1.5)
        prism(m, nose_plan(ax, s, 0.0, 1.1, TT + 1.0, 1.1), base, yb, CONCD)
        prism(
            m,
            nose_plan(ax, s, 0.0, 1.4, TT + 1.4, 0.0, (False, False)),
            yb,
            yb + 0.4,
            CONC,
        )
        if i in (1, len(OSPANS) - 1):
            side = -1 if i == 1 else 1  # rolled-beam side of the pier
            prism(
                m,
                nose_plan(
                    ax, s + side * 0.7, 0.0, 0.6, O_W / 2 - 0.5, 0.0, (False, False)
                ),
                yb,
                ttop(s) + 0.1,
                CONCD,
            )
    return ax, y, ground


def _new(m, fr, ax_o, y_o):
    _f, ax, _ = load_axis(F, NEW, True, origin=(fr.lat0, fr.lon0))
    L = ax.L
    s0 = (L - sum(NSPANS)) / 2
    s1 = s0 + sum(NSPANS)

    def y(s):  # ASSUMED: the old deck's grade, read across
        e, n = ax.en(s)
        so, _t = project(ax_o, e, n, 2000)
        return y_o(so)

    ground = ground_fn(F, NEW, DATUM, True, L)
    # inner side faces the old bridge (NE = -t); travel NW -> SE, so its left is -t
    girder_deck(
        m,
        ax,
        s0,
        s1,
        y,
        -N_W / 2,
        N_W / 2,
        ground,
        n_girders=5,
        depth=N_DEPTH,
        slab=SLAB,
        inner=-1,
        sidewalk=0,
        left_sign=-1,
        carriage=7.4,
        lanes=2,
        girder_sw=RUST,
        lamp_step=0,
    )
    for st in [sum(NSPANS[:i]) for i in range(1, len(NSPANS))]:
        s = s0 + st
        ysoff = y(s) - SLAB - N_DEPTH - 0.1
        ycap = ysoff - CAP_D
        yb = min(-5.0, ground(s) - 1.5)
        for t in COLS:
            prism(
                m,
                nose_plan(ax, s, t, 1.0, 0.8, 0.0, (False, False)),
                yb,
                ycap + 0.2,
                CONC,
            )
        prism(
            m,
            nose_plan(ax, s, 0.0, 1.0, N_W / 2 - 0.6, 0.0, (False, False)),
            ycap,
            ysoff,
            CONCD,
        )
    return ax, y, ground, s0, s1


def _on(m, fr, way, ends):
    """Carry the road on from the deck ends (axis stations on the way's own node order)."""
    a = fr.axis(find_way(F, way))
    for s, sign, y in ends:
        approach.approach(
            m,
            fr,
            F,
            way,
            a,
            min(max(s, 0.0), a.L),
            sign,
            y,
            O_W if way == OLD else N_W,
            DATUM,
            lines=[
                (3.7, YELLOWR, False),
                (-3.7, WHITE, False),
                (0.0, WHITE, True),
            ],
            # the sim's eastbound road lies nearer the median than the 2022 bridge
            shift=0.0 if way == OLD else (7.5 if sign > 0 else -4.5),
            under=approach.UNDER if way == OLD else 2.8,
        )


def build():
    _f, axo, _ = load_axis(F, OLD, False)
    mid = axo.at(axo.L / 2)
    lat0, lon0 = _f.ll(mid[0], mid[1])
    fr = Frame(lat0, lon0)
    m = BMesh()
    ax_o, y_o, _g_o = _old(m, fr)
    ax_n, y_n, _g_n, s0n, s1n = _new(m, fr, ax_o, y_o)
    so = (ax_o.L - sum(OSPANS)) / 2
    _on(m, fr, OLD, ((so, -1, y_o(so)), (ax_o.L - so, 1, y_o(ax_o.L - so))))
    _on(
        m, fr, NEW, ((ax_n.L - s1n, -1, y_n(s1n)), (ax_n.L - s0n, 1, y_n(s0n)))
    )  # its axis runs against the way
    # the path, hung under the twin
    _p, axp, _pn = load_axis(F, PATH, False, origin=(lat0, lon0))
    gp = ground_fn(F, PATH, DATUM, False, axp.L)
    ya, yb = gp(0.0), gp(axp.L)
    yp = lambda s: ya + (yb - ya) * s / axp.L
    ribbon(
        m,
        axp,
        0.0,
        axp.L,
        -PATH_W / 2,
        PATH_W / 2,
        lambda s: yp(s) - PATH_DEPTH,
        yp,
        CONC,
        step=10.0,
        sw_top=CONC,
        sw_bot=CONCD,
    )
    for sg in (-1, 1):
        railing(
            m,
            axp,
            0.0,
            axp.L,
            sg * (PATH_W / 2 - 0.15),
            yp,
            h=1.2,
            post_step=2.5,
            sw_post=RUST,
            rails=3,
            step=10.0,
            post_w=0.1,
        )
    k = int(axp.L // 8.5)
    for i in range(1, k):
        s = axp.L * i / k
        e, n = axp.en(s)
        sn, _t = project(ax_n, e, n, 2000)
        if not (s0n < sn < s1n):
            continue
        ytop = y_n(sn) - SLAB - N_DEPTH
        if ytop - yp(s) < 1.0:
            continue
        for sg in (-1, 1):
            p = axp.p3(s, sg * (PATH_W / 2 + 0.1), 0.0)
            beam(
                m,
                (p[0], yp(s) - PATH_DEPTH, p[2]),
                (p[0], ytop, p[2]),
                0.14,
                0.14,
                RUST,
            )
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=DATUM,
        parts=[("br_r321_hwy15_fort_sask", m)],
        frame=fr,
        axis=ax_o,
    )


def check():
    """Print the path's offset under the twin and its clearances, for the handoff."""
    _f, axo, _ = load_axis(F, OLD, False)
    mid = axo.at(axo.L / 2)
    lat0, lon0 = _f.ll(mid[0], mid[1])
    fr = Frame(lat0, lon0)
    m = BMesh()
    ax_o, y_o, _ = _old(m, fr)
    ax_n, y_n, g_n, s0n, s1n = _new(m, fr, ax_o, y_o)
    _p, axp, _ = load_axis(F, PATH, False, origin=(lat0, lon0))
    gp = ground_fn(F, PATH, DATUM, False, axp.L)
    print(
        "old deck y (above datum): SE %.2f mid %.2f NW %.2f"
        % (y_o(0), y_o(ax_o.L / 2), y_o(ax_o.L))
    )
    print("twin s0 %.1f s1 %.1f" % (s0n, s1n))
    for f in (0.0, 0.25, 0.5, 0.75, 1.0):
        s = axp.L * f
        e, n = axp.en(s)
        sn, tn = project(ax_n, e, n, 2000)
        yp = gp(0.0) + (gp(axp.L) - gp(0.0)) * f
        print(
            "path s %.0f: twin s %.1f t %.2f, path y %.2f, girder bottom %.2f, ground %.2f"
            % (s, sn, tn, yp, y_n(sn) - SLAB - N_DEPTH, gp(s))
        )
