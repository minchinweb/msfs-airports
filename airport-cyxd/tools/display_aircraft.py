"""Alberta Aviation Museum frontage on Kingsway: Bomarc missile, Norseman CF-HPY on its green pylon, the stone memorial with three
flagpoles, and the CF-101B Voodoo on its blue pole.  Imported by hangars.py (place()).

Positions are the OSM `historic=aircraft` / `historic=monument` nodes (checked against the Street View photos in
docs/cyxd/hangar14-photos/).  Order from the north: museum sign, Bomarc, Norseman, memorial, Voodoo.  Kingsway runs bearing ~126 here, with
the displays on its NE side; the aircraft face across the road (bearing ~216).

Each model is built in (east, up, north) metres around its own origin (pole / pedestal base) and mirrored once at the end (see hangars.py).
Aircraft are drawn in a local frame (x = starboard, y = up, z = nose) and posed with Pose (yaw to bearing, then pitch, then bank).
"""

import math

from gen_buildings import *  # noqa: F401,F403

ROAD_BEARING = 126.0
FACE = 216.0  # the displays look across Kingsway, to the SW


# vector helpers -----------------------------------------------------------------------------
def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def mul(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def norm(a):
    l = math.sqrt(sum(x * x for x in a)) or 1.0
    return (a[0] / l, a[1] / l, a[2] / l)


def mid(pts):
    return tuple(sum(p[i] for p in pts) / len(pts) for i in range(3))


class Pose:
    """Local (x starboard, y up, z nose) -> world (east, up, north): pitch about x, bank about the nose axis, yaw to `bearing`."""

    def __init__(self, bearing=0.0, pitch=0.0, bank=0.0, pivot=(0.0, 0.0, 0.0)):
        self.b, self.p, self.k, self.o = (
            math.radians(bearing),
            math.radians(pitch),
            math.radians(bank),
            pivot,
        )

    def vec(self, v):
        x, y, z = v
        y, z = y * math.cos(self.p) + z * math.sin(self.p), z * math.cos(
            self.p
        ) - y * math.sin(self.p)
        x, y = x * math.cos(self.k) + y * math.sin(self.k), y * math.cos(
            self.k
        ) - x * math.sin(self.k)
        return (
            x * math.cos(self.b) + z * math.sin(self.b),
            y,
            -x * math.sin(self.b) + z * math.cos(self.b),
        )

    def pt(self, p):
        return add(self.vec(p), self.o)


ID = Pose()


# solids -------------------------------------------------------------------------------------
def prism3(m, T, a, b, sw_top, sw_bot=None, sw_side=None):
    """Convex prism between corner loops `a` (bottom) and `b` (top), given in local coordinates (same corner order)."""
    A, B = [T.pt(p) for p in a], [T.pt(p) for p in b]
    c = mid(A + B)
    m.poly(B, sw_top, c)
    m.poly(A, sw_bot if sw_bot is not None else sw_top, c)
    n = len(A)
    for i in range(n):
        j = (i + 1) % n
        m.poly([A[i], A[j], B[j], B[i]], sw_side if sw_side is not None else sw_top, c)


def slab(m, T, pts_xz, y0, y1, sw_top, sw_bot=None, sw_side=None):
    prism3(
        m,
        T,
        [(x, y0, z) for x, z in pts_xz],
        [(x, y1, z) for x, z in pts_xz],
        sw_top,
        sw_bot,
        sw_side,
    )


def fin(m, T, pts_zy, x0, x1, sw):
    prism3(m, T, [(x0, y, z) for z, y in pts_zy], [(x1, y, z) for z, y in pts_zy], sw)


def tbox(m, T, x0, x1, y0, y1, z0, z1, sw):
    slab(m, T, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y0, y1, sw)


def loft(m, T, stations, top, bottom=None, n=14, caps=True):
    """Closed body through elliptical rings (z, cx, cy, rx, ry); ring vertex 0 is the top."""
    bottom = top if bottom is None else bottom
    rings = [
        [
            (
                cx + rx * math.sin(2 * math.pi * i / n),
                cy + ry * math.cos(2 * math.pi * i / n),
                z,
            )
            for i in range(n)
        ]
        for z, cx, cy, rx, ry in stations
    ]
    cens = [(cx, cy, z) for z, cx, cy, rx, ry in stations]
    for k in range(len(rings) - 1):
        c = T.pt(mid([cens[k], cens[k + 1]]))
        for i in range(n):
            j = (i + 1) % n
            sw = top if math.cos((i + 0.5) * 2 * math.pi / n) > -0.2 else bottom
            m.poly(
                [
                    T.pt(rings[k][i]),
                    T.pt(rings[k][j]),
                    T.pt(rings[k + 1][j]),
                    T.pt(rings[k + 1][i]),
                ],
                sw,
                c,
            )
    if caps:
        for ring, cen, other in (
            (rings[0], cens[0], cens[1]),
            (rings[-1], cens[-1], cens[-2]),
        ):
            m.poly([T.pt(p) for p in ring], bottom, T.pt(other))


def rod3(m, T, p0, p1, w, sw):
    """Square strut of side w from p0 to p1 (local coordinates)."""
    d = norm(sub(p1, p0))
    a = norm(cross(d, (0, 1, 0))) if abs(d[1]) < 0.95 else (1.0, 0.0, 0.0)
    b = cross(d, a)
    corners = [
        add(mul(a, sx * w / 2), mul(b, sy * w / 2))
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    r0 = [T.pt(add(p0, c)) for c in corners]
    r1 = [T.pt(add(p1, c)) for c in corners]
    c = T.pt(mid([p0, p1]))
    for i in range(4):
        j = (i + 1) % 4
        m.poly([r0[i], r0[j], r1[j], r1[i]], sw, c)
    m.poly(r0, sw, c)
    m.poly(r1, sw, c)


def tube(m, pts, r, sw, side, n=8):
    """Round tube along the polyline `pts` (world coordinates); `side` is the horizontal normal of the plane the path lies in."""
    rings = []
    for i, p in enumerate(pts):
        t = norm(sub(pts[min(i + 1, len(pts) - 1)], pts[max(i - 1, 0)]))
        v = cross(t, side)
        rings.append(
            [
                add(
                    p,
                    add(
                        mul(side, r * math.cos(2 * math.pi * k / n)),
                        mul(v, r * math.sin(2 * math.pi * k / n)),
                    ),
                )
                for k in range(n)
            ]
        )
    for i in range(len(pts) - 1):
        c = mid([pts[i], pts[i + 1]])
        for k in range(n):
            j = (k + 1) % n
            m.poly([rings[i][k], rings[i][j], rings[i + 1][j], rings[i + 1][k]], sw, c)
    m.poly(rings[0], sw, pts[1])
    m.poly(rings[-1], sw, pts[-2])


def revolve(m, profile, sw, cx, cz, n=12, sws=None):
    """Body of revolution about the vertical axis through (cx, cz); profile = [(y, r), ...] from the bottom up.  sws = optional colour per segment."""
    rings = [
        [
            (
                cx + r * math.sin(2 * math.pi * i / n),
                y,
                cz + r * math.cos(2 * math.pi * i / n),
            )
            for i in range(n)
        ]
        for y, r in profile
    ]
    for k in range(len(rings) - 1):
        c = (cx, (profile[k][0] + profile[k + 1][0]) / 2, cz)
        for i in range(n):
            j = (i + 1) % n
            m.poly(
                [rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]],
                sws[k] if sws else sw,
                c,
            )
    m.poly(rings[0], sws[0] if sws else sw, (cx, profile[1][0], cz))
    m.poly(rings[-1], sws[-1] if sws else sw, (cx, profile[-2][0], cz))


def disc(m, c, n, r, sw, k=20):
    """Flat disc at world point c facing along n."""
    n = norm(n)
    a = norm(cross(n, (0, 1, 0))) if abs(n[1]) < 0.95 else (1.0, 0.0, 0.0)
    b = cross(n, a)
    m.poly(
        [
            add(
                c,
                add(
                    mul(a, r * math.cos(2 * math.pi * i / k)),
                    mul(b, r * math.sin(2 * math.pi * i / k)),
                ),
            )
            for i in range(k)
        ],
        sw,
        sub(c, n),
    )


# Right half of the 11-point maple leaf, top tip to stem, in leaf units (1 = the width of the flag's white square), from
# airport-h28/tools/gen_port.py; mirrored for the left.  The stem's centre point is dropped from the outline (it is collinear).
LEAF_R = [
    (0.0, 0.50),
    (0.07, 0.37),
    (0.14, 0.41),
    (0.11, 0.15),
    (0.21, 0.27),
    (0.25, 0.21),
    (0.42, 0.25),
    (0.37, 0.10),
    (0.44, 0.06),
    (0.24, -0.09),
    (0.28, -0.17),
    (0.05, -0.13),
    (0.06, -0.32),
    (0.0, -0.32),
]
LEAF = LEAF_R[:-1] + [(-u, v) for u, v in reversed(LEAF_R[1:-1])]


def ear_clip(pts):
    """Triangulate a simple 2-D polygon (no holes); returns index triples (from airport-h28/tools/gen_port.py).  The leaf is concave, so a
    fan from its centre (the old way) drew triangles outside the outline."""
    area = sum(
        pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts))
    )
    idx = list(range(len(pts)))
    if area < 0:
        idx.reverse()
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    tris = []
    while len(idx) > 3:
        for k in range(len(idx)):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = pts[i0], pts[i1], pts[i2]
            if cr(a, b, c) <= 1e-12:
                continue
            if any(
                cr(a, b, pts[q]) >= 0
                and cr(b, c, pts[q]) >= 0
                and cr(c, a, pts[q]) >= 0
                for q in idx
                if q not in (i0, i1, i2)
            ):
                continue
            tris.append((i0, i1, i2))
            idx.pop(k)
            break
        else:
            raise ValueError("polygon could not be triangulated")
    tris.append(tuple(idx))
    return tris


