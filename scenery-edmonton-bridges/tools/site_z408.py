"""Z408 111 Street over Blackmud Creek: two road decks side by side, with a shared-use path on the west one; T134 stands 5 m west.

Sourced: deck levels, edges, barriers and ground, 2018 LiDAR; expansion joints (so the deck ends), lanes and path, 2019 aerial;
two lanes each way, OSM ways 25500120 and 25500121 (the southbound way is drawn 7 m too far east there, over the gap: not used).
Assumed: three spans of 30, 38 and 30 m, the girders and their depth, piers, abutments, railing pattern, lamp positions.
s along OSM way 25500121 from its south end, t positive = west.
"""

from bridgelib import *

CODE, TITLE = "Z408", "111 Street / Blackmud Creek"
DATUM = 656.0
WAY = [(53.4448678, -113.5169147), (53.4458616, -113.5164982)]
S0, S1 = 5.4, 103.4
PIERS = (35.4, 73.4)
LEVEL = profile([(s, y - DATUM) for s, y in ((-30, 671.4), (-14, 670.75), (4, 670.13), (16, 669.75), (28, 669.35), (40, 668.95), (52, 668.6), (64, 668.33), (76, 668.08), (88, 667.93), (100, 667.8), (112, 667.7), (150, 667.95))])  # fmt: skip
GROUND = profile([(s, y - DATUM) for s, y in ((-4, 670.2), (5, 669.0), (10, 667.0), (22, 663.2), (34, 660.4), (46, 657.2), (58, 656.9), (70, 658.3), (82, 659.3), (94, 661.4), (106, 665.6), (112, 667.4))])  # fmt: skip
# deck edges, roadway, lanes; barriers (t0, t1)
DECKS = (
    dict(
        t=(-5.3, 6.3),
        road=(-4.6, 5.6),
        bars=((-5.3, -4.9), (5.9, 6.3)),
        rail=(-5.1, 6.1),
    ),
    dict(
        t=(7.5, 22.5),
        road=(8.2, 17.5),
        bars=((7.5, 7.9), (17.7, 18.1)),
        rail=(7.7, 17.9, 22.3),
    ),
)
DEPTH, SLAB = 1.7, 0.25


def build():
    lat0, lon0 = ((WAY[0][k] + WAY[1][k]) / 2 for k in (0, 1))
    fr = Frame(lat0, lon0)
    ax = fr.axis(WAY)
    m = BMesh()
    y, g = LEVEL, GROUND
    cuts = (S0, *PIERS, S1)
    for d in DECKS:
        t0, t1 = d["t"]
        ribbon(
            m,
            ax,
            S0,
            S1,
            t0,
            t1,
            lambda s: y(s) - SLAB,
            y,
            CONC,
            step=12.0,
            sw_bot=CONCD,
        )
        r0, r1 = d["road"]
        ribbon(m, ax, S0 - 14, S1 + 14, r0, r1, lambda s: y(s) - 0.3, lambda s: y(s) + 0.05 - 0.5 * max(0.0, max(S0 - 6 - s, s - S1 - 6) / 8), ASPHALT, step=4.0, sw_bot=CONCD)  # fmt: skip
        lane_dashes(
            m, ax, S0 - 5, S1 + 5, r0 + 0.8, r1 - 0.8, 2, lambda s: y(s) + 0.055
        )
        n = round((t1 - t0) / 2.4)
        for a, b in zip(cuts, cuts[1:]):  # girders
            for i in range(n):
                t = t0 + 1.0 + (t1 - t0 - 2.0) * i / (n - 1)
                ribbon(m, ax, a + 0.05, b - 0.05, t - 0.3, t + 0.3, lambda s: y(s) - SLAB - DEPTH, lambda s: y(s) - SLAB + 0.05, CONCD, step=0)  # fmt: skip
        for a, b in d["bars"]:  # concrete barriers, carried on beside the approaches
            ribbon(
                m,
                ax,
                S0 - 26,
                S1 + 26,
                a,
                b,
                lambda s: y(s) - 0.8,
                lambda s: y(s) + 0.82,
                CONC,
                step=12.0,
            )
        for t in d["rail"]:
            low = 0.82 if t < 20 else 0.1
            railing(m, ax, S0 - 6, S1 + 6, t, lambda s: y(s) + low, h=1.4 - low, post_step=3.0, sw_post=RAILSTEEL, rails=2 if t < 20 else 4, step=12.0, post_w=0.08)  # fmt: skip
        for p in PIERS:  # a cap on round columns
            top = y(p) - SLAB - DEPTH - 0.03
            ribbon(
                m,
                ax,
                p - 0.8,
                p + 0.8,
                t0 + 0.5,
                t1 - 0.5,
                top - 1.2,
                top,
                CONC,
                step=0,
            )
            k = 3 if t1 - t0 < 13 else 4
            for i in range(k):
                e, z = ax.en(p, t0 + 2.0 + (t1 - t0 - 4.0) * i / (k - 1))
                cyl(m, e, z, 0.55, 0.55, g(p) - 1.5, top - 1.15, CONC, n=12)
        for s, sg in ((S0, -1), (S1, 1)):  # abutments with wing walls
            a, b = sorted((s, s + sg * 1.2))
            ribbon(m, ax, a, b, t0, t1, g(s) - 4.5, y(s) - SLAB - 0.05, CONC, step=0)
            a, b = sorted((s + sg * 1.2, s + sg * 8.0))
            for q0, q1 in ((t0 + 0.02, t0 + 0.38), (t1 - 0.38, t1 - 0.02)):
                ribbon(
                    m, ax, a, b, q0, q1, g(s) - 4.0, lambda s: y(s) - 0.85, CONC, step=0
                )
    # the path, on the deck and a little beyond
    ribbon(m, ax, S0 - 14, S1 + 14, 18.4, 22.0, lambda s: y(s) - 0.28, lambda s: y(s) + 0.05 - 0.4 * max(0.0, max(S0 - 6 - s, s - S1 - 6) / 8), CONC, step=4.0)  # fmt: skip
    for s in (10.0, 56.0, 100.0):  # street lamps on the outer barriers
        for t, d in ((-5.1, 1), (17.9, -1)):
            e, z = ax.en(s, t)
            _x, _z, de, dn = ax.at(s)
            lamp(m, e, z, y(s) + 0.8, 9.0, 2.2, -dn * d, de * d)
    return dict(code=CODE, title=TITLE, lat0=lat0, lon0=lon0, alt=DATUM, parts=[("br_z408_111_street_blackmud", m)], frame=fr, axis=ax)  # fmt: skip
