"""Shared builder for the LRT's ground-level track, trenches, tunnel mouths and stops (K, P and U sites).

Data: docs/edmonton-bridges/lrt-tracks.json (OSM centre lines) and lrt-ground.json (2018 LiDAR bare earth every 5 m along them, road and
path crossings, platforms).  Everything is measured along a PRIMARY route (one track of each pair): s in metres, t positive to the
left.  The second track (PARTNER) runs the other way on its left, and takes its rail level from the primary, so the two beds meet
midway in one plane.

Rail level: the smoothed ground plus LIFT, eased down to CROSS_LIFT at road and path crossings, with the points of CONTROL where the
track meets a bridge model or runs in a trench.  Line type: Valley Line = flat concrete slab with the rails set in it; Capital and Metro
Lines = gravel ballast with concrete ties (William, 2026-12-27).
"""

import json

from bridgelib import *
from bridgelib import _cross, _dot, _unit, min_size_for

DOCS = ROOT / "docs/edmonton-bridges"
_T = json.loads((DOCS / "lrt-tracks.json").read_text(encoding="utf-8"))["routes"]
_G = json.loads((DOCS / "lrt-ground.json").read_text(encoding="utf-8"))
_T = dict(enumerate(_T))


def _join():
    """Route 145/146: the Quarters track (45/46) carried on into the first 130 m of the tunnel ways (148/149), for U397."""
    ax = Frame(*_T[148]["points"][0]).axis(_T[148]["points"])
    k = next(i for i, c in enumerate(ax.cum) if c > 125) + 1
    _T[145] = {"points": _T[45]["points"] + _T[148]["points"][1:k]}
    bx = Frame(*_T[149]["points"][-1]).axis(_T[149]["points"][::-1])
    k = next(i for i, c in enumerate(bx.cum) if c > 125) + 1
    _T[146] = {"points": _T[149]["points"][-k:] + _T[46]["points"][1:]}
    end = _G["ground"]["45"][-1][0]
    _G["ground"]["145"] = _G["ground"]["45"] + [
        [end + s, y] for s, y in _G["ground"]["148"][1:]
    ]


_join()

# Capital Line South: OpenStreetMap maps one centre line (route 12) for both tracks.  Offsets of the right (northbound) and left tracks
# from it, by station of route 12: spread for the two centre platforms, moved 3 m west at T134 (5 m clear of the road bridge), and onto
# the existing tracks at Century Park.  The tracks become routes 112 and 113.
SPREAD = {
    112: [(0, -5.4), (160, -5.4), (260, -2.15), (2640, -2.15), (2730, -5.4), (2950, -5.4), (3050, -2.15), (3266, -2.15), (3366, 0.85), (3484, 0.85), (3584, -2.15), (4500, -2.15), (4660, 0.0)],
    113: [(0, 5.4), (160, 5.4), (260, 2.15), (2640, 2.15), (2730, 5.4), (2950, 5.4), (3050, 2.15), (3266, 2.15), (3366, 5.15), (3484, 5.15), (3584, 2.15), (4440, 2.15), (4660, 11.94)],
}  # fmt: skip


def _south():
    fr = Frame(53.53, -113.48)
    ax = fr.axis(_T[12]["points"])
    n = round(ax.L / 8)
    us = sorted({*ax.cum, *(ax.L * i / n for i in range(n + 1))})
    us = [u for i, u in enumerate(us) if i == 0 or u - us[i - 1] > 0.5]
    us[-1] = ax.L
    round_off = profile([(20, 0), (60, 1), (1720, 1), (1760, 0), (2335, 0), (2375, 1), (3300, 1), (3340, 0), (3510, 0), (3550, 1), (4600, 1), (4650, 0)])  # fmt: skip
    for rid, tab in SPREAD.items():
        pts = []
        for (
            u
        ) in us:  # square to the smoothed heading, so that the offset line has no kinks
            (a, b), (c, d) = ax.en(max(0, u - 12)), ax.en(min(ax.L, u + 12))
            h = math.hypot(c - a, d - b)
            sq = (-(d - b) / h, (c - a) / h)
            e, k = ax.en(u)
            w = 16.0 * round_off(
                u
            )  # the mapped line has few points on its curves: round them, but not at the bridges and ends
            if w:
                (a, b), (c, d) = ax.en(u - w), ax.en(u + w)
                e, k = (a + 2 * e + c) / 4, (b + 2 * k + d) / 4
            t = profile(tab)(u)
            pts.append(list(fr.ll(e + sq[0] * t, k + sq[1] * t)))
        _T[rid] = {"points": pts if rid == 112 else pts[::-1]}
    return profile(list(zip(us, fr.axis(_T[112]["points"]).cum)))


CS = _south()  # station of route 12 -> station of route 112
PARTNER = {112: 113, 13: 14, 45: 46, 37: 38, 27: 30, 28: 29, 35: 36, 44: 40, 41: 39, 51: 52, 49: 50, 33: 34, 31: 32, 47: 48, 43: 42, 53: 55, 56: 54, 145: 146}  # fmt: skip
VALLEY = {13, 45, 37, 27, 28, 43, 145}
LIFT = {
    True: 0.36,  # the sim's streets are up to 0.26 m above the LiDAR; at 0.17 the slab broke up (2026-12-28)
    False: 0.40,
}  # rail top above the smoothed ground (Valley Line, others)
CROSS_LIFT = 0.10
BED = {True: 0.04, False: 0.16}  # bed top below the rail top
CROSS_BED = 0.02
CHUNK = 500.0

