"""Shared builder for the Groat Road decks (R304, G347, G117, Z125, T133, G119, and parts of G116).

These decks carry more than an interchange.py deck can draw (paths behind barriers, medians, track slabs, a crossfall), so each is a
cross-section swept along its axis.  A section is a list of bands from right to left: [t0, (t1, h, swatch), (t2, h, swatch), ...], where a
band runs from the offset before it to its own, h metres above the deck level y(s); offsets may be functions of s.  Neighbouring bands
share an edge and never overlap, so no two faces lie in one plane.

  line(fr, core, before, after)   the axis: the measured deck line, carried on parallel to the approach ways
  Deck(...)                       axis with skew (k metres along per metre to the left) and crossfall (rise per metre to the left)
    .sweep / .lead / .slab / .girders / .abutment / .rail / .paint / .dashes / .lamp / .wall_pier / .bent
"""

import math

from bridgelib import *
from deck_marks import _band
from interchange import SkewAxis
from lidar_pil import Grid

REF = ROOT / "docs/edmonton-bridges/reference"


def _t(v, s):
    return v(s) if callable(v) else v


def way(folder, *ids):
    """Consecutive ways as one node list; a negative id is a way drawn against its node order."""
    out = []
    for w in ids:
        p = find_way(folder, abs(w))
        p = p[::-1] if w < 0 else p
        out += p[1:] if out else p
    return out


def line(fr, core, before=None, after=None):
    """(axis, station of the first core point).  core: the measured deck line; before / after: approach node lists, both in the
    direction of the axis, shifted sideways to meet the ends of the core."""
    C = [fr.en(*p) for p in core]
    pre, post = [], []
    if before:
        B = [fr.en(*p) for p in before]
        de, dn = C[0][0] - B[-1][0], C[0][1] - B[-1][1]
        pre = [(e + de, n + dn) for e, n in B[:-1]]
    if after:
        A = [fr.en(*p) for p in after]
        de, dn = C[-1][0] - A[0][0], C[-1][1] - A[0][1]
        post = [(e + de, n + dn) for e, n in A[1:]]
    return Axis(pre + C + post), Axis(pre + C[:1]).L if pre else 0.0


class Shift(Axis):
    """A line that wanders `f(s)` metres to the left of another axis."""

    def __init__(self, base, f):
        self.p, self.cum, self.L, self.base, self.f = base.p, base.cum, base.L, base, f

    def en(self, s, t=0.0):
        return self.base.en(s, t + self.f(s))

    def p3(self, s, t, y):
        return self.base.p3(s, t + self.f(s), y)