LEAF_TRIS = ear_clip(LEAF)


def leaf_at(m, at, sw, back):
    """Maple leaf from a 2-D placement function at(x, y) (leaf units, centred on the white square) -> world point."""
    pts = [at(x, y - 0.09) for x, y in LEAF]
    for tri in LEAF_TRIS:
        m.poly([pts[i] for i in tri], sw, back)


def leaf_disc(m, c, n, size, sw):
    """Red maple leaf lying flat at world point c, facing along n (size = the white square's width), stem toward world -y where possible."""
    n = norm(n)
    up = (0, 1, 0) if abs(n[1]) < 0.95 else (0, 0, 1)
    a = norm(cross(up, n))
    b = cross(n, a)
    leaf_at(
        m, lambda x, y: add(c, add(mul(a, x * size), mul(b, y * size))), sw, sub(c, n)
    )


def roundel(m, T, c, n, r):
    """Canadian roundel (blue ring, white disc, red maple leaf, as on the Bomarc and the Voodoo in the Street View frames) on a surface at
    local point c with local outward normal n."""
    wn = norm(T.vec(n))
    wc = T.pt(c)
    disc(m, add(wc, mul(wn, 0.03)), wn, r, BLUE)
    disc(m, add(wc, mul(wn, 0.05)), wn, r * 0.62, WHITE)
    leaf_disc(m, add(wc, mul(wn, 0.07)), wn, r * 1.0, RED)


def maple_flag(m, wc, along, up, wn, w, h, off=0.03):
    """Canadian flag (red | white | red in 1:2:1, 2:1 overall, red maple leaf on the white) centred on world point wc, lying in the plane spanned by the
    unit vectors along / up, facing wn.  Drawn one-sided; call it again with the opposite normal for the back.
    """
    at = lambda a, b, e=0.0: add(
        add(add(wc, mul(along, a)), mul(up, b)), mul(wn, off + e)
    )
    back = sub(wc, wn)
    for a0, a1, sw in ((-w / 2, -w / 4, RED), (w / 4, w / 2, RED)):
        m.poly([at(a0, -h / 2), at(a1, -h / 2), at(a1, h / 2), at(a0, h / 2)], sw, back)
    m.poly(
        [
            at(-w / 4, -h / 2, 0.004),
            at(w / 4, -h / 2, 0.004),
            at(w / 4, h / 2, 0.004),
            at(-w / 4, h / 2, 0.004),
        ],
        WHITE,
        back,
    )
    leaf_at(
        m, lambda x, y: at(x * h, y * h, 0.008), RED, back
    )  # the white square is h wide


FLAG_ROW = {
    "canada": 0,
    "alberta": 1,
    "rcaf": 2,
    "red_ensign": 3,
}  # rows of tools/assets/flags_sign.png (make_signs.flags)


def tex_flag(m, corners, row, back):
    """Textured flag quad, both faces 0.01 m apart.  corners = world points for the image's top-left (hoist, top), top-right, bottom-right
    and bottom-left; back = a point on the side the first face looks away from."""
    v0, v1 = FLAG_ROW[row] / 4.0, (FLAG_ROW[row] + 1) / 4.0
    uvs = [(0.0, v0), (1.0, v0), (1.0, v1), (0.0, v1)]
    n = norm(cross(sub(corners[1], corners[0]), sub(corners[3], corners[0])))
    if sum(n[i] * (corners[0][i] - back[i]) for i in range(3)) < 0:
        n = mul(n, -1)
    m.poly(
        [add(p, mul(n, 0.005)) for p in corners],
        WHITE,
        sub(corners[0], n),
        tex="flags",
        uvs=uvs,
    )
    m.poly(
        [add(p, mul(n, -0.005)) for p in corners],
        WHITE,
        add(corners[0], n),
        tex="flags",
        uvs=uvs,
    )


def flag(m, T, c, n, w, h):
    """Canadian flag on a vertical surface (the fin): c = local centre, n = local +-x outward normal, nose direction runs along the flag."""
    maple_flag(
        m, T.pt(c), norm(T.vec((0, 0, 1))), norm(T.vec((0, 1, 0))), norm(T.vec(n)), w, h
    )


def wrap_roundel(m, ax, az, wn, y, r, R):
    """Canadian roundel wrapped onto a vertical cylinder of radius R about (ax, az): the blue and white rings are small quads that follow the
    curved skin, each a hair above the last; the red maple leaf is a small flat piece just off the skin.
    """
    th0 = math.atan2(wn[0], wn[2])
    leaf_disc(
        m,
        (ax + (R + 0.03) * math.sin(th0), y, az + (R + 0.03) * math.cos(th0)),
        (math.sin(th0), 0, math.cos(th0)),
        r * 0.95,
        RED,
    )
    for k, (rr, sw) in enumerate(((r, BLUE), (r * 0.62, WHITE))):
        Rk = R + 0.006 * (k + 1)
        P = lambda dx, dy: (
            ax + Rk * math.sin(th0 + dx / R),
            y + dy,
            az + Rk * math.cos(th0 + dx / R),
        )
        n = 16
        rings = [
            [
                P(
                    rr * j / 3 * math.cos(2 * math.pi * i / n),
                    rr * j / 3 * math.sin(2 * math.pi * i / n),
                )
                for i in range(n)
            ]
            for j in (1, 2, 3)
        ]
        c = (ax, y, az)
        for i in range(n):
            q = (i + 1) % n
            m.poly([P(0, 0), rings[0][i], rings[0][q]], sw, c)
            for j in (1, 2):
                m.poly(
                    [rings[j - 1][i], rings[j - 1][q], rings[j][q], rings[j][i]], sw, c
                )


