"""R312 Capilano Bridge (1969, City B112): Wayne Gretzky Drive / Capilano Freeway over the North Saskatchewan River, six lanes and
a shared path on one deck.  Reference: docs/edmonton-bridges/reference/R312-capilano/.

Alberta Transportation Structure-Export.csv, 76741-1: five spans 45.7, 61, 76.2, 61, 45.7 m (nominal 289.6 m; theoretical 311.2 m),
span type WG (welded steel girders), gross deck 29.3 m, clear roadway 21.9 m.  Deck replaced with precast panels in 2004 (ISL).
Form, from the 2014 Commons photograph (`photos/east-elevation-piers-2014.jpg`): red-painted steel girders on bearings, hidden from
the side by a tall cream concrete fascia; each pier two tapered rectangular concrete shafts, joined near the water by a low wall
at the river piers; plain concrete parapet on the east edge, a railing on the west; light standards on brackets outside the
fascia.  The shared path is on the west edge (OSM cycleway 209949968).  A concrete median barrier (Mapillary 2018).
Plan: the southbound way 22916482 (N -> S) is the axis, t positive = east; the deck is centred on the OSM outline 642360971 and
the 289.6 m between abutments is centred on the way.  Deck top: quadratic through the 2018 LiDAR first returns on that way.
Assumed (flagged): the cross-section split of the 29.3 m (0.85 m fascias, 4.2 m path, 0.6 m barriers, two 10.5 m carriageways,
0.9 m median), girder depth 3.0 m (76.2 / 25) and six lines, fascia depth 2.4 m, shaft sizes and spacing, the wall height,
lamp spacing (38 m, both edges), and which piers stand in water (those whose 2018 ground is within 1 m of the water surface).
"""

from bridgelib import *
from t2lib import *

CODE, TITLE = "R312", "Capilano Bridge"
DATUM = 611.85  # 2018 LiDAR water surface under the bridge
F, WAY, OUTLINE = "R312-capilano", 22916482, 642360971
SPANS = [45.7, 61.0, 76.2, 61.0, 45.7]  # 76741-1
DECK_LEN = sum(SPANS)
GROSS_W = 29.3
DEPTH, SLAB, FASCIA = 3.0, 0.3, 2.4