# (s, rail elevation) along a primary route; None = the level the ground gives there.  Applies between the first and last point.
CONTROL = {
    112: [[(CS(s), y) for s, y in c] for c in (
        [(0, 691.7), (33, 691.35), (156, 690.2), (164, 689.85), (176, 689.8), (215, None)],
        [(1720, None), (1771.3, 683.48)],
        [(2324.3, 684.01), (2370, None)],
        [(2490, None), (2640, 683.6), (2720, 682.85), (2755, 682.75), (2783, 682.6), (2905, 680.95), (3000, 680.2), (3060, 679.65), (3115, 677.75), (3135, 677.6), (3366, 670.35), (3484, 667.75), (3520, 668.0), (3560, 669.1), (3600, 670.9), (3640, 672.8), (3680, 674.9), (3720, 676.7), (3760, 677.9), (3792, 678.15), (3808, 678.15), (3840, 678.7), (3880, 679.0), (3965, 679.65), (4211, 672.2), (4404, 670.4), (4631, 675.75), (4675.7, 675.97)],
    )],  # fmt: skip
    13: [
        [(270, None), (340.4, 690.73)], [(804.1, 691.25), (868, 689.3), (884, 688.95), (930, None)],
        [(2120, None), (2165.4, 679.08)], [(4288.7, 673.56), (4335, None)], [(9030, None), (9054, 670.2), (9066, 670.45), (9078, 670.15), (9100, None)],
        [(10370, None), (10424.5, 665.84)], [(10482.7, 665.88), (10484, 665.93), (10488, 666.02), (10491, 666.06), (10499, 666.09), (10550, None)], [(14100, None), (14144.0, 668.93)],
    ],  # fmt: skip
    45: [[(855, None), (886, 664.3)]],
    145: [[(855, None), (886, 664.3), (981, 661.4), (1074, 656.0), (1110, 655.0)]],
    37: [
        [(0, 673.06), (45, None)],
        [(4430, None), (4480, 640.3), (4700, 628.7), (4760, None)],
        [(4900, None), (4940, 621.92), (5152, 621.92)],
    ],
    27: [[(0, 680.42), (45, None)], [(1080, None), (1119, 694.07), (1130, 694.14)]],
    28: [[(0, 693.86), (11, 693.57), (55, None)]],
    35: [[(0, 651.0), (30, None)], [(2690, None), (2818, None)]],
    44: [[(0, 654.0), (90, 657.7), (108, None)], [(655, None), (698, 660.37), (742, 660.37), (770, None)], [(1735, None), (1779, 661.37), (1790, 661.38)]],  # fmt: skip
    41: [[(0, 661.38), (45, None)], [(2685, None), (2700, 664.3), (2728, 663.9)]],
    51: [[(0, 660.4), (25, None)], [(1535, None), (1555, 667.6)]],
    49: [[(0, 663.0), (45, None)]],
    33: [[(0, 663.4), (150, 667.4), (170, None)], [(1425, None), (1455, 672.27)]],
    31: [[(2835, None), (2865, 672.11), (2871, 672.13)]],
    47: [[(2890, None), (2911, 660.8)]],
    43: [[(0, 633.6), (43, 631.84)]],
    53: [[(0, 638.28), (10, 638.28)]],
    56: [[(0, 638.28), (16, 638.28)]],
}


# where the bridge models' tracks are off the mapped lines (measured on the models): (s along the primary, metres to the left), by route
OFFSET = {
    13: [
        (240, 0),
        (340, -2.17),
        (806, -2.38),
        (906, 0),
        (4240, -0.13),
        (4340, 0),
        (10376, 0),
        (10426, -0.33),
        (10484, -0.57),
        (10534, 0),
    ],
    14: [
        (240, 0),
        (340, -2.17),
        (806, -2.28),
        (906, 0),
        (4240, 0.12),
        (4340, 0),
        (10376, 0),
        (10426, 0.3),
        (10484, 0.45),
        (10534, 0),
    ],
}


def _nudge():
    """Bend the mapped lines over to the bridge models' tracks at the ends of the ground sections."""
    fr = Frame(*_T[13]["points"][0])
    ax = fr.axis(_T[13]["points"])
    for rid, tab in OFFSET.items():
        own = fr.axis(_T[rid]["points"])
        off, sg = profile(tab), 1 if rid == 13 else -1
        us = sorted({*own.cum, *(own.L * i / round(own.L / 10) for i in range(round(own.L / 10) + 1))})  # fmt: skip
        out = []
        for u in us:
            s = (
                u if rid == 13 else own.L - u
            )  # both are 14,145 m long; good to a few metres
            t = off(s)
            if t or min(abs(u - c) for c in own.cum) < 1e-6:
                out.append(list(fr.ll(*own.en(u, sg * t))))
        _T[rid] = {**_T[rid], "points": out}


_nudge()


def smooth(v, k=4):
    for _ in range(2):
        v = [
            sum(v[max(0, i - k) : i + k + 1]) / len(v[max(0, i - k) : i + k + 1])
            for i in range(len(v))
        ]
    return v


def near(ax, e, n):
    """(s, t) of the nearest point of an Axis (clamped to its ends)."""
    best = None
    for i, (a, b) in enumerate(zip(ax.p[:-1], ax.p[1:])):
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1e-9
        u = min(ln, max(0.0, ((e - a[0]) * dx + (n - a[1]) * dy) / ln))
        px, py = a[0] + dx * u / ln, a[1] + dy * u / ln
        d = math.hypot(e - px, n - py)
        if best is None or d < best[0]:
            t = ((n - a[1]) * dx - (e - a[0]) * dy) / ln
            best = (d, ax.cum[i] + u, t)
    return best[1], best[2]