def stripe(m, T, pts, h, sw, side):
    """Cheat line: ribbon of height h through the local points `pts`, lying on a fuselage side (side = +1 starboard, -1 port)."""
    for a, b in zip(pts[:-1], pts[1:]):
        q = [
            T.pt((a[0] + 0.03 * side, a[1] - h / 2, a[2])),
            T.pt((b[0] + 0.03 * side, b[1] - h / 2, b[2])),
            T.pt((b[0] + 0.03 * side, b[1] + h / 2, b[2])),
            T.pt((a[0] + 0.03 * side, a[1] + h / 2, a[2])),
        ]
        m.poly(q, sw, T.pt((0, a[1], a[2])))


def arc_pole(base, f, radius, phi_end, n=14):
    """Path of a C-shaped pole in the vertical plane along horizontal direction f: it leaves the ground at base and sweeps back and up under the belly.  Returns world points."""
    pts = []
    for i in range(n + 1):
        phi = phi_end * i / n
        s = -radius * math.sin(phi)
        pts.append(
            (base[0] + f[0] * s, radius - radius * math.cos(phi), base[2] + f[1] * s)
        )
    return pts


# Voodoo -------------------------------------------------------------------------------------
def voodoo():
    """McDonnell CF-101B Voodoo 101060 on a curved blue pole, nose up and pointing across Kingsway (the Street View photos 73-77, 211150).
    CF-101B: 20.5 m long, 12.1 m span, T-tail; grey with red cheat line, red-white-red flag on the fin, roundels on wings and sides.
    """
    m = Mesh()
    bearing, pitch, H, s0, R = FACE, 28.0, 9.2, 2.2, 4.1
    f = (math.sin(math.radians(bearing)), math.cos(math.radians(bearing)))
    T = Pose(bearing, pitch, 6.0, (-f[0] * s0, H, -f[1] * s0))
    loft(
        m,
        T,
        [
            (10.5, 0, 0.05, 0.03, 0.03),
            (10.1, 0, 0.05, 0.30, 0.28),
            (9.0, 0, 0.05, 0.62, 0.58),
            (7.5, 0, 0.1, 0.95, 0.8),
            (5.5, 0, 0.2, 1.2, 1.0),
            (2.5, 0, 0.1, 1.3, 1.1),
            (-1, 0, 0, 1.35, 1.1),
            (-5, 0, -0.05, 1.3, 1.05),
            (-8, 0, -0.1, 1.15, 0.9),
            (-10, 0, -0.1, 1.0, 0.8),
        ],
        ACGREY,
        GREY,
        n=16,
    )
    loft(
        m,
        T,
        [
            (7.6, 0, 0.95, 0.03, 0.03),
            (7.0, 0, 1.05, 0.4, 0.28),
            (5.5, 0, 1.2, 0.5, 0.42),
            (4.2, 0, 1.2, 0.45, 0.35),
            (3.6, 0, 0.95, 0.03, 0.03),
        ],
        GLASS,
        n=10,
    )
    for sx in (-1, 1):
        loft(
            m,
            T,
            [(-9.9, sx * 0.55, -0.1, 0.5, 0.5), (-10.8, sx * 0.55, -0.1, 0.45, 0.45)],
            DGREY,
            n=10,
        )
        tbox(
            m, T, sx * 1.35 - 0.12, sx * 1.35 + 0.12, -0.5, 0.6, 2.2, 4.6, DGREY
        )  # intake ducts at the wing roots
        slab(
            m,
            T,
            [(sx * 1.1, 1.4), (sx * 6.05, -3.4), (sx * 6.05, -5.1), (sx * 1.1, -4.4)],
            -0.45,
            -0.1,
            ACGREY,
            GREY,
        )
        slab(
            m,
            T,
            [
                (sx * 0.12, -8.6),
                (sx * 2.9, -9.9),
                (sx * 2.9, -10.7),
                (sx * 0.12, -10.6),
            ],
            5.25,
            5.4,
            ACGREY,
            GREY,
        )
        roundel(m, T, (sx * 3.9, -0.1, -3.3), (0, 1, 0), 0.6)
        roundel(m, T, (sx * 3.9, -0.45, -3.3), (0, -1, 0), 0.6)
        roundel(m, T, (sx * 1.38, 0.1, 1.5), (sx, 0, 0), 0.5)
        stripe(
            m,
            T,
            [
                (sx * 1.2, 0.35, 7.5),
                (sx * 1.3, 0.3, 3),
                (sx * 1.35, 0.25, -2),
                (sx * 1.3, 0.2, -6),
                (sx * 1.15, 0.15, -9),
            ],
            0.22,
            RED,
            sx,
        )
        flag(m, T, (sx * 0.12, 3.3, -9.0), (sx, 0, 0), 1.7, 0.85)
    fin(
        m, T, [(-5.2, 0.2), (-9.9, 0.2), (-10.4, 5.3), (-8.7, 5.3)], -0.12, 0.12, ACGREY
    )  # base sunk into the fuselage spine (it used to float 0.1-0.2 m above it)
    tube(m, arc_pole((0.0, 0.0, 0.0), f, R, 2.75), 0.3, BLUE, (-f[1], 0.0, f[0]), n=10)
    # round concrete plaque the pole stands on, with a bronze plate; sunk 0.05 below the ground so no face is coplanar with it
    revolve(m, [(-0.05, 1.9), (0.16, 1.9), (0.16, 0.05)], LROOF, 0, 0, n=24)
    disc(m, (0.0, 0.18, 0.0), (0, 1, 0), 1.3, BRONZE, k=24)
    m.mirror_x()
    return m


# Norseman -----------------------------------------------------------------------------------
def fir_tree(m, x, z, b=0.6, y0=0.35, y1=4.0, legs=True):
    """Green sheet-metal fir round the Norseman: a tall square pyramid of four tiered panels on four short corner legs (Street View 210501,
    211207, 211358: two panels show at once, meeting on a hip, the edges step out at each tier).  Each panel lies in its pyramid face; its
    tier bottoms reach the hips, so the four panels close at the corners there, and pinch in to 45 % at each tier top.
    """
    tiers = [(y0, 1.3), (1.2, 2.2), (2.05, 3.05), (2.9, y1)]
    hip = lambda y: b * (y1 - y) / (y1 - y0)
    for d in ((1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)):
        a = (-d[1], d[0])

        def P(y, t, e):
            h = hip(y) + e
            return (x + d[0] * h + a[0] * t, y, z + d[1] * h + a[1] * t)

        for ya, yb in tiers:
            wa, wb = hip(ya), hip(yb) * 0.45
            prism3(
                m,
                ID,
                [
                    P(ya, -wa, -0.015),
                    P(ya, wa, -0.015),
                    P(yb, wb, -0.015),
                    P(yb, -wb, -0.015),
                ],
                [
                    P(ya, -wa, 0.015),
                    P(ya, wa, 0.015),
                    P(yb, wb, 0.015),
                    P(yb, -wb, 0.015),
                ],
                GREEN,
            )
    if legs:
        for sx in (-1, 1):
            for sz in (-1, 1):
                rod3(
                    m,
                    ID,
                    (x + sx * (b - 0.05), y0 + 0.02, z + sz * (b - 0.05)),
                    (x + sx * (b + 0.1), 0.0, z + sz * (b + 0.1)),
                    0.05,
                    GREEN,
                )