class Deck:
    def __init__(self, m, fr, ax, folder, datum, y, s0, s1, k=0.0, fall=0.0, k1=None):
        """y(s): deck level above datum on the axis; s0, s1: abutment stations on the axis; k1: skew at s1 where it differs."""
        self.m, self.fr, self.datum, self.s0, self.s1 = m, fr, datum, s0, s1
        self.grid = Grid(REF / folder / "elevation/dtm-2018-1m.tif")
        self.square = ax
        k1 = k if k1 is None else k1

        def kk(s):
            return k + (k1 - k) * max(0.0, min(1.0, (s - s0) / (s1 - s0)))

        def lift(s, t):
            return y(s + kk(s) * t) - y(s) + fall * t

        self.ax = SkewAxis(ax, lambda s, t: kk(s) * t, lift)
        self.y = y

    def ground(self, s, t):
        """2018 bare earth above the datum (None outside the clip)."""
        v = self.grid.at(*self.fr.ll(*self.ax.en(s, t)))
        return None if v != v else v - self.datum

    def top(self, s, t):
        return self.ax.p3(s, t, self.y(s))[1]

    def _rows(self, s0, s1, step):
        return self.ax.stations(s0, s1, step)

    def sweep(self, bands, s0, s1, slab, step=6.0):
        """The deck surface from s0 to s1.  Beyond the abutments the sides go down into the ground as wing walls."""
        m, P, y = self.m, self.ax.p3, self.y
        ss = [s for s in self._rows(s0, s1, step)[1:-1]]
        for v in (self.s0, self.s1):  # a break exactly at each abutment
            if s0 + 1e-3 < v < s1 - 1e-3:
                ss = [s for s in ss if abs(s - v) > 1e-3] + [v]
        ss = [s0] + sorted(ss) + [s1]
        lo, body = bands[0], bands[1:]
        for a, b in zip(ss[:-1], ss[1:]):
            q = (a + b) / 2
            under = P(q, (_t(lo, q) + _t(body[-1][0], q)) / 2, y(q) - 20.0)
            t0, h0 = lo, None
            for t1, h, sw in body:
                m.poly(
                    [
                        P(a, _t(t0, a), y(a) + h),
                        P(b, _t(t0, b), y(b) + h),
                        P(b, _t(t1, b), y(b) + h),
                        P(a, _t(t1, a), y(a) + h),
                    ],
                    sw,
                    under,
                )
                if h0 is not None and abs(h - h0) > 1e-6:
                    self._riser(a, b, t0, h0, h, CONC)
                t0, h0 = t1, h
            on = self.s0 - 1e-6 <= a and b <= self.s1 + 1e-6
            for t, h, sg in ((lo, body[0][1], -1), (body[-1][0], body[-1][1], 1)):
                if on:
                    ba = bb = -slab
                else:
                    ba, bb = (
                        min(
                            -0.4,
                            (self.ground(s, _t(t, s) + sg) or y(s)) - self.top(s, _t(t, s)) - 0.5,
                        )
                        for s in (a, b)
                    )  # fmt: skip
                self._side(a, b, t, sg, h, ba, bb)
        for s, sg in ((s0, -1), (s1, 1)):  # ends of the raised bands
            t0 = lo
            for t1, h, _sw in body:
                if h > 0.03:
                    u, v = _t(t0, s), _t(t1, s)
                    m.poly(
                        [P(s, u, y(s) - 0.1), P(s, v, y(s) - 0.1), P(s, v, y(s) + h), P(s, u, y(s) + h)],
                        CONC,
                        P(s - sg, (u + v) / 2, y(s)),
                    )  # fmt: skip
                t0 = t1

    def _riser(self, a, b, t, h0, h1, sw):
        """The step between two bands, facing the lower one."""
        P, y = self.ax.p3, self.y
        q = (a + b) / 2
        c = P(q, _t(t, q) + (0.5 if h1 > h0 else -0.5), y(q) + (h0 + h1) / 2)
        self.m.poly(
            [
                P(a, _t(t, a), y(a) + h0),
                P(b, _t(t, b), y(b) + h0),
                P(b, _t(t, b), y(b) + h1),
                P(a, _t(t, a), y(a) + h1),
            ],
            sw,
            c,
        )

    def _side(self, a, b, t, sg, h, ba, bb):
        P, y = self.ax.p3, self.y
        q = (a + b) / 2
        self.m.poly(
            [
                P(a, _t(t, a), y(a) + ba),
                P(b, _t(t, b), y(b) + bb),
                P(b, _t(t, b), y(b) + h),
                P(a, _t(t, a), y(a) + h),
            ],
            CONC,
            P(q, _t(t, q) - sg, y(q)),
        )

    def lead(self, bands, s0, s1, sink=2.5, fade=12.0, step=4.0):
        """The road beyond the sweep, from s0 (at the deck) to s1 (further out, either way): it settles onto the 2018 ground, has
        grass slopes where it stands above it, and sinks out of sight over its last `fade` metres.
        """
        m, n = self.m, max(2, int(abs(s1 - s0) / step))
        lo, body = bands[0], bands[1:]
        rows = []
        mid = (_t(lo, s0) + _t(body[-1][0], s0)) / 2
        across = [_t(lo, s0) + 1.0, mid, _t(body[-1][0], s0) - 1.0]
        for i in range(n + 1):
            s = s0 + (s1 - s0) * i / n
            d, rest = abs(s - s0), abs(s1 - s)
            # from the deck level at s0 to the highest ground across the road 16 m out, so no ground shows through it
            up = [g - self.top(s, t) for t in across if (g := self.ground(s, t)) is not None]  # fmt: skip
            yv = self.y(s) + (max(up) + 0.05 if up else 0.0) * min(1.0, d / 16.0)
            yv -= sink * max(0.0, 1 - rest / fade)
            rows.append((s, yv))
        for (a, ya), (b, yb) in zip(rows[:-1], rows[1:]):
            q = (a + b) / 2
            P = self.ax.p3
            under = P(q, mid, (ya + yb) / 2 - 20.0)
            t0, h0 = lo, None
            for t1, h, sw in body:
                m.poly(
                    [P(a, _t(t0, a), ya + h), P(b, _t(t0, b), yb + h), P(b, _t(t1, b), yb + h), P(a, _t(t1, a), ya + h)],
                    sw,
                    under,
                )  # fmt: skip
                if h0 is not None and abs(h - h0) > 1e-6:
                    c = P(
                        q, _t(t0, q) + (0.5 if h > h0 else -0.5), (ya + yb + h + h0) / 2
                    )
                    m.poly(
                        [P(a, _t(t0, a), ya + h0), P(b, _t(t0, b), yb + h0), P(b, _t(t0, b), yb + h), P(a, _t(t0, a), ya + h)],
                        CONC,
                        c,
                    )  # fmt: skip
                t0, h0 = t1, h
            for t, h, sg in ((lo, body[0][1], -1), (body[-1][0], body[-1][1], 1)):
                foot = []
                for s, yv in ((a, ya), (b, yb)):
                    e = P(s, _t(t, s), yv + h)
                    g = self.ground(s, _t(t, s) + 3.0 * sg)
                    f = max(0.4, e[1] - (e[1] if g is None else g) + 0.4)
                    foot.append((e, P(s, _t(t, s) + sg * 2.0 * f, 0.0), e[1] - f))
                (ea, fa, za), (eb, fb, zb) = foot
                m.poly([ea, eb, (fb[0], zb, fb[2]), (fa[0], za, fa[2])], GRASS, under)

    def slab(self, t0, t1, slab, sw=CONCD, step=6.0):
        """Underside of the deck between the abutments."""
        P, y = self.ax.p3, self.y
        ss = self._rows(self.s0, self.s1, step)
        for a, b in zip(ss[:-1], ss[1:]):
            self.m.poly(
                [
                    P(a, _t(t0, a), y(a) - slab),
                    P(b, _t(t0, b), y(b) - slab),
                    P(b, _t(t1, b), y(b) - slab),
                    P(a, _t(t1, a), y(a) - slab),
                ],
                sw,
                P((a + b) / 2, 0.0, y(a) + 20.0),
            )

    def girders(self, ts, depth, slab, sw, s0=None, s1=None, web=0.1, flange=0.4, brace=8.0, step=4.0):  # fmt: skip
        """Girder lines at offsets ts, depth(s) below the slab; `web`, `flange` = half widths (web = flange: a solid beam)."""
        m, P, y = self.m, self.ax.p3, self.y
        s0, s1 = self.s0 if s0 is None else s0, self.s1 if s1 is None else s1
        dep = depth if callable(depth) else (lambda s: depth)
        ss = self._rows(s0, s1, step)
        for t in ts:
            for a, b in zip(ss[:-1], ss[1:]):
                c = P((a + b) / 2, t, y((a + b) / 2) - slab - 0.3)
                la, lb = y(a) - slab - dep(a), y(b) - slab - dep(b)
                for sg in (-1, 1):
                    u = t + sg * web
                    m.poly([P(a, u, la), P(b, u, lb), P(b, u, y(b) - slab), P(a, u, y(a) - slab)], sw, c)  # fmt: skip
                if flange > web:
                    F = [(la, lb), (la + 0.1, lb + 0.1)]
                    for (za, zb), up in ((F[0], 1), (F[1], -1)):
                        m.poly(
                            [P(a, t - flange, za), P(b, t - flange, zb), P(b, t + flange, zb), P(a, t + flange, za)],
                            sw,
                            P((a + b) / 2, t, (za + zb) / 2 + up),
                        )  # fmt: skip
                    for sg in (-1, 1):
                        u = t + sg * flange
                        m.poly([P(a, u, la), P(b, u, lb), P(b, u, lb + 0.1), P(a, u, la + 0.1)], sw, c)  # fmt: skip
                else:
                    m.poly([P(a, t - web, la), P(b, t - web, lb), P(b, t + web, lb), P(a, t + web, la)], sw, c)  # fmt: skip
        n = max(1, round((s1 - s0) / brace))
        for i in range(n + 1):
            s = s0 + (s1 - s0) * i / n
            z = y(s) - slab - dep(s) * 0.5
            beam(m, P(s, ts[0], z), P(s, ts[-1], z), dep(s) * 0.5, 0.12, sw)

    def abutment(self, end, t0, t1, slab, depth=1.8, inset=0.0):
        """Concrete abutment behind station s0 (end 0) or s1 (end 1), `depth` metres long, down into the ground."""
        s = self.s1 if end else self.s0
        a, b = (s, s + depth) if end else (s - depth, s)
        g = [self.ground(q, t) for q in (a, b) for t in (t0, (t0 + t1) / 2, t1)]
        base = min([v for v in g if v is not None] + [self.y(s) - 3.0]) - 1.0
        m, P, y = self.m, self.ax.p3, self.y
        t0, t1 = t0 + inset, t1 - inset
        plan = [(a, t0), (b, t0), (b, t1), (a, t1)]
        top = [P(q, t, y(q) - slab - 0.01) for q, t in plan]
        c = tuple(sum(p[i] for p in top) / 4 for i in range(3))
        c = (c[0], (c[1] + base) / 2, c[2])
        for i in range(4):
            u, v = top[i], top[(i + 1) % 4]
            m.poly([(u[0], base, u[2]), (v[0], base, v[2]), v, u], CONCD, c)
        m.poly(top, CONCD, c)

    def rail(self, t, h0, h, s0, s1, sw=RAILSTEEL, rails=3, post=3.0, step=12.0):
        ax = Shift(self.ax, t) if callable(t) else self.ax
        railing(self.m, ax, s0, s1, 0.0 if callable(t) else t, lambda s: self.y(s) + h0, h=h,
                post_step=post, sw_post=sw, rails=rails, step=step, post_w=0.12)  # fmt: skip

    def paint(self, t, sw, s0, s1, w=0.08):
        n = max(1, int((s1 - s0) / 8.0))
        ax = Shift(self.ax, t) if callable(t) else self.ax
        t = 0.0 if callable(t) else t
        _band(self.m, ax, self.y, s0, s1, t - w, t + w, 0.02, sw, n=n)

    def dashes(self, t, s0, s1, on=3.0, every=9.0):
        s = s0 + 1.0
        while s + on < s1:
            _band(self.m, self.ax, self.y, s, s + on, t - 0.07, t + 0.07, 0.02, WHITE)
            s += every

    def lamp(self, s, t, side, h0=0.0, h=10.0, arm=2.4):
        """side: +1 the arm reaches left, -1 right."""
        e, y, n = self.ax.p3(s, t, self.y(s) + h0)
        e2, n2 = self.ax.en(s, t + side)
        lamp(self.m, e, n, y, h, arm, e2 - e, n2 - n)

    def wall_pier(self, s, t0, t1, slab, depth, half_top, half_base, sw=PIERBEIGE, foot=None, nose=0.8, collar=0.0):  # fmt: skip
        """Solid wall from the girders to the ground (or `foot` above the datum), thicker at the base, with pointed ends."""
        ys = min(self.top(s, t) for t in (t0, t1)) - slab - depth
        g = [self.ground(s, t) for t in (t0, (t0 + t1) / 2, t1)]
        yb = min(v for v in g if v is not None) - 1.0 if foot is None else foot
        c, hw = (t0 + t1) / 2, (t1 - t0) / 2
        frustum(
            self.m,
            nose_plan(self.ax, s, c, half_base, hw, nose),
            nose_plan(self.ax, s, c, half_top, hw, nose),
            yb,
            ys,
            sw,
        )
        if collar:
            prism(
                self.m,
                nose_plan(self.ax, s, c, half_base + 0.45, hw + 0.45, nose),
                yb - 0.2,
                collar,
                sw,
            )

    def bent(self, s, cols, r, slab, depth, cap=(0.6, 1.0), over=1.0, sw=CONC):
        """Round columns under a cap beam; cap = (half width, height)."""
        ys = min(self.top(s, t) for t in (cols[0], cols[-1])) - slab - depth
        for t in cols:
            e, n = self.ax.en(s, t)
            g = self.ground(s, t)
            cyl(self.m, e, n, r, r, (ys - 6.0 if g is None else g) - 0.8, ys - cap[1] + 0.02, sw, n=12)  # fmt: skip
        c, hw = (cols[0] + cols[-1]) / 2, (cols[-1] - cols[0]) / 2 + over
        prism(self.m, nose_plan(self.ax, s, c, cap[0], hw, 0.0, (False, False)), ys - cap[1], ys, CONCD)  # fmt: skip


def result(cfg, m, fr, **kw):
    return dict(
        code=cfg.CODE,
        title=cfg.TITLE,
        lat0=fr.lat0,
        lon0=fr.lon0,
        alt=cfg.DATUM,
        parts=[(cfg.MODEL, m)],
        frame=fr,
        views=[("a", 205.0, 25.0), ("b", 120.0, 14.0), ("c", 20.0, 55.0)],
        **kw,
    )