# bridge models over the track (C123; Z372, Z369, Z370): (s0, s1, contact wire, messenger wire above the rail); no poles under them, and
# the wires come down to pass
OVERHEAD = {
    112: [(CS(22), CS(147), 5.5, 5.75), (CS(4205), CS(4410), 4.6, 4.75)],
    44: [(1092.0, 1208.0, 5.5, 5.75)],
    35: [
        (150.0, 186.0, 4.25, 4.45),
        (604.0, 613.0, 5.2, 5.4),
        (2098.0, 2164.0, 5.5, 5.75),
        (2442.0, 2509.0, 5.5, 5.75),
    ],
}


class Line:
    """A primary route in a site frame: axis, partner axis, rail level Y(s) in metres above `datum`, ground, crossings."""

    def __init__(self, rid, fr, datum):
        self.rid, self.fr, self.datum = rid, fr, datum
        self.valley = rid in VALLEY
        self.ax = fr.axis(_T[rid]["points"])
        self.px = fr.axis(_T[PARTNER[rid]]["points"])
        if rid in (
            13,
            112,
        ):  # 14 km east-west: a site frame's scale would shift the stations by up to 4 m between sites
            self.ax.cum = Frame(53.53, -113.48).axis(_T[rid]["points"]).cum
            self.ax.L = self.ax.cum[-1]
        g = _G["ground"][str(rid)]
        self.ground = profile([(s, y - datum) for s, y in g])
        v = [y - datum for _, y in g]
        if (
            self.valley
        ):  # surveyed while the line was being built: drop the holes and heaps
            v = [sorted(v[max(0, i - 5) : i + 6])[len(v[max(0, i - 5) : i + 6]) // 2] for i in range(len(v))]  # fmt: skip
        lev = profile(list(zip([s for s, _ in g], smooth(v))))
        self.cross = [c for c in _G["crossings"].get(str(rid), [])]
        lift = LIFT[self.valley]

        def auto(s):
            d = min([max(a - s, s - b, 0.0) for a, b, _ in self.cross] or [99.0])
            return lev(s) + CROSS_LIFT + (lift - CROSS_LIFT) * min(1.0, d / 15.0)

        self.ctl = [
            [(s, auto(s) if y is None else y - datum) for s, y in c]
            for c in CONTROL.get(rid, [])
        ]
        self.auto = auto

    def Y(self, s):
        for c in self.ctl:
            if c[0][0] <= s <= c[-1][0]:
                return profile(c)(s)
        return self.auto(s)

    def gap(self, s):
        """Distance from the primary to the partner track, on the left."""
        return near(self.px, *self.ax.en(s))[1]

    def crossing(self, s):
        return any(a <= s <= b for a, b, _ in self.cross)

    def stations(self, s0, s1, step=10.0):
        """Every `step` metres, halved on tight curves, plus the edges of the crossings."""
        k = max(1, round((s1 - s0) / step))
        ss = [s0 + (s1 - s0) * i / k for i in range(k + 1)]
        out = set(ss)
        for a, b in zip(ss, ss[1:]):
            h = abs((self.ax.heading(b) - self.ax.heading(a) + 180) % 360 - 180)
            if h > 3:
                n = 4 if h > 8 else 2
                out |= {a + (b - a) * i / n for i in range(1, n)}
        for a, b, _ in self.cross:
            for e in (a, b):
                if s0 + 0.5 < e < s1 - 0.5:
                    out = {x for x in out if abs(x - e) > 0.8 or x in (s0, s1)} | {e}
        return sorted(out)


class Track:
    """One track of a Line; `ps(u)` is the primary's s.  The other track is always on the left."""

    def __init__(self, ln, partner):
        self.ln, self.partner = ln, partner
        self.ax = ln.px if partner else ln.ax
        self.other = ln.ax if partner else ln.px

    def stations(self, s0, s1, step=10.0):
        """[(u, primary s, inner gap)] between two primary stations."""
        out = []
        for s in self.ln.stations(s0, s1, step):
            if self.partner:
                e, n, de, dn = self.ln.ax.at(s)
                u = near(self.ax, *self.ln.ax.en(s, self.ln.gap(s)))[0]
            else:
                u = s
            out.append((u, s, abs(near(self.other, *self.ax.en(u))[1])))
        if self.partner:
            out.reverse()
        return [x for i, x in enumerate(out) if i == 0 or x[0] - out[i - 1][0] > 0.05]


def loft(m, ax, us, prof, sws, caps=True):
    """Sweep an open cross-section along an axis: prof(k) = [(t, y), ...] at us[k], sws = swatch per segment (None = left out)."""
    P = [[ax.p3(u, t, y) for t, y in prof(k)] for k, u in enumerate(us)]
    n = len(P[0])
    for a, b in zip(P, P[1:]):
        q = a + b
        c = tuple(sum(p[i] for p in q) / len(q) for i in range(3))
        for j in range(n - 1):
            if sws[j] is not None:
                m.poly([a[j], b[j], b[j + 1], a[j + 1]], sws[j], c)
    if caps:
        for r, o in ((P[0], P[1]), (P[-1], P[-2])):
            c = tuple(sum(p[i] for p in o) / n for i in range(3))
            m.poly(r, next(s for s in sws if s is not None), c)


def flat(m, pts, sw):
    """One upward face."""
    c = tuple(
        sum(p[i] for p in pts) / len(pts) - (1.0 if i == 1 else 0) for i in range(3)
    )
    m.poly(pts, sw, c)


def bed_prof(valley, crossing, yr, gap, ground):
    """Cross-section of one track's bed, outer (right) to inner (left) side; the beds of a close pair meet midway."""
    shared = gap <= 6.2
    bot = min(yr - 1.6, ground - 0.8)
    if valley or crossing:
        y = yr - (CROSS_BED if crossing else BED[valley])
        w = 1.9 if valley else 2.4
        i = gap / 2 if shared else w
        return [(-w, bot), (-w, y), (-w, y), (i, y), (i, y), (i, bot)]
    y = yr - BED[False]
    i = gap / 2 if shared else 1.7
    j, dy = (i, 0.0) if shared else (2.7, 0.45)
    return [(-2.7, bot), (-2.7, y - 0.45), (-1.7, y), (i, y), (j, y - dy), (j, bot)]


def lay(lod, ln, s0, s1, bed=True):
    """Both tracks between two stations: lod = [full, middle, far] meshes."""
    for partner in (False, True):
        tr = Track(ln, partner)
        st = tr.stations(s0, s1)
        # split where the bed changes between open track and crossing panels
        runs, cur = [], [st[0]]
        for a, b in zip(st, st[1:]):
            x = ln.crossing((a[1] + b[1]) / 2)
            if len(cur) > 1 and x != kind:
                runs.append((kind, cur))
                cur = [a]
            kind = x
            cur.append(b)
        runs.append((kind, cur))
        if bed:
            top = CONC if ln.valley else BALLAST
            for x, r in runs:
                sw = (CONCD if ln.valley else CONC) if x else top

                def prof(k):
                    u, s, g = r[k]
                    return bed_prof(ln.valley, x, ln.Y(s), g, ln.ground(s))

                us = [q[0] for q in r]
                loft(lod[0], tr.ax, us, prof, [sw] * 5)
                loft(lod[1], tr.ax, us, prof, [None, sw, sw, sw, None], caps=False)
            far = st[::3] if (len(st) - 1) % 3 == 0 else st[::3] + [st[-1]]
            for a, b in zip(far, far[1:]):
                pa, pb = (bed_prof(ln.valley, False, ln.Y(q[1]), q[2], 0) for q in (a, b))  # fmt: skip
                flat(lod[2], [tr.ax.p3(a[0], *pa[1]), tr.ax.p3(b[0], *pb[1]), tr.ax.p3(b[0], *pb[4]), tr.ax.p3(a[0], *pa[4])], top)  # fmt: skip
        us = [q[0] for q in st]
        for r in (-0.75, 0.75):

            def rail(k):
                y = ln.Y(st[k][1])
                d = 0.2 if not ln.valley else 0.1
                return [(r - 0.035, y - d), (r - 0.035, y), (r + 0.035, y), (r + 0.035, y - d)]  # fmt: skip

            loft(lod[0], tr.ax, us, rail, [RAILSTEEL] * 3, caps=False)
            loft(lod[1], tr.ax, us, rail, [None, RAILSTEEL, None], caps=False)
        # ties on the ballast, joints in the slab
        ps = profile([(q[0], q[1]) for q in st])
        yb = profile(
            [(q[0], ln.Y(q[1])) for q in st]
        )  # as the bed: straight between stations
        gp = profile([(q[0], q[2]) for q in st])
        step, half = (4.0, 0.04) if ln.valley else (0.7, 0.13)
        for i in range(int((us[-1] - us[0]) / step)):
            u = us[0] + (i + 0.5) * step
            s = ps(u)
            if ln.crossing(s):
                continue
            if ln.valley:
                ta, tb = -1.9, min(1.9, gp(u) / 2 if gp(u) <= 6.2 else 1.9)
                y = lambda v: yb(v) - BED[True] + 0.012
            else:
                ta, tb = -1.25, 1.25
                y = lambda v: yb(v) - BED[False] + 0.035
            sw = DGREY if ln.valley else CONCD
            flat(lod[0], [tr.ax.p3(u - half, ta, y(u - half)), tr.ax.p3(u + half, ta, y(u + half)), tr.ax.p3(u + half, tb, y(u + half)), tr.ax.p3(u - half, tb, y(u - half))], sw)  # fmt: skip


def catenary(lod, ln, s0, s1, step=42.0, skip=()):
    """Poles between the tracks where there is room, otherwise one outside each track; contact and messenger wire over each track."""
    k = max(1, round((s1 - s0) / step))
    rows = []
    for i in range(k + 1):
        s = s0 + (s1 - s0) * i / k
        if i in (
            0,
            k,
        ):  # neighbouring sections share their end station: the pole stands just inside this one
            s = min(max(s, s0 + 0.01), s1 - 0.01)
        p = s
        for a, b, _ in ln.cross:
            if a - 1 < p < b + 1:
                p = b + 1.5 if b + 1.5 < s1 else a - 1.5
        g = ln.gap(s)
        y = ln.Y(p)
        rows.append((s, g))
        if i == k or any(
            a <= p <= b for a, b in [*skip, *[z[:2] for z in OVERHEAD.get(ln.rid, [])]]
        ):
            continue
        base = min(ln.ground(p), y) - 0.5
        lone = ((g / 2, (0.0, g)),) if 4.0 <= g <= 9 else ((-2.9, (0.0,)), (g + 2.9, (g,)))  # fmt: skip
        for t, arms in lone:
            for L in lod[:2]:
                beam(L, ln.ax.p3(p, t, base), ln.ax.p3(p, t, y + 7.6), 0.26, 0.26, GREY)
            for a in arms:
                beam(lod[0], ln.ax.p3(p, t, y + 6.9), ln.ax.p3(p, a, y + 6.7), 0.1, 0.1, GREY)  # fmt: skip
                beam(lod[0], ln.ax.p3(p, t, y + 5.8), ln.ax.p3(p, a, y + 5.6), 0.07, 0.07, GREY)  # fmt: skip
    for (a, ga), (b, gb) in zip(rows, rows[1:]):
        n = 2 if abs((ln.ax.heading(b) - ln.ax.heading(a) + 180) % 360 - 180) < 4 else 4
        for j in range(n):
            p, q = a + (b - a) * j / n, a + (b - a) * (j + 1) / n
            for t0, t1 in ((0.0, 0.0), (ln.gap(p), ln.gap(q))):
                sag = lambda v: 6.7 - 0.7 * (1 - abs(2 * (v - a) / (b - a) - 1))
                for k, h in enumerate((lambda v: 5.5, sag)):  # contact wire, messenger
                    y0, y1 = (min([h(v)] + [z[2 + k] + 0.03 * max(z[0] - v, v - z[1], 0.0) for z in OVERHEAD.get(ln.rid, [])]) for v in (p, q))  # fmt: skip
                    beam(lod[0], ln.ax.p3(p, t0, ln.Y(p) + y0), ln.ax.p3(q, t1, ln.Y(q) + y1), 0.03, 0.03, LAMP)  # fmt: skip


def lodset():
    return [BMesh(), BMesh(), BMesh()]


def part(name, lod):
    """(name, mesh, lower LODs, LOD 0's minSize) for gen_bridges."""
    floor = [min_size_for(len(x.pos)) for x in lod]
    assert len(lod[2].pos) < 1000, (name, len(lod[2].pos))
    assert len(lod[0].pos) < 60000, (name, len(lod[0].pos))
    return (name, lod[0], [(floor[1], lod[1]), (0, lod[2])], max(floor[0], floor[1]))


def centre(rid, s0, s1):
    ax = Frame(53.53, -113.48).axis(_T[rid]["points"])
    return Frame(53.53, -113.48).ll(*ax.en((s0 + s1) / 2))


# K sections: title and [(primary route, s0, s1)]; the ends are the bridge models, the trenches (U sites) and the stops
SECTIONS = {
    "K190": ("Capital Line track north of Clareview", [(35, 2748.0, 2818.0)]),
    "K191": ("Capital Line track Belvedere - Clareview", [(35, 694.0, 2748.0)]),
    "K192": ("Capital Line track Coliseum - Belvedere", [(35, 8.0, 694.0), (44, 106.0, 699.0), (44, 741.0, 1779.0)]),  # fmt: skip
    "K193": ("Capital Line track Coliseum - Stadium", [(41, 1.0, 1384.0)]),
    "K194": ("Capital Line track Stadium - 95 Street", [(41, 1384.0, 2700.0)]),
    "K195": ("Capital Line track at Health Sciences", [(51, 1349.0, 1425.0)]),
    "K196": ("Capital Line track McKernan - Health Sciences", [(51, 567.0, 1349.0)]),
    "K197": ("Capital Line track South Campus - McKernan", [(49, 1214.0, 1638.0), (51, 18.0, 567.0)]),  # fmt: skip
    "K198": ("Capital Line track Southgate - South Campus", [(33, 222.0, 1168.0), (49, 44.0, 1214.0)]),  # fmt: skip
    "K199": ("Capital Line track Whitemud - Southgate", [(33, 1168.0, 1455.0)]),
    "K200": ("Capital Line track Century Park - Whitemud", [(31, 89.0, 2861.0)]),
    "K201": ("Capital Line track south of Century Park", [(31, 0.0, 89.0), (112, CS(4631), CS(4675.7)), (112, CS(3484), CS(3965))]),  # fmt: skip
    "K202": ("Capital Line track Blackmud Creek - Twin Brooks", [(112, CS(2844), CS(3366))]),
    "K203": ("Capital Line track Twin Brooks - Anthony Henday Drive", [(112, CS(2324.3), CS(2844))]),
    "K204": ("Capital Line track Anthony Henday Drive - Heritage Valley North", [(112, 0.0, CS(1771.3))]),  # fmt: skip
    "K205": ("Valley Line track 102 Street - Churchill", [(45, 0.0, 368.0)]),
    "K206": ("Valley Line track Churchill - Quarters", [(45, 368.0, 807.0)]),
    "K207": ("Valley Line track Quarters - 96 Street", [(45, 807.0, 885.0)]),
    "K209": ("Valley Line track Muttart - Strathearn", [(37, 3379.0, 4941.0)]),
    "K210": ("Valley Line track Strathearn - Holyrood", [(37, 2572.0, 3379.0)]),
    "K211": ("Valley Line track Holyrood - Bonnie Doon", [(37, 1613.0, 2572.0)]),
    "K212": ("Valley Line track Bonnie Doon - Avonmore", [(37, 494.0, 1613.0)]),
    "K213": ("Valley Line track Avonmore - Davies", [(37, 0.5, 494.0)]),
    "K214": ("Valley Line track Davies - Whitemud", [(27, 0.5, 1119.0)]),
    "K215": ("Valley Line track Whitemud - Millbourne", [(28, 11.0, 1155.0)]),
    "K216": ("Valley Line track Millbourne - Grey Nuns", [(28, 1155.0, 2558.0)]),
    "K217": ("Valley Line track Grey Nuns - Mill Woods", [(28, 2558.0, 3300.0)]),
    "K218": ("Valley Line track south of Mill Woods", [(28, 3300.0, 3376.0)]),
    "K223": ("Valley Line West track Lewis Farms - Anthony Henday Drive", [(13, 0.5, 340.4)]),
    "K224": ("Valley Line West track Anthony Henday Drive - Aldergrove", [(13, 804.1, 1333.0)]),
    "K225": ("Valley Line West track Aldergrove - 87 Avenue guideway", [(13, 1333.0, 2165.4)]),
    "K226": ("Valley Line West track 87 Avenue guideway - Meadowlark", [(13, 4288.7, 5078.0)]),
    "K227": ("Valley Line West track Meadowlark - Glenwood", [(13, 5078.0, 6277.0)]),
    "K228": ("Valley Line West track Glenwood - Jasper Place", [(13, 6277.0, 7197.0)]),
    "K229": ("Valley Line West track Jasper Place - 149 Street", [(13, 7197.0, 7996.0)]),
    "K230": ("Valley Line West track 149 Street - 142 Street", [(13, 7996.0, 9095.0)]),
    "K231": ("Valley Line West track 142 Street - Glenora", [(13, 9095.0, 10119.0)]),
    "K232": ("Valley Line West track Glenora - Groat Road", [(13, 10119.0, 10424.5)]),
    "K233": ("Valley Line West track Groat Road - 124 Street", [(13, 10482.7, 11063.0)]),
    "K234": ("Valley Line West track 124 Street - 120 Street", [(13, 11063.0, 11675.0)]),
    "K235": ("Valley Line West track 120 Street - 116 Street", [(13, 11675.0, 12163.0)]),
    "K236": ("Valley Line West track 116 Street - 112 Street", [(13, 12163.0, 12591.0)]),
    "K237": ("Valley Line West track 112 Street - NorQuest", [(13, 12591.0, 13283.0)]),
    "K238": ("Valley Line West track NorQuest - Alex Decoteau", [(13, 13283.0, 13703.0)]),
    "K239": ("Valley Line West track Alex Decoteau - 102 Street", [(13, 13703.0, 14144.0)]),
    "K219": ("Metro Line track MacEwan - Kingsway", [(47, 1508.0, 2700.0)]),
    "K220": ("Metro Line track Kingsway - NAIT, to the CYXD boundary", [(47, 345.0, 1508.0)]),  # fmt: skip
}


# ground levelled under the track where it runs through a slope the 2018 survey has uncut: (route, s0, s1)
GRADED = {
    "K209": [(37, 4480.0, 4700.0)],
    "K201": [(112, CS(3484), CS(3790)), (112, CS(3810), CS(3965))],
    "K202": [(112, CS(2844), CS(3113)), (112, CS(3137), CS(3366))],
    "K203": [(112, CS(2490), CS(2731)), (112, CS(2757), CS(2844))],
}


def track_site(code):
    title, runs = SECTIONS[code]
    rid, a, b = max(runs, key=lambda r: r[2] - r[1])
    lat0, lon0 = centre(rid, a, b)
    fr = Frame(lat0, lon0)
    datum = round(
        dict(map(tuple, _G["ground"][str(rid)]))[_G["ground"][str(rid)][0][0]]
    )
    parts = []
    axis = None
    for rid, s0, s1 in runs:
        ln = Line(rid, fr, datum)
        axis = axis or ln.ax
        stops = [(p[1] - 1, p[2] + 1) for v in _G["platforms"].values() for p in v if p[0] == rid and p[3] > 0 and p[4] < 11.5]  # fmt: skip
        k = max(1, math.ceil((s1 - s0) / CHUNK - 0.1))
        for i in range(k):
            a, b = s0 + (s1 - s0) * i / k, s0 + (s1 - s0) * (i + 1) / k
            lod = lodset()
            lay(lod, ln, a, b)
            catenary(lod, ln, a, b, skip=stops if not ln.valley else ())
            parts.append(part("br_%s_track_%d" % (code.lower(), len(parts) + 1), lod))
    extra = []
    for rid, s0, s1 in GRADED.get(code, []):
        ln = Line(rid, fr, datum)
        extra += cut(
            ln,
            code,
            "graded slope",
            s0,
            s1,
            -3.5,
            lambda s: ln.gap(s) + 3.5,
            step=20.0 if rid == 37 else 10.0,
        )
    return dict(code=code, title=title, lat0=lat0, lon0=lon0, alt=float(datum), parts=parts, frame=fr, axis=axis, terrain_extra=extra)  # fmt: skip


# ------------------------------------------------------------------------------------------------ trenches and tunnel mouths


def wall(m, ax, us, t, y0, y1, th, sw, coping=None):
    """Trench wall with its inner face at t(u); it stands outwards, `th` (signed) thick."""
    f = [(_f(t)(u), _f(y0)(u), _f(y1)(u)) for u in us]
    loft(m, ax, us, lambda k: [(f[k][0], f[k][1]), (f[k][0], f[k][2]), (f[k][0] + th, f[k][2]), (f[k][0] + th, f[k][1])], [sw] * 3)  # fmt: skip
    if coping is not None:
        o = math.copysign(0.08, th)
        loft(m, ax, us, lambda k: [(f[k][0] - o, f[k][2] + 0.01), (f[k][0] - o, f[k][2] + 0.16), (f[k][0] + th + o, f[k][2] + 0.16), (f[k][0] + th + o, f[k][2] + 0.01)], [coping] * 3)  # fmt: skip


def _f(v):
    return v if callable(v) else (lambda s: v)


def grid(s0, s1, step=6.0):
    k = max(1, math.ceil(abs(s1 - s0) / step))
    return [s0 + (s1 - s0) * i / k for i in range(k + 1)]


def floor_slab(m, ln, s0, s1, R, L, sw, drop=None, step=10.0):
    """Trench floor from wall to wall under the rails, both tracks."""
    d = BED[ln.valley] if drop is None else drop
    us = ln.stations(s0, s1, step)  # as the rails and ties
    loft(m, ln.ax, us, lambda k: [(_f(R)(us[k]), ln.Y(us[k]) - d - 0.5), (_f(R)(us[k]), ln.Y(us[k]) - d), (_f(L)(us[k]), ln.Y(us[k]) - d), (_f(L)(us[k]), ln.Y(us[k]) - d - 0.5)], [sw] * 3)  # fmt: skip


def cut(ln, code, title, s0, s1, R, L, step=10.0, under=0.55, grow=0.2):
    """Flatten polygons that lower the terrain under a trench floor, in steps (terrain_extra tuples)."""
    out = []
    for a, b in zip(grid(s0, s1, step), grid(s0, s1, step)[1:]):
        ring = [ln.ax.en(s, t) for s, t in ((a, _f(R)(a) - grow), (b, _f(R)(b) - grow), (b, _f(L)(b) + grow), (a, _f(L)(a) + grow))]  # fmt: skip
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ring, ring[1:] + ring[:1]))
        if area < 0:
            ring.reverse()
        y = min(ln.Y(max(min(s, ln.ax.L), 0)) for s in (a, b)) - under + ln.datum
        out.append(("flatten", "%s %s cut" % (code, title), round(y, 2), [ln.fr.ll(*p) for p in ring]))  # fmt: skip
    return out