def norseman():
    """Noorduyn Norseman V CF-HPY on floats, on a curved green pylon among green cut-out fir trees: cream-yellow, mint cowl and wingtips,
    green cheat line, silver floats; 9.8 m long, 15.7 m span (Street View photos 210501, 211150-211358).
    """
    m = Mesh()
    bearing, pitch, bank, H, s0, R = FACE, 20.0, 6.0, 5.6, 1.6, 2.3
    f = (math.sin(math.radians(bearing)), math.cos(math.radians(bearing)))
    T = Pose(bearing, pitch, bank, (-f[0] * s0, H, -f[1] * s0))
    loft(
        m,
        T,
        [
            (4.0, 0, 0.05, 0.6, 0.72),
            (2.0, 0, 0.1, 0.66, 0.88),
            (-1.0, 0, 0.12, 0.62, 0.82),
            (-3.4, 0, 0.25, 0.38, 0.6),
            (-5.0, 0, 0.5, 0.08, 0.2),
        ],
        YELLOWR,
        n=12,
    )
    loft(
        m,
        T,
        [
            (5.0, 0, 0.05, 0.1, 0.1),
            (4.9, 0, 0.05, 0.5, 0.5),
            (4.5, 0, 0.05, 0.66, 0.66),
            (4.0, 0, 0.05, 0.66, 0.66),
        ],
        MINT,
        n=12,
    )
    for sx in (-1, 1):
        slab(
            m,
            T,
            [(sx * 0.3, 2.5), (sx * 6.9, 2.5), (sx * 6.9, 0.3), (sx * 0.3, 0.3)],
            1.3,
            1.6,
            YELLOWR,
        )
        slab(
            m,
            T,
            [(sx * 6.9, 2.5), (sx * 7.85, 2.4), (sx * 7.85, 0.4), (sx * 6.9, 0.3)],
            1.3,
            1.6,
            MINT,
        )
        slab(
            m,
            T,
            [(sx * 0.1, -4.0), (sx * 2.4, -4.2), (sx * 2.4, -4.9), (sx * 0.1, -5.0)],
            0.55,
            0.66,
            YELLOWR,
        )
        rod3(m, T, (sx * 0.55, -0.2, 1.7), (sx * 3.7, 1.35, 1.6), 0.1, YELLOWR)
        rod3(m, T, (sx * 0.55, -0.2, 1.0), (sx * 3.7, 1.35, 1.0), 0.08, YELLOWR)
        rod3(m, T, (sx * 0.1, 0.6, -4.3), (sx * 1.6, 0.55, -4.3), 0.06, YELLOWR)
        loft(
            m,
            T,
            [
                (4.4, sx * 1.5, -2.1, 0.04, 0.04),
                (3.8, sx * 1.5, -2.1, 0.36, 0.34),
                (2.0, sx * 1.5, -2.1, 0.5, 0.44),
                (-1.5, sx * 1.5, -2.1, 0.5, 0.44),
                (-3.4, sx * 1.5, -2.1, 0.36, 0.3),
                (-4.1, sx * 1.5, -2.1, 0.04, 0.04),
            ],
            LROOF,
            GREY,
            n=10,
        )  # floats: a little bigger than before
        for zz in (
            1.9,
            1.5,
            -0.6,
            -1.0,
        ):  # float struts: fuselage side to the float deck
            rod3(
                m,
                T,
                (sx * 0.5, -0.5, zz),
                (sx * 1.45, -1.7, 1.7 if zz > 0 else -0.8),
                0.12,
                DGREY,
            )
        rod3(m, T, (sx * 0.5, -0.5, 1.7), (sx * 1.5, -1.7, 1.7), 0.1, DGREY)
        rod3(
            m, T, (sx * 0.1, -0.9, 1.7), (sx * 1.5, -1.7, 1.7), 0.1, DGREY
        )  # spreader under the belly
        rod3(
            m, T, (sx * 0.5, 0.35, 2.0), (sx * 3.6, 1.35, 2.0), 0.12, YELLOWR
        )  # wing struts: cabin side up to the wing underside (front pair + rear pair)
        rod3(m, T, (sx * 0.5, 0.35, 0.5), (sx * 3.6, 1.35, 0.6), 0.12, YELLOWR)
        rod3(
            m, T, (sx * 0.1, 1.0, 1.9), (sx * 1.6, 1.4, 1.9), 0.12, YELLOWR
        )  # cabin-roof braces to the wing root
        rod3(m, T, (sx * 0.1, 1.0, 0.7), (sx * 1.6, 1.4, 0.7), 0.12, YELLOWR)
        stripe(
            m,
            T,
            [
                (sx * 0.66, 0.15, 3.9),
                (sx * 0.66, 0.12, 1),
                (sx * 0.6, 0.2, -2.4),
                (sx * 0.38, 0.35, -3.4),
            ],
            0.16,
            GREEN,
            sx,
        )
    tbox(
        m, T, -0.4, 0.4, 0.6, 1.5, 0.3, 2.5, YELLOWR
    )  # centre section: cabin roof into the wing (the wings used to hover above the fuselage)
    # propeller: spinner, hub and three blades on the cowl face
    loft(
        m,
        T,
        [
            (5.55, 0, 0.05, 0.02, 0.02),
            (5.4, 0, 0.05, 0.16, 0.16),
            (5.1, 0, 0.05, 0.24, 0.24),
            (4.95, 0, 0.05, 0.2, 0.2),
        ],
        MINT,
        n=10,
    )
    for a in (90, 210, 330):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))

        def bp(r, wd, zz):
            return [
                (ca * r - sa * wd, 0.05 + sa * r + ca * wd, zz),
                (ca * r + sa * wd, 0.05 + sa * r - ca * wd, zz),
            ]

        lo = bp(0.15, 0.12, 5.1) + bp(1.55, 0.08, 5.1)[::-1]
        hi = bp(0.15, 0.12, 5.2) + bp(1.55, 0.08, 5.2)[::-1]
        prism3(m, T, lo, hi, DARK)
    fin(
        m, T, [(-3.0, 0.7), (-4.9, 0.4), (-5.0, 2.5), (-4.0, 2.7)], -0.06, 0.06, YELLOWR
    )
    # pylon: C-shaped green strap, base on the ground at the model origin; cut-out fir trees stand in front (the Street View photos)
    arc = arc_pole((0.0, 0.0, 0.0), f, R, 2.9)
    # mount: the strap's top end runs on into a cradle under the fuselage belly between the floats (it used to stop in mid-air)
    end = arc[-1]
    zs = min(
        (z / 10.0 for z in range(-50, 51)),
        key=lambda z: math.hypot(*(T.pt((0, -1.0, z))[i] - end[i] for i in (0, 2))),
    )
    cradle = T.pt((0, -1.0, zs))
    tube(m, arc + [cradle], 0.2, GREEN, (-f[1], 0.0, f[0]), n=8)
    tbox(m, T, -0.45, 0.45, -1.15, -0.7, zs - 1.0, zs + 1.0, GREEN)
    tbox(
        m, ID, -0.9, 0.9, -0.05, 0.25, -0.6, 0.6, LROOF
    )  # concrete footing under the strap
    for x, z in ((-3.6, -2.0), (-2.2, 3.0), (3.2, -3.4), (4.4, 1.0)):
        fir_tree(m, x, z)
    m.mirror_x()
    return m


