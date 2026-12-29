"""LRT yards: D.L. MacDonald (B409), Gerry Wright (B410), Lewis Farms (B411), Llew Lawrence (B412).

Data: docs/edmonton-bridges/lrt-yards.json (tracks, building outlines, smoothed 2018 ground).
Sourced: tracks and outlines of B409 to B411, OpenStreetMap; roof levels of B409 and B410, 2018 LiDAR; roof colours, 2019 aerial; wall
colours, photographs (docs/edmonton-bridges/reference/LRT-YARDS.md); B412, the City's preliminary plan (2024 booklet).
Assumed: heights and colours of B411 and B412, every door, window and wire, rail levels (0.30 m above the smoothed ground).

One surface H(e, n) carries everything: rails at H, ballast 0.16 below, aprons 0.02 below, roads 0.06 below, the gravel pad 0.40 below.
The beds of all tracks are one merged shape, so that nothing overlaps at the switches.
"""

from lrtlib import *
from lrtlib import _T, near
import numpy as np
import shapely
from shapely.geometry import LineString, MultiLineString, Point, Polygon
from shapely.geometry import box as rect
from shapely.ops import unary_union

YARDS = json.loads((DOCS / "lrt-yards.json").read_text(encoding="utf-8"))["yards"]
C = Frame(53.53, -113.48)
LIFT_Y = 0.30
KINDS = {  # wall, upper wall, roof, door, trim
    "shop": (PIERBEIGE, LROOF, TAN, WHITEST, DGREY),
    "shed": (PIERBEIGE, LROOF, GREY, WHITEST, DGREY),
    "blue": (STNBLUE, STNBLUE, LROOF, GREEN, DGREY),
    "bluewhite": (STNBLUE, STNBLUE, CONC, GREEN, DGREY),
    "grey": (DGREY, LROOF, CONC, GREY, DGREY),
    "entrance": (GLASSLT, STNBLUE, STNBLUE, WHITEST, STNBLUE),
    "plain": (GREY, GREY, LROOF, DGREY, DGREY),
}


def _polys(g):
    return [
        p
        for p in getattr(g, "geoms", [g])
        if p.geom_type == "Polygon" and p.area > 0.05
    ]


def _lines(g):
    return [
        p
        for p in getattr(g, "geoms", [g])
        if p.geom_type == "LineString" and p.length > 0.3
    ]


def _round_off(line, n=2):
    """Corner cutting: the mapped lines have few points on their curves.  Ends stay."""
    p = list(line.simplify(0.05).coords)
    for _ in range(n):
        if len(p) < 3:
            break
        q = [p[0]]
        for a, b in zip(p, p[1:]):
            q += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]  # fmt: skip
        p = q + [p[-1]]
        p = [p[0], *p[2:-2], p[-1]] if len(p) > 6 else p
    return LineString(p)