def build():
    fr0, ax0, _ = load_axis(F, WAY, False)
    mid = ax0.at(ax0.L / 2)
    lat0, lon0 = fr0.ll(mid[0], mid[1])
    fr, ax, _ = load_axis(F, WAY, False, origin=(lat0, lon0))
    L = ax.L
    s0 = (L - DECK_LEN) / 2
    s1 = s0 + DECK_LEN
    olo, ohi, _a, _b = outline_t(F, OUTLINE, fr, ax)
    tc = (olo + ohi) / 2
    tlo, thi = tc - GROSS_W / 2, tc + GROSS_W / 2
    y = deck_quad(F, WAY, DATUM, False, L)
    ground = ground_fn(F, WAY, DATUM, False, L)
    m = BMesh()
    # cross-section, west (tlo) to east (thi)
    t_rail = tlo + 0.85 + 0.15
    p0, p1 = tlo + 0.85 + 0.3, tlo + 0.85 + 0.3 + 4.2  # path
    b0, b1 = p1, p1 + 0.6  # barrier path | southbound
    sb0, sb1 = b1, b1 + 10.5  # southbound carriageway
    m0, m1 = sb1, sb1 + 0.9  # median barrier
    nb0, nb1 = m1, m1 + 10.5  # northbound carriageway
    e0, e1 = nb1, thi - 0.85  # east parapet
    top = lambda s: y(s) + 0.9
    # slab, asphalt top, raised path
    ribbon(
        m,
        ax,
        s0,
        s1,
        tlo,
        thi,
        lambda s: y(s) - SLAB,
        y,
        CONC,
        step=12.0,
        sw_top=ASPHALT,
        sw_bot=CONCD,
    )
    ribbon(m, ax, s0, s1, tlo + 0.85, p1, y, lambda s: y(s) + 0.2, CONC, step=12.0)
    for a, b in ((b0, b1), (m0, m1), (e0, e1)):
        ribbon(m, ax, s0, s1, a, b, y, lambda s: y(s) + 0.85, CONC, step=12.0)
    railing(
        m,
        ax,
        s0,
        s1,
        t_rail,
        lambda s: y(s) + 0.2,
        h=1.3,
        post_step=2.5,
        sw_post=GREY,
        rails=3,
        step=12.0,
        post_w=0.1,
    )
    # markings: white outer edges, yellow at the median, dashed lane lines
    for a, b, lt in ((sb0, sb1, sb1), (nb0, nb1, nb0)):
        lane_dashes(m, ax, s0, s1, a + 0.3, b - 0.3, 3, y)
        for t, sw in (
            (a + 0.3, WHITE if lt != a else YELLOWR),
            (b - 0.3, WHITE if lt != b else YELLOWR),
        ):
            ribbon(
                m,
                ax,
                s0,
                s1,
                t - 0.08,
                t + 0.08,
                y,
                lambda s: y(s) + 0.02,
                sw,
                step=12.0,
                caps=False,
            )
    # cream fascia on both edges, from the parapet top down over the girders
    for a, b in ((tlo, tlo + 0.85), (thi - 0.85, thi)):
        ribbon(
            m,
            ax,
            s0,
            s1,
            a,
            b,
            lambda s: y(s) - FASCIA,
            lambda s: y(s) + (0.85 if b == thi else 0.2),
            CREAM,
            step=12.0,
        )
    # red girders and cross frames
    tg = [tlo + 3.0 + i * (GROSS_W - 6.0) / 5 for i in range(6)]
    yb = lambda s: y(s) - SLAB - DEPTH
    for t in tg:
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - 0.12,
            t + 0.12,
            yb,
            lambda s: y(s) - SLAB,
            RED,
            step=12.0,
            caps=True,
        )
        ribbon(
            m, ax, s0, s1, t - 0.45, t + 0.45, lambda s: yb(s) - 0.1, yb, RED, step=12.0
        )
    k = max(1, int(round(DECK_LEN / 7.5)))
    for i in range(k + 1):
        s = s0 + DECK_LEN * i / k
        yy = y(s) - SLAB - DEPTH * 0.5
        beam(m, ax.p3(s, tg[0], yy), ax.p3(s, tg[-1], yy), DEPTH * 0.55, 0.12, RED)
    # abutments
    for s, sg in ((s0, -1), (s1, 1)):
        ya = min(yb(s) - 1.0, ground(s) - 1.2)
        ribbon(
            m,
            ax,
            s - (2.0 if sg < 0 else 0.0),
            s + (0.0 if sg < 0 else 2.0),
            tlo - 0.5,
            thi + 0.5,
            ya,
            y(s) - SLAB,
            CONCD,
        )
    # piers: two tapered rectangular shafts, a low wall between them at the river piers
    shafts = (tc - 7.5, tc + 7.5)
    for st in [sum(SPANS[:i]) for i in range(1, len(SPANS))]:
        s = s0 + st
        ytop = yb(s) - 0.6  # under the bearings
        g = ground(s)
        ybase = min(-4.0, g - 1.5)
        for t in shafts:
            frustum(
                m,
                nose_plan(ax, s, t, 1.6, 2.4, 0.0, (False, False)),
                nose_plan(ax, s, t, 1.2, 2.0, 0.0, (False, False)),
                ybase,
                ytop,
                PIERBEIGE,
            )
            for dt in (-1.2, 1.2):  # bearings
                prism(
                    m,
                    nose_plan(ax, s, t + dt, 0.5, 0.4, 0.0, (False, False)),
                    ytop,
                    yb(s) - 0.1,
                    RED,
                )
        if g < 1.0:
            prism(
                m,
                nose_plan(ax, s, tc, 1.4, 7.5, 0.0, (False, False)),
                ybase,
                2.5,
                PIERBEIGE,
            )
    # light standards on brackets outside the fascia, arms over the road
    s = s0 + 19.0
    while s < s1:
        for sg, edge in ((-1, tlo), (1, thi)):
            ee, nn = ax.en(s, edge + sg * 0.5)
            de, dn = ax.at(s)[2], ax.at(s)[3]
            prism(
                m,
                nose_plan(ax, s, edge + sg * 0.5, 0.5, 0.6, 0.0, (False, False)),
                y(s) - 1.2,
                y(s) - 0.6,
                CREAM,
            )
            lamp(m, ee, nn, y(s) - 0.6, 12.5, 3.0, sg * dn, -sg * de, sw=CREAM)
        s += 38.0
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=DATUM,
        parts=[("br_r312_capilano", m)],
        frame=fr,
        axis=ax,
    )