# Bomarc -------------------------------------------------------------------------------------
def bomarc():
    """CIM-10B Bomarc 60447 standing nose-up on a grey concrete pedestal inside a low blue rail on a brick pad: white, RCAF roundels, red flag
    on the tail fins, grey ramjet pods with copper nozzles.  14.2 m long, 5.5 m span.  The wing plane lies along Kingsway.
    """
    m = Mesh()
    u = (
        math.sin(math.radians(ROAD_BEARING)),
        0.0,
        math.cos(math.radians(ROAD_BEARING)),
    )  # along the road
    v = (
        math.sin(math.radians(FACE)),
        0.0,
        math.cos(math.radians(FACE)),
    )  # across it, toward the road
    W = lambda d, y, e=0.0: (u[0] * d + v[0] * e, y, u[2] * d + v[2] * e)
    m.box(-2.6, 2.6, 0, 0.08, -2.6, 2.6, BRICKD)  # brick pad
    for sx in (-1, 1):
        for sz in (-1, 1):
            m.box(
                sx * 1.5 - 0.05,
                sx * 1.5 + 0.05,
                0,
                0.95,
                sz * 1.5 - 0.05,
                sz * 1.5 + 0.05,
                BLUE,
            )
    for y in (0.5, 0.9):
        m.box(-1.5, 1.5, y, y + 0.06, -1.55, -1.45, BLUE)
        m.box(-1.5, 1.5, y, y + 0.06, 1.45, 1.55, BLUE)
        m.box(-1.55, -1.45, y, y + 0.06, -1.5, 1.5, BLUE)
        m.box(1.45, 1.55, y, y + 0.06, -1.5, 1.5, BLUE)
    revolve(m, [(0.08, 1.15), (3.0, 0.72), (3.05, 0.72)], GREY, 0, 0, n=8)
    body = [
        (3.0, 0.42),
        (3.4, 0.445),
        (11.0, 0.445),
        (12.4, 0.41),
        (13.8, 0.33),
        (15.2, 0.24),
        (16.4, 0.14),
        (17.2, 0.03),
    ]
    revolve(m, body, RWHITE, 0, 0, n=12)
    for d in (1, -1):  # delta wings, in the road plane
        pts = [W(d * 0.44, 9.8), W(d * 2.75, 7.5), W(d * 2.75, 6.8), W(d * 0.44, 6.8)]
        prism3(
            m,
            ID,
            [(p[0] - v[0] * 0.06, p[1], p[2] - v[2] * 0.06) for p in pts],
            [(p[0] + v[0] * 0.06, p[1], p[2] + v[2] * 0.06) for p in pts],
            RWHITE,
        )
        for e in (1, -1):
            disc_c = W(d * 1.8, 7.6, e * 0.09)
            wn = (v[0] * e, 0.0, v[2] * e)
            for k, (rr, sw) in enumerate(((0.48, BLUE), (0.33, WHITE), (0.17, RED))):
                disc(m, add(disc_c, mul(wn, 0.02 * k)), wn, rr, sw)
        ex, ez = W(d * 1.2, 0)[0], W(d * 1.2, 0)[2]  # ramjet pods
        revolve(
            m,
            [
                (5.2, 0.36),
                (5.45, 0.43),
                (7.2, 0.43),
                (9.0, 0.43),
                (9.6, 0.3),
                (9.9, 0.05),
            ],
            GREY,
            ex,
            ez,
            n=10,
            sws=[BRICK, GREY, GREY, RWHITE, RWHITE],
        )
    for a, b in ((u, v), (v, u)):  # cruciform tail fins
        for d in (1, -1):
            pts = [
                (a[0] * d * 0.44, 3.05, a[2] * d * 0.44),
                (a[0] * d * 1.55, 3.05, a[2] * d * 1.55),
                (a[0] * d * 1.55, 4.1, a[2] * d * 1.55),
                (a[0] * d * 0.44, 6.3, a[2] * d * 0.44),
            ]
            prism3(
                m,
                ID,
                [(p[0] - b[0] * 0.05, p[1], p[2] - b[2] * 0.05) for p in pts],
                [(p[0] + b[0] * 0.05, p[1], p[2] + b[2] * 0.05) for p in pts],
                RWHITE,
            )
    for e in (1, -1):  # body roundels
        wn = (v[0] * e, 0.0, v[2] * e)
        wrap_roundel(
            m, 0.0, 0.0, wn, 9.0, 0.34, 0.445
        )  # follows the body's curved skin
    # Canadian Red Ensign on the +u tail fin, both faces: upright (long side vertical) with the Union Jack canton at the top outer corner
    # (Street View frontage/210410 and 210624; user, 2026-11-03).  Image top-left (hoist, top) = the fin's top outer corner.
    fc = (
        u[0] * 1.0,
        4.1,
        u[2] * 1.0,
    )  # inside the fin outline (its outer edge slopes in above 4.1 m)
    P = lambda du, dy, e: (
        fc[0] + u[0] * du + v[0] * e * 0.065,
        fc[1] + dy,
        fc[2] + u[2] * du + v[2] * e * 0.065,
    )
    for e in (1, -1):
        tex_flag(
            m,
            [P(0.25, 0.5, e), P(0.25, -0.5, e), P(-0.25, -0.5, e), P(-0.25, 0.5, e)],
            "red_ensign",
            P(0, 0, -e),
        )
    m.mirror_x()
    return m


# Memorial -----------------------------------------------------------------------------------
def memorial():
    """Stone memorial block with a bronze plaque on a round paved pad inside a red brick ring, three flagpoles round it: the Canadian flag on
    the Kingsway (SW) side, the Alberta flag on the NW and the RCAF ensign on the E (user, 2026-11-03; Street View 211225 from the lot and
    211249 from the SE).  Pad about 13.6 m across, brick ring to 16.4 m (2017 / 2026 aerials).
    """
    m = Mesh()
    ring_r = 6.8
    revolve(
        m, [(0, ring_r + 1.4), (0.06, ring_r + 1.4), (0.07, 0.05)], BRICKD, 0, 0, n=28
    )  # brick ring (its middle is under the pad)
    revolve(m, [(0, ring_r), (0.18, ring_r), (0.2, ring_r - 0.3)], LROOF, 0, 0, n=28)
    revolve(m, [(0.2, ring_r - 0.3), (0.22, 0.05)], GREY, 0, 0, n=28)
    m.box(-1.0, 1.0, 0.2, 2.7, -0.55, 0.55, WALL)
    m.box(-1.15, 1.15, 2.7, 2.9, -0.65, 0.65, WALL)
    m.box(
        -0.7, 0.7, 0.9, 2.2, -0.575, -0.55, BRONZE
    )  # plaque, facing the road side (-Z in the pre-mirror frame is south-west enough)
    m.box(-0.7, 0.7, 0.9, 2.2, 0.55, 0.575, BRONZE)
    # (east, north) of each pole; the flags all fly toward the east (one wind), 1.8 x 0.9 m at the top of 9.6 m poles
    for x, z, row in (
        (0.6, -6.0, "canada"),
        (-5.2, 3.0, "alberta"),
        (5.4, 2.0, "rcaf"),
    ):
        revolve(
            m, [(0.2, 0.07), (9.6, 0.045), (9.7, 0.07), (9.8, 0.0)], METAL, x, z, n=8
        )
        tex_flag(
            m,
            [
                (x + 0.06, 9.5, z),
                (x + 1.86, 9.5, z),
                (x + 1.86, 8.6, z),
                (x + 0.06, 8.6, z),
            ],
            row,
            (x + 1, 9.0, z - 1),
        )
    m.mirror_x()
    return m