def mouth(
    m, ax, s, d, R, L, floor, top, sw, clear=5.4, lid=6.0, lid_sw=None, deep=3.5, th=0.5
):
    """Tunnel mouth at station s going in along d (+1/-1): head wall over the opening, side walls, a dark panel and a lid."""
    head = min(floor + clear, top - 0.5)
    a, b = sorted((s, s + d * 0.6))
    ribbon(m, ax, a, b, R - th, L + th, head, top + 0.35, sw)
    a, b = sorted((s + d * 0.02, s + d * deep))
    for t0, t1 in ((R - th, R), (L, L + th)):
        ribbon(m, ax, a, b, t0, t1, floor - 0.6, head - 0.01, sw)
    ribbon(m, ax, a, b, R, L, floor - 0.6, floor - 0.03, DGREY)
    a, b = sorted((s + d * (deep - 0.1), s + d * deep))
    ribbon(m, ax, a, b, R, L, floor - 0.02, head, BLACKST)
    a, b = sorted((s + d * 0.6, s + d * lid))
    ribbon(m, ax, a, b, R - th, L + th, head + 0.02, top + 0.12, lid_sw if lid_sw is not None else sw)  # fmt: skip


def pipe_rail(m, ax, s0, s1, t, y, sw=None, h=1.1):
    railing(m, ax, s0, s1, t, y, h=h, post_step=2.5, sw_post=RAILSTEEL if sw is None else sw, rails=3, post_w=0.07, step=8.0)  # fmt: skip


