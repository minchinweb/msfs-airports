"""Shared builder for the plain buildings (B263 to B271, B277 to B280): walls from a plan, flat or gabled roofs, rows of windows.

Coordinates are metres east and north of the site's origin, turned by `rot` degrees counter-clockwise when the building is not square to
the compass.  y = 0 is the 2018 LiDAR ground under the building.  Walls go BASE m down so no gap shows on uneven ground.
"""

import math

from bridgelib import *

BASE = -1.5


class Low:
    def __init__(self, rot=0.0, origin=(0.0, 0.0)):
        self.m = BMesh()
        a = math.radians(rot)
        self.c, self.s, self.o = math.cos(a), math.sin(a), origin

    def xz(self, u, v):
        return (
            self.o[0] + u * self.c - v * self.s,
            self.o[1] + u * self.s + v * self.c,
        )

    @staticmethod
    def ccw(pts):
        a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
        return list(pts) if a > 0 else list(pts)[::-1]

    def wall(self, a, b, y0, y1, sw, off=0.0, ya=None):
        """Quad on the wall a -> b (building on the left), `off` m proud.  ya: (top at a, top at b) for a sloping top."""
        L = math.dist(a, b)
        n = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L)
        p, q = (self.xz(k[0] + n[0] * off, k[1] + n[1] * off) for k in (a, b))
        c = self.xz((a[0] + b[0]) / 2 - n[0], (a[1] + b[1]) / 2 - n[1])
        ta, tb = ya or (y1, y1)
        self.m.poly(
            [(p[0], y0, p[1]), (q[0], y0, q[1]), (q[0], tb, q[1]), (p[0], ta, p[1])],
            sw,
            (c[0], (y0 + y1) / 2, c[1]),
        )

    def top(self, pts, y, sw):
        P = [self.xz(*p) for p in pts]
        for t in triangulate(P):
            self.m.poly(
                [(P[i][0], y, P[i][1]) for i in t], sw, (P[t[0]][0], y - 1, P[t[0]][1])
            )

    def block(self, pts, y1, sw, roof=LROOF, y0=BASE, trim=None, trim_h=0.4):
        """Flat-roofed block; `trim` is a band round the top of the wall."""
        pts = self.ccw(pts)
        for a, b in zip(pts, pts[1:] + pts[:1]):
            self.wall(a, b, y0, y1, sw)
            if trim is not None:
                self.wall(a, b, y1 - trim_h, y1 + 0.05, trim, 0.08)
        self.top(pts, y1, roof)
        return pts

    def box(self, u0, u1, v0, v1, y1, sw, roof=LROOF, y0=BASE, **k):
        return self.block(
            [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], y1, sw, roof, y0, **k
        )

    def post(self, u0, u1, v0, v1, y0, y1, sw):
        prism(
            self.m,
            [self.xz(*p) for p in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))],
            y0,
            y1,
            sw,
        )

    def windows(
        self, a, b, y0, y1, w, pitch, sw=GLASS, off=0.06, end=1.0, trim=None, lit=0
    ):
        """Row of openings along a -> b (building on the left).  lit: every lit-th one glows at night."""
        L = math.dist(a, b)
        n = int((L - 2 * end - w) / pitch) + 1
        if L < w + 2 * end or n < 1:
            return
        d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        s0 = (L - (n - 1) * pitch - w) / 2
        for i in range(n):
            s = s0 + i * pitch
            p, q = (a[0] + d[0] * s, a[1] + d[1] * s), (
                a[0] + d[0] * (s + w),
                a[1] + d[1] * (s + w),
            )
            if trim is not None:
                e = 0.3
                p2, q2 = (p[0] - d[0] * e, p[1] - d[1] * e), (
                    q[0] + d[0] * e,
                    q[1] + d[1] * e,
                )
                self.wall(p2, q2, y0 - e, y1 + e, trim, off)
            self.m.mat = "glow" if lit and i % lit == 0 else None
            self.wall(p, q, y0, y1, sw, off + (0.05 if trim is not None else 0))
            self.m.mat = None

    def fins(self, a, b, y0, y1, pitch, depth, w, sw, end=0.4):
        L = math.dist(a, b)
        d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        n = (d[1], -d[0])
        k = max(1, round((L - 2 * end) / pitch))
        for i in range(k + 1):
            s = end + (L - 2 * end) * i / k
            P = lambda x, t: self.xz(
                a[0] + d[0] * (s + x) + n[0] * t, a[1] + d[1] * (s + x) + n[1] * t
            )
            prism(
                self.m,
                [P(-w / 2, -0.1), P(w / 2, -0.1), P(w / 2, depth), P(-w / 2, depth)],
                y0,
                y1,
                sw,
            )

    def gable(
        self,
        u0,
        u1,
        v0,
        v1,
        eave,
        ridge,
        wall,
        roof,
        along="v",
        at=None,
        over=0.4,
        trim=WHITE,
        y0=BASE,
    ):
        """Gabled block with its ridge along u or v at `at` (default: the middle), roof edge `over` m out, trim on the rake."""
        R = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        for a, b in zip(R, R[1:] + R[:1]):
            self.wall(a, b, y0, eave, wall)
        P = (lambda t, s: (t, s)) if along == "v" else (lambda t, s: (s, t))
        t0, t1, s0, s1 = (u0, u1, v0, v1) if along == "v" else (v0, v1, u0, u1)
        r = (t0 + t1) / 2 if at is None else at
        p3 = lambda t, s, y: (self.xz(*P(t, s))[0], y, self.xz(*P(t, s))[1])
        c = p3(r, (s0 + s1) / 2, eave - 3)
        for s in (s0, s1):
            self.m.poly([p3(t0, s, eave), p3(t1, s, eave), p3(r, s, ridge)], wall, c)
        for te in (t0, t1):
            k = (ridge - eave) / abs(r - te)
            to = te + math.copysign(over, te - r)
            ye = eave - k * over
            h = 0.12  # roof thickness, clear of the wall tops
            A, B_, C, D = (
                p3(to, s0 - over, ye + h),
                p3(to, s1 + over, ye + h),
                p3(r, s1 + over, ridge + h),
                p3(r, s0 - over, ridge + h),
            )
            self.m.poly([A, B_, C, D], roof, c)
            dn = lambda p, q=0.3: (p[0], p[1] - q, p[2])
            self.m.poly([dn(A), dn(B_), dn(C), dn(D)], trim, (c[0], ridge + 9, c[2]))
            self.m.poly([dn(A), dn(B_), B_, A], trim, c)
            for x, y in ((A, D), (B_, C)):
                self.m.poly([dn(x), dn(y), y, x], trim, c)

    def pyramid(self, u, v, r, y0, y1, sw):
        frustum(
            self.m,
            [
                self.xz(u + a * r, v + b * r)
                for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ],
            [
                self.xz(u + a * 0.04, v + b * 0.04)
                for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ],
            y0,
            y1,
            sw,
        )


def site(code, title, lat, lon, alt, parts, w=60.0, **more):
    """The dict gen_bridges wants for a building."""
    return dict(
        code=code,
        title=title,
        lat0=lat,
        lon0=lon,
        alt=alt,
        parts=parts,
        frame=Frame(lat, lon),
        axis=Axis([(-w / 2, 0.0), (w / 2, 0.0)]),
        preview=dict(water=False),
        **more
    )