# Museum sign ---------------------------------------------------------------------------------
def museum_sign():
    """The black two-post roadside sign north of the Bomarc (Street View 210439, 210533, 210605): arched head with the logo oval, an LED
    panel and the "History Takes Flight!" board, textured from tools/assets/museum_sign.png (bottom half); face toward the NW.
    """
    m = Mesh(textured=True)
    th = math.radians(300.0)
    n = (math.sin(th), math.cos(th))
    ux, uz = -n[1], n[0]
    y0, FW, FH, R = 1.7, 1.9, 2.8, 0.95
    outline = [(-R, 0.0), (R, 0.0)] + [
        (R * math.cos(math.radians(a)), FH - R + R * math.sin(math.radians(a)))
        for a in range(0, 181, 15)
    ]
    P = lambda u, v, e=0.0: (ux * u + n[0] * e, y0 + v, uz * u + n[1] * e)
    m.poly(
        [P(u, v, 0.1) for u, v in outline],
        WHITE,
        P(0, FH / 2, -1),
        tex="museum",
        uvs=[(0.5 + u / FW, 1.0 - 0.5 * v / FH) for u, v in outline],
    )
    m.poly([P(u, v, -0.1) for u, v in outline], DARK, P(0, FH / 2, 1))
    for i, (u, v) in enumerate(outline):
        j = (i + 1) % len(outline)
        m.poly(
            [
                P(u, v, -0.1),
                P(outline[j][0], outline[j][1], -0.1),
                P(outline[j][0], outline[j][1], 0.1),
                P(u, v, 0.1),
            ],
            DARK,
            P(0, FH / 2, 0),
        )
    for s in (-0.7, 0.7):
        c = (ux * s, 0.0, uz * s)
        a = [
            (c[0] + ux * dx + n[0] * dn, 0.0, c[2] + uz * dx + n[1] * dn)
            for dx, dn in ((-0.1, -0.09), (0.1, -0.09), (0.1, 0.09), (-0.1, 0.09))
        ]
        prism3(m, ID, a, [(p[0], y0 + FH * 0.6, p[2]) for p in a], DARK)
    m.mirror_x()
    return m


def _sign_pos():
    """9 m up Kingsway (NW) from the Bomarc and 3 m toward the road."""
    e = 9.0 * math.sin(math.radians(306)) + 3.0 * math.sin(math.radians(216))
    n_ = 9.0 * math.cos(math.radians(306)) + 3.0 * math.cos(math.radians(216))
    return 53.5651172 + n_ / KY, -113.5178105 + e / KX


# Museum fence -----------------------------------------------------------------------------------
# Traced in the airport frame (x east, y north, metres from the CYXD reference point) on the Esri Wayback aerials of 2026-10 (release 43291,
# zoom 19) and 2017-05 (release 784; shifted 1.5 m W and 1.5 m S onto the 2026 one), 2026-11-03.  The user wants the museum wholly landside.
FENCE_O = (
    215.6,
    -751.7,
)  # model origin = the Hangar 14 placement (middle of the hall + west wing)
FENCE_RUNS = [
    # airside line: the north yard's north fence (from its NW corner, past Hangar 15's south corner), the cut NE corner, the east fence
    # outside the aircraft strip down to Kingsway, then the perimeter fence turning SE along Kingsway (stopped after ~20 m)
    [
        (189.2, -672.6),
        (272.8, -672.6),
        (280.9, -695.5),
        (281.0, -893.4),
        (285.4, -901.9),
        (289.7, -906.1),
        (303.9, -916.8),
    ],
    # tie from Hangar 15's south corner (the model's, gen_buildings: u 281.8, v -23.4) to the north fence, 3.6 m south
    [(217.0, -669.0), (217.0, -672.6)],
    # the museum's west yard (2017): from the north yard's NW corner SW along the grey building's lot, then SE to the west wall near
    # the SW corner, so the dirt yard west of the museum is inside
    [
        (189.2, -672.6),
        (169.5, -688.5),
        (147.4, -727.1),
        (118.5, -771.5),
        (131.8, -781.5),
        (148.5, -791.5),
        (160.7, -799.3),
        (177.2, -800.5),
    ],
]


def museum_fence():
    """Chain-link fence round the Alberta Aviation Museum (Hangar 14): see FENCE_RUNS."""
    m = Mesh()
    for run in FENCE_RUNS:
        chainlink_fence(
            m, [(x - FENCE_O[0], y - FENCE_O[1]) for x, y in run], h=2.4, closed=False
        )
    m.mirror_x()
    return m


# West side fence (Hangars 38, 39, 40 and Flight Line Rd) -------------------------------------------------------------------------
# Traced 2026-11-07 in the airport frame on the Esri Wayback aerial of 2017-05 (release 784, zoom 19, and zoom 20 behind Hangar 39 and
# round Hangar 40's west yard); the hangar models sit on the same aerial to about 1 m.  Photos: hangar39-photos/13207143695.jpg (2014,
# barbed chain-link along Hangar 39's back wing, turning to Hangar 38 with a gate), hangar40-photos/h40-31 (2010, the lot NW of Hangar
# 40), hangar38-photos/h38-tan-16 / -17 (2007) and west-side-photos/west-06 / -10 / -11 / -15 and hangar30-photos/h30-08 / -14 (2007-10,
# the perimeter fence with barbed-wire arms along Flight Line Rd).  User, 2026-11-07: from Hangar 38's SW corner the fence carries on in
# line with the building's south face.
WFENCE_O = (-560.0, 150.0)  # model origin, airport frame
WFENCE_RUNS = [
    # perimeter: from Hangar 38's south corner, SW in line with its SE face to Flight Line Rd, then the road's airside edge round the curve.
    # The 2017 road and fence go on NE over the old 04 end (a loop on the runway, then back towards Hangar 30), but we keep runway 04/22
    # from an earlier period, so the run leaves the road 35 m short of its end (user, 2026-11-08).  User, 2026-11-09: link it to Hangar
    # 30's yard round the far side of the 04 end: south across Flight Line Rd (gate), along the 2017 fence on the south lot's edge and the
    # grass bank, across the access road at its gate arms (gate), past the island to the sliding gate at Hangar 30's west corner (gate).
    # Every point is either beyond the runway end or 33 m+ off its centre line (half-width 30.5 m).
    (
        [
            (-620.0, 45.6),
            (-631.0, 36.5),
            (-628.5, 26.0),
            (-629.0, 10.0),
            (-629.6, -10.0),
            (-629.5, -20.0),
            (-627.5, -30.0),
            (-621.8, -42.0),
            (-617.4, -54.4),
            (-606.7, -68.6),
            (-589.0, -83.7),
            (-576.5, -92.6),
            (-571.8, -124.7),
            (-556.7, -124.2),
            (-546.1, -128.2),
            (-533.6, -135.3),
            (-528.3, -140.6),
            (-512.3, -133.9),
            (-498.1, -127.4),
            (-494.6, -125.1),
            (-481.1, -122.3),
        ],
        [(-573.6, -107.9, 12.0), (-520.3, -137.1, 6.0), (-488.2, -123.8, 6.0)],
        -1,
    ),
    # Hangar 39's yard: from its east corner NW along the grass edge, round the small lot NE of Hangar 40 (gate in its SE side), SW along
    # Hangar 40's hall, across the lane to Hangar 39's back wing (3 m off it), along the wing, round its west corner and SE to Hangar 38's
    # north corner (gate, 2014 photo)
    (
        [
            (-467.2, 203.2),
            (-474.3, 213.0),
            (-515.1, 260.0),
            (-493.8, 281.4),
            (-506.3, 294.7),
            (-541.5, 269.2),
            (-559.9, 249.2),
            (-580.3, 228.8),
            (-592.5, 221.5),
            (-582.0, 209.0),
            (-611.9, 179.1),
            (-620.1, 170.3),
            (-625.4, 164.1),
            (-613.9, 149.9),
            (-607.4, 136.3),
        ],
        [(-511.8, 256.2, 3.0), (-619.6, 157.0, 2.5)],
        -1,
    ),
    # Hangar 40: the lot to its NW (cars in 2010, empty in 2017) against the yard and the helicopter apron, stopped past the pads
    ([(-654.4, 291.5), (-607.2, 336.6), (-594.8, 347.2), (-570.0, 369.2)], None, 1),
    # Hangar 30's yard (user, 2026-11-09; 2017 zoom-20 aerial, Street View h30-07 / -08 / -12 / -13, barbed arms toward the road).  The
    # diagonal sliding gate at the W corner is left open (the KMC pylon stands at its north end, in hangars.hangar30).  Flight Line Rd side:
    # on the roadside grass 1.5 m in from the kerb, outside the big tyre (h30-08), NE until 1.8 m short of runway 04/22's edge (the road and
    # fence were built over the old 04 end; the runway is kept, as for the perimeter run).
    (
        [
            (-481.1, -122.3),
            (-474.0, -118.0),
            (-469.9, -109.8),
            (-458.0, -100.9),
            (-450.4, -92.1),
            (-446.4, -87.6),
            (-441.1, -83.2),
        ],
        None,
        1,
    ),
    # lane side: from the gate SE between the airside lane and the building's SW lean-to, to the line of the door wall
    ([(-474.0, -118.0), (-438.4, -159.0)], None, -1),
]