class Yard:
    def __init__(self, code):
        self.code = code
        self.code, self.d = code, YARDS[code]
        d = self.d
        pts = [p for b in d["blocks"] for p in b["p"]] + [
            p for t in d["tracks"] for p in t
        ]
        e0, n0 = (sum(f(p[i] for p in pts) for f in (min, max)) / 2 for i in (0, 1))
        self.lat0, self.lon0 = C.ll(e0, n0)
        self.fr = Frame(self.lat0, self.lon0)
        # the data's metres -> the site's (the scale east-west differs a little)
        conv = lambda p: self.fr.en(*C.ll(*p))
        self.conv = conv
        g = d["ground"]
        self.G = np.array(g["rows"])
        self.datum = float(round(np.median(self.G)))
        self.ge, self.gn, self.gs = g["e0"], g["n0"], g["step"]
        self.k = (C.en(self.lat0, self.lon0), C.en(*self.fr.ll(100.0, 100.0)))
        self.main = Line(d["main"], self.fr, self.datum)
        self.mains = [
            LineString([self.main.ax.en(s) for s in np.arange(0, self.main.ax.L, 4.0)])
        ]
        self.mains.append(
            LineString([self.main.px.en(s) for s in np.arange(0, self.main.px.L, 4.0)])
        )
        shapely.prepare(self.mains)
        self.blocks = [
            dict(b, poly=Polygon([conv(p) for p in b["p"]]).buffer(0))
            for b in d["blocks"]
        ]
        self.solid = unary_union([b["poly"] for b in self.blocks])
        self.tracks = [
            _round_off(LineString([conv(p) for p in t])) for t in d["tracks"]
        ]
        self.split = conv((d["split"], 0.0) if d.get("ballast") == "east" else (0.0, d["split"]))[0 if d.get("ballast") == "east" else 1] if "split" in d else None  # fmt: skip

    def cen(self, e, n):
        (a, b), (c, d) = self.k
        return a + e * (c - a) / 100.0, b + n * (d - b) / 100.0

    def bil(self, G, e, n):
        e, n = self.cen(e, n)
        x = min(max((e - self.ge) / self.gs, 0), G.shape[1] - 1.001)
        y = min(max((n - self.gn) / self.gs, 0), G.shape[0] - 1.001)
        i, j = int(x), int(y)
        x, y = x - i, y - j
        return float((G[j, i] * (1 - x) + G[j, i + 1] * x) * (1 - y) + (G[j + 1, i] * (1 - x) + G[j + 1, i + 1] * x) * y) - self.datum  # fmt: skip

    def H(self, e, n):
        """Rail top."""
        h = self.bil(self.G, e, n) + (
            0.55 if self.d.get("pad") or self.code == "B410" else LIFT_Y
        )  # a new yard: clear of the ground, so that less is cut
        p = Point(e, n)
        d = min(m.distance(p) for m in self.mains)
        if d < 30:  # up or down to the main track's rails
            w = min(1.0, max(0.0, (d - 2.0) / 28.0))
            w = w * w * (3 - 2 * w)
            h = h * w + self.main.Y(near(self.main.ax, e, n)[0]) * (1 - w)
        return h

    def loose(self, p):
        """Gravel ballast here (else a concrete slab)?"""
        k = self.d.get("ballast")
        return k == "all" or (p[0] > self.split if k == "east" else p[1] < self.split)


def sheet(m, g, y, sw, cell=12.0, skirt=0.0):
    """The flat shape `g` laid on the height function y(e, n), cut into cells so that it follows it; `skirt` = depth of its edges."""
    for p in _polys(g):
        x0, y0, x1, y1 = p.bounds
        pieces = [p]
        if cell:
            pieces = [
                q
                for i in range(math.floor(x0 / cell), math.ceil(x1 / cell))
                for j in range(math.floor(y0 / cell), math.ceil(y1 / cell))
                for q in _polys(
                    p.intersection(
                        rect(i * cell, j * cell, (i + 1) * cell, (j + 1) * cell)
                    )
                )
            ]
        for q in pieces:
            for t in shapely.constrained_delaunay_triangles(q).geoms:
                if t.area > 0.01:
                    flat(
                        m, [(a, y(a, b), b) for a, b in list(t.exterior.coords)[:3]], sw
                    )
        if skirt:
            for ring in (p.exterior, *p.interiors):
                c = list(ring.segmentize(cell or 40.0).coords)
                for a, b in zip(c, c[1:]):
                    q = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                    h = math.dist(a, b)
                    if h < 0.05:
                        continue
                    o = (-(b[1] - a[1]) / h * 0.1, (b[0] - a[0]) / h * 0.1)
                    s = 1 if p.contains(Point(q[0] + o[0], q[1] + o[1])) else -1
                    ya, yb = y(*a), y(*b)
                    m.poly([(a[0], ya, a[1]), (b[0], yb, b[1]), (b[0], yb - skirt, b[1]), (a[0], ya - skirt, a[1])], sw, (q[0] + s * o[0] * 10, (ya + yb - skirt) / 2, q[1] + s * o[1] * 10))  # fmt: skip


