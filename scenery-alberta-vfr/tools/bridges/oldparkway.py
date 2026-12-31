"""R284 and R285: the two concrete bridges of the first Icefields Parkway over the North Saskatchewan River (dated 1938 and 1939).

Sourced: line and length from OSM; about 7 m between the outer faces from an aerial; the curved underside, solid parapets with sunk
panels, posts, a wide cap and the broken parapet end at R285 from photographs (links in docs/edmonton-bridges/PRIORITY.md).
Assumed: R285's underside (as R284), arch span and rise, parapet height (1 m).  There is no LiDAR, so the model's origin is the road at one end of the
bridge and it is placed on the sim's own ground there (gen_bridges.ON_GROUND).
"""

from bridgelib import *


def bridge(code, title, model, a, b, alt, broken=False):
    fr = Frame(*a)
    ax = fr.axis([a, b])
    m, L, H = BMesh(), ax.L, 3.5
    ribbon(m, ax, 0, L, -H + 0.02, H - 0.02, -0.5, 0.0, CONCD, step=5, sw_top=BALLAST)
    s0, s1 = L / 2 - 4.5, L / 2 + 4.5  # arch opening
    n = 12
    soff = lambda s: -0.9 - 2.4 * abs((s - L / 2) / 4.5) ** 2.2
    st = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
    for p, q in zip(st, st[1:]):
        c = ax.p3((p + q) / 2, 0, -0.55)
        for t in (-H, H):
            m.poly(
                [
                    ax.p3(p, t, soff(p)),
                    ax.p3(q, t, soff(q)),
                    ax.p3(q, t, 0.0),
                    ax.p3(p, t, 0.0),
                ],
                CONC,
                c,
            )
        m.poly(
            [
                ax.p3(p, -H, soff(p)),
                ax.p3(q, -H, soff(q)),
                ax.p3(q, H, soff(q)),
                ax.p3(p, H, soff(p)),
            ],
            CONCD,
            c,
        )
    for p, q in ((0.0, s0), (s1, L)):  # abutments
        ribbon(m, ax, p, q, -H, H, -9.0, -0.55, CONC)
        for t in (-H, H):
            c = ax.p3((p + q) / 2, 0, -0.3)
            m.poly(
                [
                    ax.p3(p, t, -0.55),
                    ax.p3(q, t, -0.55),
                    ax.p3(q, t, 0.0),
                    ax.p3(p, t, 0.0),
                ],
                CONC,
                c,
            )
    for side in (-1, 1):
        e = L - 3.0 if broken and side > 0 else L
        t0, t1 = sorted((side * (H - 0.35), side * H))
        ribbon(m, ax, 0, e, t0, t1, 0.0, 0.85, CREAM)
        ribbon(m, ax, 0.04, e - 0.04, t0 - 0.08, t1 + 0.08, 0.85, 1.02, TRIM)
        k = 5
        for i in range(k + 1):
            s = L * i / k
            if s <= e:
                ribbon(
                    m,
                    ax,
                    max(0, s - 0.3),
                    min(e, s + 0.3) if s < e else e,
                    t0 - 0.12,
                    t1 + 0.12,
                    0.0,
                    1.1,
                    CREAM,
                )
        for i in range(int(e / 0.62)):  # sunk panels, drawn as dark strips
            s = 0.45 + i * 0.62
            if (
                min(abs(s + 0.12 - L * j / k) for j in range(k + 1)) < 0.5
                or s + 0.24 > e - 0.3
            ):
                continue
            for t, d in ((t0 - 0.04, -1), (t1 + 0.04, 1)):
                m.poly(
                    [
                        ax.p3(s, t, 0.15),
                        ax.p3(s + 0.24, t, 0.15),
                        ax.p3(s + 0.24, t, 0.75),
                        ax.p3(s, t, 0.75),
                    ],
                    PIERBEIGE,
                    ax.p3(s, t - d, 0.4),
                )
    return dict(
        code=code,
        title=title,
        lat0=a[0],
        lon0=a[1],
        alt=alt,
        parts=[(model, m)],
        frame=fr,
        axis=ax,
        views=[("a", ax.heading() + 70.0, 8.0), ("b", ax.heading() + 60.0, 40.0)],
        preview=dict(water=False),
    )