def _fence_runs(runs, origin):
    """Chain-link fence from [(points, gaps, barb)] in the airport frame, about origin (a display model at heading 0)."""
    m = Mesh()
    loc = lambda p: (p[0] - origin[0], p[1] - origin[1])
    for run, gaps, barb in runs:
        chainlink_fence(
            m,
            [loc(p) for p in run],
            gap=[(*loc(g), g[2]) for g in gaps] if gaps else None,
            h=2.4,
            closed=False,
            barb=barb,
        )
    m.mirror_x()
    return m


def west_fence():
    """Barbed chain-link fence round Hangars 38-40 and along Flight Line Rd: see WFENCE_RUNS."""
    return _fence_runs(WFENCE_RUNS, WFENCE_O)


# East line fence (109 St, Hangars 3 to 11) --------------------------------------------------------------------------------------
# Traced 2026-11-07 in the airport frame on the Esri Wayback aerial of 2017-05 (release 784, zoom 20; zoom 19 north of the dark-blue
# hangar and south of Hangar 11), ends snapped to the hangar models.  The 2017 image is four years after closure, so only lines the
# 2007-14 Street View photos back up are drawn (east-fence-photos/, and the h5- / h6- / h7- / h8- / h11-east photos): the 109 St fence
# (east-59 / -58 / -57, barbed arms in -57), the masts compound (east-41), the gap fences H3-H4 (east-55, gate), H5-H6 (east-53 / -51 /
# -50, driveway to a gate), H6-H7 (h7-east-49), H8-H11 (h8-east-44, gate) and the yard south of Hangar 11 (east-42, h11-east-43, 2012).
# User, 2026-11-07: between Hangars 7 and 8 the NAIT car park is fenced at the end of the rows, in place before the airport closed; that
# line runs on unbroken round the apron west of Hangars 8 and 11 to the yard, so it is drawn whole.  Left out: Hangar 5's 2017
# construction fencing, Hangar 4's 2017 storage yard, the strip fence crossing the taxi lanes, and the H4-H5 gap (the models touch).
EFENCE_O = (800.0, 35.0)  # model origin, airport frame
EFENCE_RUNS = [
    # 109 St, airside kerb: from north of the masts compound (gate at the airside road) to the dark-blue hangar, then on to Hangar 3
    ([(808.5, 600.0), (808.5, 361.8), (807.0, 361.8)], [(808.5, 557.0, 5.0)], 1),
    (
        [
            (807.0, 339.2),
            (808.5, 339.2),
            (808.5, 287.7),
            (795.9, 287.7),
            (795.9, 280.5),
        ],
        None,
        1,
    ),
    # radio masts compound by the airside road
    (
        [
            (769.0, 548.0),
            (790.0, 548.0),
            (790.0, 595.0),
            (769.0, 595.0),
            (769.0, 548.0),
        ],
        None,
        0,
    ),
    # the field between 109 St and the apron: north side, then the west side down to Hangar 3 (gate at the taxi lane)
    ([(808.5, 517.0), (778.5, 517.0), (778.5, 280.5)], [(778.5, 339.0, 6.0)], 0),
    # the tan building's yard, north and west sides (stopped short of the taxi lane)
    ([(728.5, 347.0), (728.5, 390.0), (778.5, 390.0)], None, 0),
    # Hangar 3's annex to Hangar 4, gate with red posts
    (
        [(786.0, 187.3), (786.0, 167.0), (780.3, 155.0), (780.3, 143.1)],
        [(786.0, 178.0, 3.0)],
        0,
    ),
    # Hangar 5 to Hangar 6: gate at the end of the driveway, fence along its south side
    ([(778.5, 7.2), (778.5, -11.0), (830.0, -11.0)], [(778.5, -2.0, 3.0)], 0),
    # Hangar 6 to Hangar 7
    ([(778.5, -63.6), (778.5, -78.8)], None, 0),
    # NAIT car park west end (Hangar 7 to Hangar 8), on round the apron west of Hangars 8 and 11 to the yard and the building south of it
    (
        [
            (778.5, -118.7),
            (778.6, -180.0),
            (760.4, -204.0),
            (740.0, -204.0),
            (740.0, -248.0),
            (724.0, -248.0),
            (724.0, -298.8),
            (757.0, -298.8),
            (757.0, -410.2),
            (739.4, -410.2),
            (739.4, -484.4),
            (775.4, -523.8),
            (790.5, -523.8),
        ],
        None,
        0,
    ),
    (
        [(760.4, -204.0), (777.4, -204.0), (777.4, -207.3)],
        None,
        0,
    ),  # spur to Hangar 8's NW corner
    # the yard south of Hangar 11: north side, and the east side from Hangar 11 down along the road
    ([(757.0, -410.2), (842.0, -410.2)], None, 0),
    # the diagonal follows the yard's curb on the Bing imagery the sim uses (2026-11-08): it sits about 3 m SW of the 2017 Wayback line,
    # which put the fence on the road in the sim
    ([(842.0, -392.5), (842.0, -471.4), (864.6, -498.8), (885.6, -530.8)], None, 0),
    # Hangar 8 to Hangar 11, gate
    (
        [(822.0, -272.4), (822.0, -298.8), (838.0, -298.8), (838.0, -313.8)],
        [(838.0, -306.3, 3.0)],
        0,
    ),
]


def east_fence():
    """Chain-link fence along 109 St and between the east-line hangars: see EFENCE_RUNS."""
    return _fence_runs(EFENCE_RUNS, EFENCE_O)


# South fence (Kingsway and Princess Elizabeth Ave) --------------------------------------------------------------------------------
# Traced 2026-11-07 in the airport frame on the Esri Wayback aerial of 2017-05 (release 784, zoom 19).  Photos: south-fence-photos/
# south-27 to -40 (2009-10): chain-link with barbed-wire arms behind the sidewalk all the way, and at 10916 Princess Elizabeth Ave
# (south-28) a signed gate beside the corner where the fence turns away from the road along the NAIT sports field.  Carries on from
# the museum fence's end on Kingsway and closes on the east fence at the NW corner of the grey hangar south of Hangar 11.
SFENCE_O = (600.0, -800.0)  # model origin, airport frame
SFENCE_RUNS = [
    # Kingsway SE from the museum fence, the corner at the Princess Elizabeth junction, NE along Princess Elizabeth (gate where the
    # airside road from the south apron meets it), NW along the sports field (gate by the corner, south-28), then the grey hangar's
    # car park: along its south edge and up its west side to the hangar's NW corner (the east fence's end).  Barbs toward the road.
    (
        [
            (303.9, -916.8),
            (379.4, -969.9),
            (439.7, -1012.3),
            (495.0, -1051.2),
            (491.2, -1060.5),
            (500.0, -1065.0),
            (532.0, -1066.5),
            (574.7, -1066.5),
            (619.7, -1038.1),
            (659.9, -1010.4),
            (690.7, -986.8),
            (701.8, -975.7),
            (737.3, -952.1),
            (772.8, -928.4),
            (808.3, -901.2),
            (880.5, -848.4),
            (827.5, -773.0),
            (791.6, -721.9),
            (776.0, -720.6),
            (775.4, -523.8),
        ],
        [(789.5, -917.2, 4.0), (877.2, -850.6, 2.0)],
        -1,
    ),
    # east side of the grey hangar: on from the east fence's end down the road edge, then the gate bar across the drive to the hangar
    ([(885.6, -530.8), (894.7, -551.5), (873.8, -551.5)], [(884.0, -551.5, 4.0)], 0),
]