def coarse(g, most):
    """The coarsest outline needed to draw `g` with at most `most` triangles, for the far LOD."""
    tol = 0.6
    keep = g
    while (
        sum(
            len(t.geoms)
            for t in map(shapely.constrained_delaunay_triangles, _polys(keep))
        )
        > most
    ):
        tol *= 1.3
        keep = unary_union(
            [p for p in _polys(g.buffer(tol / 4).simplify(tol)) if p.area > 20 * tol]
        )
        if tol > 4:  # fill the slits between the tracks
            keep = keep.buffer(tol / 2).buffer(-tol / 2).simplify(tol)
    return keep


def rails(lod, yd, line, k):
    """Rails and ties of one piece of track; k sets it a few millimetres lower than its neighbours, where they run together."""
    lo = 0.003 * (k % 6)
    c = list(line.segmentize(9.0).coords)
    n = len(c)
    ax = Axis(c)
    us = list(ax.cum)
    ys = [yd.H(*p) - lo for p in c]
    for r in (-0.75, 0.75):
        f = lambda i: [(r - 0.035, ys[i] - 0.2), (r - 0.035, ys[i]), (r + 0.035, ys[i]), (r + 0.035, ys[i] - 0.2)]  # fmt: skip
        loft(lod[0], ax, us, f, [RAILSTEEL] * 3, caps=False)
        loft(lod[1], ax, us, f, [None, RAILSTEEL, None], caps=False)
    yb = profile(list(zip(us, ys)))
    for i in range(int(ax.L)):
        u = i + 0.5
        e, z = ax.en(u)
        if yd.loose((e, z)):
            y = lambda v: yb(v) - 0.16 + 0.04
            flat(lod[0], [ax.p3(u - 0.14, -1.25, y(u - 0.14)), ax.p3(u + 0.14, -1.25, y(u + 0.14)), ax.p3(u + 0.14, 1.25, y(u + 0.14)), ax.p3(u - 0.14, 1.25, y(u - 0.14))], CONCD)  # fmt: skip


def wires(lod, yd, lines, all_lines):
    """A contact wire over every track, on poles beside it where there is room."""
    every = unary_union([*all_lines, *yd.mains])
    placed = yd.poles
    for ln in lines:
        n = max(1, round(ln.length / 32.0))
        P = [ln.interpolate(ln.length * i / n) for i in range(n + 1)]
        c = [(p.x, yd.H(p.x, p.y) + 5.5, p.y) for p in P]
        for i, p in enumerate(P):
            q = ln.interpolate(min(ln.length, ln.length * i / n + 0.5))
            o = ln.interpolate(max(0.0, ln.length * i / n - 0.5))
            h = math.hypot(q.x - o.x, q.y - o.y) or 1.0
            sq = (-(q.y - o.y) / h, (q.x - o.x) / h)
            for t in (-2.6, 2.6):
                e, z = p.x + sq[0] * t, p.y + sq[1] * t
                pt = Point(e, z)
                if every.distance(pt) > 2.2 and yd.solid.distance(pt) > 3 and yd.aprons.distance(pt) > 0.3 and all(math.dist((e, z), v) > 14 for v in placed):  # fmt: skip
                    placed.append((e, z))
                    y = yd.H(e, z)
                    for L in lod[:2]:
                        beam(L, (e, y - 1.2, z), (e, y + 7.0, z), 0.22, 0.22, GREY)
                    beam(lod[0], (e, y + 6.0, z), (p.x, y + 5.6, p.y), 0.08, 0.08, GREY)
                    break
        for a, b in zip(c, c[1:]):
            if math.dist(a, b) > 0.5:
                beam(lod[0], a, b, 0.03, 0.03, LAMP)


def _top(b, yd):
    """Roof level (site metres) as a function of the place, and the highest."""
    if "up" in b:
        t = b["floor"] + b["up"] - yd.datum
        return (lambda e, n: t), t
    if not isinstance(b["top"], list):
        t = b["top"] - yd.datum
        return (lambda e, n: t), t
    f = profile([(-v, y - yd.datum) for v, y in b["top"]])
    e0, n0, deg = b["axis"]
    a = math.radians(deg)
    return (lambda e, n: (lambda q: f((q[0] - e0) * math.sin(a) - (q[1] - n0) * math.cos(a)))(yd.cen(e, n))), max(y for _, y in b["top"]) - yd.datum  # fmt: skip