def lamina(m, pts, sw):
    """A thin face seen from both sides."""
    a = _unit(_cross(tuple(pts[1][i] - pts[0][i] for i in range(3)), tuple(pts[2][i] - pts[0][i] for i in range(3))))  # fmt: skip
    c = tuple(sum(p[i] for p in pts) / len(pts) for i in range(3))
    for g in (1, -1):
        o = tuple(a[i] * g * 0.006 for i in range(3))
        m.poly([tuple(p[i] + o[i] for i in range(3)) for p in pts], sw, tuple(c[i] - a[i] * g for i in range(3)))  # fmt: skip


# ------------------------------------------------------------------------------------------------ stops


def platform(lod, ln, s0, s1, t0, t1, edges, canopy=0.45):
    """Platform with tactile strips on the track `edges` (t values), ramps at the ends and a plain canopy over its middle."""
    h = 0.30 if ln.valley else 0.95
    y = lambda s: ln.Y(s) + h
    us = grid(s0, s1, 12.0)
    for L in lod[:2]:
        loft(L, ln.ax, us, lambda k: [(t0, y(us[k]) - h - 1.2), (t0, y(us[k])), (t1, y(us[k])), (t1, y(us[k]) - h - 1.2)], [CONCD, CONC, CONCD])  # fmt: skip
    for a, b in ((us[0], us[-1]),):
        flat(lod[2], [ln.ax.p3(a, t0, y(a)), ln.ax.p3(b, t0, y(b)), ln.ax.p3(b, t1, y(b)), ln.ax.p3(a, t1, y(a))], CONC)  # fmt: skip
    for e in edges:
        g = 1 if e == t0 else -1
        a, b = sorted((e + g * 0.05, e + g * 0.55))
        for p, q in zip(us, us[1:]):
            flat(lod[0], [ln.ax.p3(p, a, y(p) + 0.015), ln.ax.p3(q, a, y(q) + 0.015), ln.ax.p3(q, b, y(q) + 0.015), ln.ax.p3(p, b, y(p) + 0.015)], YELLOW)  # fmt: skip
    if not canopy:
        return
    mid, half = (s0 + s1) / 2, (s1 - s0) * canopy / 2
    lo, hi = (t0 + 0.3, t1 - 0.3)
    spine = (t0 + t1) / 2 if len(edges) == 2 else (t1 - 0.5 if edges[0] == t0 else t0 + 0.5)  # fmt: skip
    cs = grid(mid - half, mid + half, 8.0)
    for L in lod[:2]:
        loft(L, ln.ax, cs, lambda k: [(lo, y(cs[k]) + 3.1), (lo, y(cs[k]) + 3.35), (hi, y(cs[k]) + 3.35), (hi, y(cs[k]) + 3.1), (lo, y(cs[k]) + 3.1)], [DGREY, GREY, DGREY, CONCD])  # fmt: skip
    a, b = cs[0], cs[-1]
    flat(lod[2], [ln.ax.p3(a, lo, y(a) + 3.35), ln.ax.p3(b, lo, y(b) + 3.35), ln.ax.p3(b, hi, y(b) + 3.35), ln.ax.p3(a, hi, y(a) + 3.35)], GREY)  # fmt: skip
    for p, q in zip(cs, cs[1:]):
        beam(lod[0], ln.ax.p3(p + 0.3, spine, y(p)), ln.ax.p3(p + 0.3, spine, y(p) + 3.1), 0.2, 0.2, DGREY)  # fmt: skip
        lamina(lod[0], [ln.ax.p3(p + 0.9, spine, y(p) + 0.2), ln.ax.p3(q - 0.9, spine, y(q) + 0.2), ln.ax.p3(q - 0.9, spine, y(q) + 2.3), ln.ax.p3(p + 0.9, spine, y(p) + 2.3)], GLASSLT)  # fmt: skip


