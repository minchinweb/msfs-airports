"""R319 Henday northeast river bridges (Anthony Henday Drive, Highway 216, 2016): two four-span steel plate-girder decks and the
shared-use path hung under the southbound deck.  Reference: docs/edmonton-bridges/reference/R319-henday-northeast-river/.

Alberta Transportation Structure-Export.csv, file 77081 (IN SERVICE, status date 31 October 2016):
  77081-1 northbound (OSM 103484793, three lanes, east deck) and 77081-2 southbound (OSM 103484795, four lanes, west deck): spans
  67, 85, 85, 67 m (nominal 304 m), span type WG, weathering steel, precast concrete deck, clear roadway 20.8 m, skew -13 deg.
  77081-3 path (OSM 424803347): spans 56.272, 85, 85, 48.428 m (274.7 m), clear 4.2 m, hung under the southbound girders (COWI).
Piers: two round columns under a cap beam (2014 construction photograph; 2010 ISL concept section), the path passing between the
southbound columns.  Deck tops: quadratic through the 2018 LiDAR first returns along each way.  Path: straight between the
2018 bare-earth heights at the ends of its way (622.4 m north, 616.4 m south); that puts it about 619 m mid-river, the 2010
plan's minimum for the walkway's bottom flange.
Assumed, not published: gross width 21.8 m (20.8 m clear plus 0.5 m barriers), the decks centred on their OSM ways and trimmed
evenly to 304 m; girder depth 3.4 m (85 m / 25), six girder lines; column diameter 2.4 m and positions; cap depth 2.2 m; the
northbound deck's spare 6.7 m (the unused widening width) on its outer (east) side; the path deck 0.6 m deep on hangers every
8.5 m, with 1.2 m railings; light standards every 40 m on the median barrier (Mapillary 2018 frames).
Both axes run N -> S (s = 0 at the north end), t positive = east.  Datum 608.50 m: the 2018 LiDAR water surface here.
"""

import approach
from bridgelib import *
from interchange import SkewAxis
from t2lib import *

CODE, TITLE = "R319", "Henday northeast river bridges"
DATUM = 608.50
F = "R319-henday-northeast-river"
NB, SB, PATH = 103484793, 103484795, 424803347
SPANS = [67.0, 85.0, 85.0, 67.0]  # 77081-1 and -2
PSPANS = [
    48.428,
    85.0,
    85.0,
    56.272,
]  # 77081-3, listed N -> S here (the export lists them S -> N: the middle piers match)
DECK_LEN = sum(SPANS)  # 304
SKEW = 0.231  # tan of the published 13 deg: joints and piers run on downstream (north to south) toward the east
DEPTH, SLAB = 3.4, 0.3  # ASSUMED
COL_R, CAP_D = 1.2, 2.2  # ASSUMED
PATH_W = 4.2 + 0.6  # 4.2 m clear (Alberta) plus railing posts
PATH_DEPTH = 0.6


# deck edges off the OSM line (in the direction the axis is used), from the 2018 first returns (measured 2026-12-27); the northbound
# deck is 17.4 m wide there although Alberta gives both 20.8 m clear
EDGES = {NB: (-6.0, 11.25), SB: (-14.6, 6.45)}


def _deck(m, fr, way, reverse, lanes, carriage, inner, left_sign, t_lanes):
    _f, ax, _ = load_axis(F, way, reverse, origin=(fr.lat0, fr.lon0))
    L = ax.L
    s0 = (L - DECK_LEN) / 2
    s1 = s0 + DECK_LEN
    y = deck_quad(F, way, DATUM, reverse, L)
    ground = ground_fn(F, way, DATUM, reverse, L)
    ax = SkewAxis(ax, lambda s, t: SKEW * t, lambda s, t: y(s + SKEW * t) - y(s))
    tlo, thi = EDGES[way]
    girder_deck(
        m,
        ax,
        s0,
        s1,
        y,
        tlo,
        thi,
        ground,
        n_girders=6,
        depth=DEPTH,
        slab=SLAB,
        inner=inner,
        sidewalk=0,
        left_sign=left_sign,
        carriage=carriage,
        lanes=lanes,
        t_c=t_lanes,
        girder_sw=RUST,
        lamp_step=0,
    )
    # outer barrier is concrete too (Mapillary 2018): a concrete curb under girder_deck's steel rail
    outer = -inner
    te = (thi if outer > 0 else tlo) - outer * 0.25
    ribbon(
        m, ax, s0, s1, te - 0.25, te + 0.25, y, lambda s: y(s) + 0.85, CONC, step=12.0
    )
    # light standards on the median barrier, arms over the lanes
    s = s0 + 20.0
    while s < s1:
        e, n = ax.en(s, (thi if inner > 0 else tlo) - inner * 0.25)
        de, dn = ax.at(s)[2], ax.at(s)[3]
        lamp(m, e, n, y(s) + 0.85, 11.0, 2.5, inner * dn, -inner * de)
        s += 40.0
    return ax, y, ground, s0, s1


