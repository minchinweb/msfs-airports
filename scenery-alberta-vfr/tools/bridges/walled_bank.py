"""Roads on a bank between retaining walls that neither the bare-earth LiDAR nor the sim's ground has (Q101, Q396).

bank(m, rows, ...): rows = [(metres north, west edge, east edge, level)], edges inside the walls, straight between rows.
"""

from bridgelib import *


def bank(m, rows, foot, parapets, left=1, shift=(0.0, 0.0, 0.0), lanes=True):
    """left: the edge with the yellow line, 1 = west (northbound), 2 = east (southbound); foot(north): level of the walls' foot;
    parapets = [(edge, first row, last row)] by metres north; shift = (east, north, up) added to every row; lanes: draw the lines.
    """
    dx, dn, dy = shift
    span = [(p, q) for _k, p, q in parapets]
    P3 = lambda e, y, n: (e + dx, y + dy, n + dn)
    for a, b in zip(rows[:-1], rows[1:]):
        c = P3((a[1] + a[2]) / 2, (a[3] + b[3]) / 2 - 1.5, (a[0] + b[0]) / 2)
        top = [(a[1], a[3], a[0]), (b[1], b[3], b[0]), (b[2], b[3], b[0]), (a[2], a[3], a[0])]  # fmt: skip
        m.poly([P3(*p) for p in top], ASPHALT, c)
        for k in (1, 2):
            side = [(a[k], a[3], a[0]), (b[k], b[3], b[0]), (b[k], foot(b[0]), b[0]), (a[k], foot(a[0]), a[0])]  # fmt: skip
            m.poly([P3(*p) for p in side], CONC, c)
        if not lanes or not any(p <= a[0] and b[0] <= q for p, q in span):
            continue
        # lane lines about 3.6 m apart
        n = max(1, round((min(a[2] - a[1], b[2] - b[1]) - 1.6) / 3.6))
        L = b[0] - a[0]

        def line(u, v, f, sw):
            def at(q, e):
                w, x = (a[i] + (b[i] - a[i]) * q / L for i in (1, 2))
                lo, hi = w + 0.8, x - 0.8
                return P3(lo + (hi - lo) * f + e, a[3] + (b[3] - a[3]) * q / L + 0.02, a[0] + q)  # fmt: skip

            m.poly([at(u, -0.08), at(v, -0.08), at(v, 0.08), at(u, 0.08)], sw, c)

        line(0.0, L, 0.0, YELLOWR if left == 1 else WHITE)
        line(0.0, L, 1.0, YELLOWR if left == 2 else WHITE)
        for j in range(1, n):
            q = 2.0
            while q + 3.0 < L:
                line(q, q + 3.0, j / n, WHITE)
                q += 9.0
    # parapets, just outside the road's edges
    for k, p, q in parapets:
        part = [r for r in rows if p <= r[0] <= q]
        ax = Axis([(r[k] + dx, r[0] + dn) for r in part])
        y = profile(list(zip(ax.cum, [r[3] + dy for r in part])))
        t0, t1 = (0.02, 0.32) if k == 1 else (-0.32, -0.02)
        ribbon(m, ax, 0.0, ax.L, t0, t1, lambda s: y(s) - 0.5, lambda s: y(s) + 0.85, CONC)  # fmt: skip