STOPS = {
    "P137": "Clareview stop", "P138": "Belvedere stop", "P140": "Stadium stop", "P141": "Health Sciences/Jubilee stop",
    "P142": "McKernan/Belgravia stop", "P143": "South Campus/Fort Edmonton Park stop", "P144": "Southgate stop",
    "P145": "Century Park stop", "P146": "Kingsway/Royal Alex stop", "P149": "102 Street stop", "P150": "Churchill stop",
    "P151": "Quarters stop", "P153": "Strathearn stop", "P154": "Holyrood stop", "P155": "Bonnie Doon stop", "P156": "Avonmore stop",
    "P161": "Lewis Farms stop", "P162": "Aldergrove/Belmead stop", "P165": "Meadowlark stop", "P166": "Glenwood/Sherwood stop",
    "P167": "Jasper Place stop", "P168": "Stony Plain Road/149 Street stop", "P169": "Grovenor/142 Street stop", "P170": "Glenora stop",
    "P171": "124 Street stop", "P172": "Brewery/120 Street stop", "P173": "The Yards/116 Street stop", "P174": "MacEwan Arts/112 Street stop",
    "P175": "NorQuest stop", "P176": "Alex Decoteau stop",
    "P177": "Twin Brooks station", "P178": "Heritage Valley North station",
    "P158": "Millbourne/Woodvale stop", "P159": "Grey Nuns stop", "P160": "Mill Woods stop",
}  # fmt: skip