def _piers(m, ax, y, ground, s0, cols):
    for st in [sum(SPANS[:i]) for i in range(1, len(SPANS))]:
        s = s0 + st
        ysoff = y(s) - SLAB - DEPTH - 0.1
        ycap = ysoff - CAP_D
        yb = min(-5.0, ground(s) - 1.5)
        for t in cols:
            cx, cz = ax.en(s, t)
            cyl(m, cx, cz, COL_R, COL_R, yb, ycap + 0.3, PIERBEIGE, n=16)
        prism(
            m,
            nose_plan(
                ax,
                s,
                (cols[0] + cols[-1]) / 2,
                1.1,
                (cols[-1] - cols[0]) / 2 + 2.2,
                0.0,
                (False, False),
            ),
            ycap,
            ysoff,
            CONCD,
        )


def _on(m, fr, way, ax, y, s0, s1):
    """Carry the road on from both deck ends to the sim's, which starts a few metres off them (2026-12-29).  ax: the deck's axis."""
    pts = list(ax.p)
    fwd = Frame(fr.lat0, fr.lon0)
    a = fwd.axis(find_way(F, way))
    same = math.dist(a.p[0], pts[0]) < math.dist(a.p[0], pts[-1])
    for end in (True, False):
        nxt, seen = approach.continuation(F, way, end == same), {way}
        while nxt and nxt[1] not in seen and len(seen) < 6:
            more = [fr.en(*p) for p in nxt[0][1:]]
            pts = pts + more if end else more[::-1] + pts
            seen.add(nxt[1])
            nxt = approach.continuation(F, nxt[1], nxt[2])
    line = Axis(pts)
    tlo, thi = EDGES[way]
    t = (tlo + thi) / 2
    o = project(line, *ax.en(0.0), 4000)[0]
    mid = Axis([line.en(q, t) for q in line.cum])
    back = 2.8  # the deck's ends are skewed: the road starts under them
    for s, sign in ((s0 + back, -1), (s1 - back, 1)):
        q = project(mid, *line.en(o + s, t), 4000)[0]
        deep = (
            3.5 if (way, sign) == (SB, -1) else 1.5
        )  # the ground is levelled there (terrain_extra)
        up = 0.8 if sign < 0 else 0.4  # m the sim's ground stands above the LiDAR's
        approach.approach(m, fr, F, None, mid, q, sign, y(s) - 0.06, thi - tlo - 1.0, DATUM - up, tuck=True, under=deep, level=30.0)  # fmt: skip


def build():
    _f, axs, _ = load_axis(F, SB, False)
    mid = axs.at(axs.L / 2)
    lat0, lon0 = _f.ll(mid[0], mid[1])
    fr = Frame(lat0, lon0)
    m = BMesh()
    # southbound: 4 lanes (14.8 m) centred on the deck, 3 m shoulders; median (inner) side is east, travel N -> S so its left is +t
    ax_s, y_s, g_s, s0s, s1s = _deck(
        m, fr, SB, False, 4, 14.8, +1, +1, sum(EDGES[SB]) / 2
    )
    # northbound: 3 lanes (11.1 m) from a 3 m inside shoulder on the west (median) side; travel S -> N so its left is -t
    ax_n, y_n, g_n, s0n, s1n = _deck(
        m, fr, NB, True, 3, 11.1, -1, -1, EDGES[NB][0] + 0.5 + 3.0 + 5.55
    )
    _on(m, fr, SB, load_axis(F, SB, False, origin=(lat0, lon0))[1], y_s, s0s, s1s)
    _on(m, fr, NB, load_axis(F, NB, True, origin=(lat0, lon0))[1], y_n, s0n, s1n)
    _piers(m, ax_n, y_n, g_n, s0n, (-2.4, 7.6))
    # southbound columns stand west of the path, which is mapped 3.5 to 4.7 m east of the way, under the deck edge (ASSUMED)
    _piers(m, ax_s, y_s, g_s, s0s, (-12.0, 0.0))
    # the path, hung under the southbound girders
    _p, axp, pn = load_axis(F, PATH, False, origin=(lat0, lon0))
    gp = ground_fn(F, PATH, DATUM, False, axp.L)
    yn, ys = gp(0.0), gp(axp.L)
    yp = lambda s: yn + (ys - yn) * s / axp.L
    ps0, ps1 = 0.0, axp.L
    ribbon(
        m,
        axp,
        ps0,
        ps1,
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
            ps0,
            ps1,
            sg * (PATH_W / 2 - 0.15),
            yp,
            h=1.2,
            post_step=2.5,
            sw_post=RUST,
            rails=3,
            step=10.0,
            post_w=0.1,
        )
    # hangers from the two nearest southbound girders down to the path edges, every 8.5 m
    k = int(axp.L // 8.5)
    for i in range(1, k):
        s = axp.L * i / k
        e, n = axp.en(s)
        ss, _t = project(ax_s, e, n, 2000)
        if not (s0s < ss < s1s):
            continue
        ytop = y_s(ss) - SLAB - DEPTH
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
        parts=[("br_r319_henday_ne", m)],
        frame=fr,
        axis=ax_s,
        terrain_extra=[  # a bump in the sim's ground came up through the north end of the southbound approach (seen in the sim, 2026-12-29)
            (
                "flatten",
                "R319 bump under the north approach",
                round(DATUM + 23.4, 2),
                [
                    (53.6095037, -113.3546132),
                    (53.6097302, -113.3547076),
                    (53.6097689, -113.3544436),
                    (53.6095419, -113.354349),
                ],
            )
        ],
    )