def south_fence():
    """Barbed chain-link fence along Kingsway and Princess Elizabeth Ave: see SFENCE_RUNS."""
    return _fence_runs(SFENCE_RUNS, SFENCE_O)


# North fence (121 St, the Yellowhead ramp, the north hangar complex and Yellowhead Trail) ----------------------------------------
# User, 2026-11-09: "add a fence around the north end of the airport ... follow the road edge, like it does around the south" (no Street
# View here).  Traced in the airport frame on the Esri Wayback aerial of 2017-05 (release 784, zoom 19), where most of it shows as a
# chain-link line: up 121 St's airside verge from the west fence's Hangar 40 lot (round the small paved pad by the road), along the inner
# edge of the curving ramp to Yellowhead Trail, a gate across the north entrance road, then the edge of the business yards to the north
# hangar complex, whose walls close the line.  Round the airside apron between the main hall and east bay 3 (and the narrow outbuilding
# facing it), along the yards' south edge to the N-S service road, up its east side to Yellowhead Trail, east along the highway's south
# verge (beside runway 34's approach-light bar), and down the west side of the fenced storage lots to the radio-masts compound, where the
# east fence starts.  Barbs outward (all runs travel with the landside on the left).
# Three models (a glTF here holds under 65535 vertices, about 1.2 km of barbed fence): (suffix, slice of NFENCE_RUNS, origin)
NFENCE_PARTS = [
    ("w", slice(0, 1), (-450.0, 650.0)),
    ("c", slice(1, 4), (60.0, 780.0)),
    ("e", slice(4, 5), (500.0, 900.0)),
]
NFENCE_RUNS = [
    # 121 St and the ramp, from the Hangar 40 lot fence's west end; gate across the north entrance road; the yards to the main hall's SW corner
    (
        [
            (-654.4, 291.5),
            (-654.2, 433.4),
            (-626.4, 452.9),
            (-629.5, 462.0),
            (-640.0, 481.0),
            (-658.8, 502.6),
            (-659.5, 570.0),
            (-656.5, 590.0),
            (-650.0, 610.0),
            (-641.0, 631.0),
            (-628.5, 650.5),
            (-611.0, 665.5),
            (-600.0, 673.5),
            (-586.4, 679.2),
            (-540.2, 689.9),
            (-489.6, 698.7),
            (-420.0, 713.5),
            (-361.5, 745.6),
            (-356.2, 745.6),
            (-336.7, 727.0),
            (-324.3, 738.5),
            (-295.9, 712.0),
            (-265.8, 666.8),
            (-216.0, 665.0),
            (-214.5, 668.5),
        ],
        [(-330.5, 732.7, 7.0)],
        1,
    ),
    # main hall's NE corner, past the apron's west side, to the narrow outbuilding's SW corner
    ([(-43.2, 763.1), (-44.5, 800.0), (-46.0, 829.0), (-48.3, 832.5)], None, 1),
    # from the outbuilding's east wall round the apron's north and east sides to east bay 3's NW corner
    ([(-30.3, 850.0), (54.0, 850.0), (54.0, 722.0), (57.8, 720.1)], None, 1),
    # east bay 3's NE corner, along the yards' south edge, up the service road's east side to Yellowhead Trail
    (
        [
            (127.8, 720.1),
            (200.0, 707.5),
            (223.0, 706.6),
            (243.3, 721.0),
            (243.3, 950.1),
        ],
        None,
        1,
    ),
    # Yellowhead's south verge, the storage lots' west side (gate where the track crosses) to the masts compound's NW corner
    (
        [
            (243.3, 950.1),
            (300.0, 972.0),
            (350.0, 987.0),
            (399.0, 1002.0),
            (450.0, 1014.0),
            (484.0, 1019.5),
            (520.0, 1018.0),
            (555.0, 1012.0),
            (626.0, 994.0),
            (697.0, 980.0),
            (753.3, 971.7),
            (753.3, 594.5),
            (769.0, 595.0),
        ],
        [(753.3, 725.6, 4.0)],
        1,
    ),
]


def north_fence(part):
    """Barbed chain-link fence round the north end, one of NFENCE_PARTS: see NFENCE_RUNS."""
    _, sl, origin = next(p for p in NFENCE_PARTS if p[0] == part)
    return lambda: _fence_runs(NFENCE_RUNS[sl], origin)


# (model name, comment, builder, lat, lon): origin = pole / pedestal base, heading 0
DISPLAY = [
    (
        "cyxd_h14_sign",
        "Alberta Aviation Museum: black roadside sign with logo, LED panel and History Takes Flight board (Street View)",
        museum_sign,
        *_sign_pos(),
    ),
    (
        "cyxd_h14_bomarc",
        "Alberta Aviation Museum: CIM-10B Bomarc 60447 on its pedestal (OSM node)",
        bomarc,
        53.5651172,
        -113.5178105,
    ),
    (
        "cyxd_h14_norseman",
        "Alberta Aviation Museum: Noorduyn Norseman CF-HPY on a green pylon (OSM node)",
        norseman,
        53.5649030,
        -113.5173357,
    ),
    (
        "cyxd_h14_memorial",
        "Alberta Aviation Museum: memorial with three flagpoles (OSM node)",
        memorial,
        53.5646807,
        -113.5168757,
    ),
    (
        "cyxd_h14_voodoo",
        "Alberta Aviation Museum: CF-101B Voodoo 101060 on a blue pole (OSM node)",
        voodoo,
        53.5645597,
        -113.5163768,
    ),
    (
        "cyxd_h14_fence",
        "Alberta Aviation Museum: chain-link fence round the north yard, the aircraft strip and the west yard (2017 / 2026 aerials)",
        museum_fence,
        53.56572977,
        -113.51717633,
    ),
    (
        "cyxd_west_fence",
        "West side fence: Hangars 38, 39 and 40 and the perimeter along Flight Line Rd (2017 aerial, 2007-14 photos)",
        west_fence,
        53.57248965775836 + WFENCE_O[1] / KY,
        -113.52043460802926 + WFENCE_O[0] / KX,
    ),
    (
        "cyxd_east_fence",
        "East line fence: 109 St and the gaps between Hangars 3 and 11, the NAIT lot and the yard south of Hangar 11 (2017 aerial, 2007-14 photos)",
        east_fence,
        53.57248965775836 + EFENCE_O[1] / KY,
        -113.52043460802926 + EFENCE_O[0] / KX,
    ),
    (
        "cyxd_south_fence",
        "South fence: Kingsway and Princess Elizabeth Ave from the museum to the grey hangar south of Hangar 11 (2017 aerial, 2009-10 photos)",
        south_fence,
        53.57248965775836 + SFENCE_O[1] / KY,
        -113.52043460802926 + SFENCE_O[0] / KX,
    ),
] + [
    (
        "cyxd_north_fence_" + k,
        "North fence (%s): %s (2017 aerial)" % (k, w),
        north_fence(k),
        53.57248965775836 + o[1] / KY,
        -113.52043460802926 + o[0] / KX,
    )
    for (k, _, o), w in zip(
        NFENCE_PARTS,
        (
            "121 St and the Yellowhead ramp to the north hangar complex",
            "round the north complex's apron and the yards to Yellowhead Trail",
            "Yellowhead Trail's south verge to the radio masts",
        ),
    )
]