def stop_platforms(lod, ln, key):
    for rid, s0, s1, t0, t1 in _G["platforms"][key]:
        assert rid == ln.rid
        gaps = [ln.gap(s) for s in grid(s0, s1, 10.0)]
        lo, hi = min(gaps), max(gaps)
        if t1 < 0:
            t1, edges = -1.5, "R"
        elif t0 > hi:
            t0, edges = hi + 1.5, "L"
        else:  # an island fills the space between its tracks (the mapped rings have few corners)
            t0, t1, edges = 1.55, lo - 1.55, "I"
        assert t1 - t0 > 1.5, (key, t0, t1, lo, hi)
        platform(
            lod, ln, s0, s1, t0, t1, {"R": (t1,), "L": (t0,), "I": (t0, t1)}[edges]
        )


def stop_site(code):
    rid, a, b = _G["platforms"][code][0][:3]
    lat0, lon0 = centre(rid, a, b)
    fr = Frame(lat0, lon0)
    datum = round(_G["ground"][str(rid)][int(a // 5)][1])
    ln = Line(rid, fr, datum)
    lod = lodset()
    stop_platforms(lod, ln, code)
    extra = []
    if (
        ln.valley and max(ln.Y(s) - ln.ground(s) for s in grid(a, b)) < 0.8
    ):  # at street level the sim's ground comes up through the slab between the platforms: lower it (P155, P159, P161; 2026-12-29)
        extra = cut(ln, code, "slab", a, b, -1.6, lambda s: ln.gap(s) + 1.6, grow=0.0)
    return dict(code=code, title=STOPS[code], lat0=lat0, lon0=lon0, alt=float(datum), parts=[part("br_%s_stop" % code.lower(), lod)], frame=fr, axis=ln.ax, terrain_extra=extra)  # fmt: skip


def portal(code, title, runs, build, box=None):
    """A trench site.  runs = [(primary route, s0, s1, R, L)] with R/L the inner wall faces; build(lod, lines) adds the rest."""
    rid, a, b = runs[0][:3]
    lat0, lon0 = centre(rid, a, b)
    fr = Frame(lat0, lon0)
    datum = round(_G["ground"][str(rid)][int(max(a, 0) // 5)][1])
    lod, lines, extra = lodset(), [], []
    for rid, s0, s1, R, L in runs:
        ln = Line(rid, fr, datum)
        lines.append(ln)
        for m in lod:
            floor_slab(m, ln, s0, s1, R, L, CONC if ln.valley else BALLAST, step=40.0 if m is lod[2] and s1 - s0 > 225 else 10.0)  # fmt: skip
        lay(lod, ln, s0, s1, bed=False)
        extra += cut(ln, code, title, s0, s1, R, L)
    build(lod, lines, extra)
    return dict(code=code, title=title, lat0=lat0, lon0=lon0, alt=float(datum), parts=[part("br_%s_portal" % code.lower(), lod)], frame=fr, axis=lines[0].ax, terrain_extra=extra)  # fmt: skip