def halls(lod, yd):
    """The buildings: walls with a darker or masonry foot, roof with a rim, a door where each track goes in, strips of windows, units."""
    tops = [_top(b, yd) for b in yd.blocks]
    for b, (top, high) in zip(yd.blocks, tops):
        wall_, upper, roof_, _door, trim = KINDS[b["k"]]
        p = b["poly"]
        foot = b["floor"] - yd.datum - 1.5
        band = b["floor"] - yd.datum + 3.2
        seg = p.segmentize(25.0) if isinstance(b.get("top"), list) else p
        for L in lod:
            g = p if L is lod[2] else seg
            for t in shapely.constrained_delaunay_triangles(p).geoms:
                flat(
                    L,
                    [(x, top(x, z), z) for x, z in list(t.exterior.coords)[:3]],
                    roof_,
                )
            c = list(shapely.geometry.polygon.orient(g).exterior.coords)
            for a, q in zip(c, c[1:]):
                w = math.dist(a, q)
                if w < 0.05:
                    continue
                o = ((q[1] - a[1]) / w, -(q[0] - a[0]) / w)  # outwards
                mid = Point(
                    (a[0] + q[0]) / 2 + o[0] * 0.4, (a[1] + q[1]) / 2 + o[1] * 0.4
                )
                base = foot
                for b2, (top2, _h) in zip(
                    yd.blocks, tops
                ):  # against a neighbour only what stands above its roof
                    if b2 is not b and b2["poly"].contains(mid):
                        base = top2(mid.x, mid.y) - 0.3
                ya, yq = top(*a), top(*q)
                if min(ya, yq) <= base + 0.31:
                    continue
                inside = (mid.x - o[0] * 2, (ya + base) / 2, mid.y - o[1] * 2)
                cut_ = (
                    band if base < band < min(ya, yq) - 1 and wall_ != upper else None
                )
                for y0, y1a, y1q, sw in ((base, cut_, cut_, wall_), (cut_, ya, yq, upper)) if cut_ else ((base, ya, yq, upper),):  # fmt: skip
                    L.poly([(a[0], y0, a[1]), (q[0], y0, q[1]), (q[0], y1q, q[1]), (a[0], y1a, a[1])], sw, inside)  # fmt: skip
                if L is lod[0]:
                    beam(
                        L,
                        (a[0], ya + 0.06, a[1]),
                        (q[0], yq + 0.06, q[1]),
                        0.36,
                        0.3,
                        trim,
                    )
                    if (
                        w > 14 and base == foot and ya - band > 3.0
                    ):  # a strip of windows, high up
                        u = [(a[0] + (q[0] - a[0]) * k + o[0] * 0.05, a[1] + (q[1] - a[1]) * k + o[1] * 0.05) for k in (3 / w, 1 - 3 / w)]  # fmt: skip
                        yt = min(ya, yq) - 1.1
                        L.poly([(u[0][0], yt - 0.9, u[0][1]), (u[1][0], yt - 0.9, u[1][1]), (u[1][0], yt, u[1][1]), (u[0][0], yt, u[0][1])], DGREY, inside)  # fmt: skip
        # doors
        ring = p.exterior
        done = []
        for t in yd.tracks:
            hit = t.intersection(ring)
            for h in getattr(hit, "geoms", [hit]):
                if (
                    h.is_empty
                    or h.geom_type != "Point"
                    or any(h.distance(v) < 2.0 for v in done)
                ):
                    continue
                u = ring.project(h)
                a, q = ring.interpolate(max(0, u - 0.5)), ring.interpolate(
                    min(ring.length, u + 0.5)
                )
                w = a.distance(q)
                if w < 0.9:
                    continue  # at a corner
                d = ((q.x - a.x) / w, (q.y - a.y) / w)
                o = (d[1], -d[0])
                if p.contains(Point(h.x + o[0], h.y + o[1])):
                    o = (-o[0], -o[1])
                if any(
                    v["poly"].contains(Point(h.x + o[0], h.y + o[1])) for v in yd.blocks
                ):
                    continue  # inside, between two halls
                done.append(h)
                y = yd.H(h.x, h.y) - 0.05
                y1 = min(y + 5.4, top(h.x, h.y) - 0.6)
                for L in lod[:2]:
                    for wd, yy, off, sw in (
                        (2.35, y1 + 0.25, 0.08, trim),
                        (2.05, y1, 0.14, _door),
                    ):
                        s = [
                            (h.x + d[0] * k + o[0] * off, h.y + d[1] * k + o[1] * off)
                            for k in (-wd, wd)
                        ]
                        L.poly([(s[0][0], y, s[0][1]), (s[1][0], y, s[1][1]), (s[1][0], yy, s[1][1]), (s[0][0], yy, s[0][1])], sw, (h.x - o[0], y + 2, h.y - o[1]))  # fmt: skip
    for un in yd.d["units"]:
        p = [yd.conv(q) for q in un["p"]]
        c = Polygon(p).centroid
        y = next(
            t(c.x, c.y) for b, (t, _h) in zip(yd.blocks, tops) if b["poly"].contains(c)
        )
        for L in lod[:2]:
            prism(
                L,
                p,
                y - 0.05,
                un["top"] - yd.datum if "top" in un else y + un["rise"],
                GREY,
            )


def yard_site(code):
    yd = Yard(code)
    d, H = yd.d, yd.H
    name = {
        "B409": "macdonald",
        "B410": "gerry_wright",
        "B411": "lewis_farms",
        "B412": "llew_lawrence",
    }[code]
    # tracks outside the halls; near a main track the rails run on to it
    lines = [q for t in yd.tracks for q in _lines(t.difference(yd.solid.buffer(-0.2)))]
    lines = [q for q in lines if not yd.solid.buffer(0.5).contains(q)]
    every = unary_union(lines)
    # an apron before each hall front that has doors
    ap = []
    for b in yd.blocks:
        c = list(b["poly"].exterior.coords)
        for a, q in zip(c, c[1:]):
            s = LineString([a, q])
            hits = [s.project(h.centroid) for h in getattr(every.intersection(s.buffer(0.4)), "geoms", [every.intersection(s.buffer(0.4))]) if not h.is_empty]  # fmt: skip
            if s.length > 5 and hits:
                u0, u1 = max(0, min(hits) - 3.5), min(s.length, max(hits) + 3.5)
                ap.append(
                    LineString([s.interpolate(u0), s.interpolate(u1)]).buffer(
                        8.0, cap_style="flat"
                    )
                )
    mains = unary_union(
        [m.buffer(1.95 if yd.main.valley else 1.75, cap_style="flat") for m in yd.mains]
    )
    yd.aprons = (
        unary_union(ap).difference(unary_union([yd.solid, mains])) if ap else Polygon()
    )
    bed = (
        unary_union([q.buffer(1.75, cap_style="flat") for q in lines])
        .buffer(0.3)
        .buffer(-0.3)
    )
    bed = bed.difference(unary_union([yd.solid, mains, yd.aprons]))
    roads = unary_union([LineString([yd.conv(p) for p in r["p"]]).buffer(r["w"] / 2, cap_style="flat", join_style="round") for r in d["roads"]]) if d["roads"] else Polygon()  # fmt: skip
    roads = (
        roads.buffer(0.5).buffer(-0.5).difference(unary_union([yd.solid, yd.aprons]))
    )
    road_sw = ASPHALT
    lod = lodset()
    if "split" in d:  # concrete slab on the way in, ballast in the yard
        big = 5000.0
        half = (
            rect(yd.split, -big, big, big)
            if d["ballast"] == "east"
            else rect(-big, -big, big, yd.split)
        )
        slab, bed = bed.difference(half), bed.intersection(half)
        for L, cell in zip(lod, (12.0, 24.0, None)):
            sheet(L, slab if cell else coarse(slab, 40), lambda e, n: H(e, n) - 0.05, CONC, cell, 0.9 if cell else 0)  # fmt: skip
    for L, cell in zip(lod, (12.0, 24.0, None)):
        tidy = lambda g, t: g if cell == 12.0 else g.simplify(0.15 if cell else t)
        if not cell:  # far away
            for g, dy, sw, n in (
                (bed, 0.16, BALLAST, 150),
                (yd.aprons, 0.02, CONC, 24),
                (roads, 0.06, road_sw, 40),
            ):
                sheet(L, coarse(g, n), lambda e, n: H(e, n) - dy, sw, None)
            continue
        sheet(L, tidy(bed, 1.0), lambda e, n: H(e, n) - 0.16, BALLAST, cell, 0.7)
        sheet(L, tidy(yd.aprons, 0.5), lambda e, n: H(e, n) - 0.02, CONC, cell, 0.7)
        sheet(L, tidy(roads, 1.0), lambda e, n: H(e, n) - 0.06, road_sw, cell, 0.7)  # fmt: skip
    ballast = lod
    steels = []
    k = 1 + int(sum(q.length for q in lines) > 4500)
    c = yd.solid.representative_point()
    done = 0.0
    groups = [[] for _ in range(k)]
    for q in lines:
        groups[min(k - 1, int(done / sum(v.length for v in lines) * k))].append(q)
        done += q.length
    yd.poles = []
    for g in groups:
        steel = lodset()
        for i, q in enumerate(g):
            rails(steel, yd, q, i)
        wires(steel, yd, g, lines)
        # the far LOD has no rails, but a model cannot be empty: a tile under a hall
        o = 3.0 * len(steels)
        flat(
            steel[2],
            [
                (c.x + a + o, H(c.x, c.y) - 1.2, c.y + b)
                for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))
            ],
            BALLAST,
        )
        steels.append(steel)
    hall = lodset()
    halls(hall, yd)
    extra = []
    if d.get(
        "pad"
    ):  # new yards: the gravel surface, and the ground cut away where it is higher
        pad = (
            unary_union([every.buffer(16), yd.solid.buffer(14), roads.buffer(2)])
            .buffer(12)
            .buffer(-14)
        )
        outside = unary_union(
            [m.buffer(3.4, cap_style="flat") for m in yd.mains] + [yd.solid]
        )
        pad = max(
            _polys(pad.difference(outside)), key=lambda p: p.area
        )  # not the slivers beyond the main track
        for L, cell in zip(lod, (16.0, 24.0, None)):
            sheet(L, pad if cell else coarse(pad, 80), lambda e, n: H(e, n) - 0.40, TAN, cell, 2.6 if cell else 0)  # fmt: skip
        raw = np.array(d["raw"])
        x0, y0, x1, y1 = pad.bounds
        c = 32.0
        clear = pad.difference(unary_union([m.buffer(3.0) for m in yd.mains]))
        for i in range(math.floor(x0 / c), math.ceil(x1 / c)):
            for j in range(math.floor(y0 / c), math.ceil(y1 / c)):
                cellp = rect(i * c, j * c, i * c + c, j * c + c)
                P = [(i * c + a * 8, j * c + b * 8) for a in range(5) for b in range(5)]
                P = [p for p in P if clear.contains(Point(*p))]
                if P and max(yd.bil(raw, *p) - H(*p) + 0.40 for p in P) > -0.05:
                    low = min(H(*p) for p in P) - 0.75
                    for g in _polys(clear.intersection(cellp)):
                        if g.area > 20:
                            r = list(
                                shapely.geometry.polygon.orient(
                                    Polygon(g.exterior)
                                ).exterior.coords
                            )[:-1]
                            extra.append(("flatten", "%s yard ground" % code, round(low + yd.datum, 2), [yd.fr.ll(*p) for p in r]))  # fmt: skip
    code_ = code.lower()
    parts = [part("br_%s_%s_%s" % (code_, name, k), v) for k, v in (("ground", ballast), *(("track_%d" % (i + 1), s) for i, s in enumerate(steels)), ("halls", hall))]  # fmt: skip
    return dict(code=code, title=d["title"], lat0=yd.lat0, lon0=yd.lon0, alt=yd.datum, parts=parts, frame=yd.fr, axis=yd.main.ax, terrain_extra=extra)  # fmt: skip
