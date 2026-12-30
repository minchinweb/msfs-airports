"""Generate the Edmonton buildings package: models, textures, placements and exclusion polygons.

    PYTHONDONTWRITEBYTECODE=1 py scenery-edmonton-buildings/tools/gen_buildings.py

Plans are the OpenStreetMap outlines (outlines.json); heights and steps come from the City of Edmonton's 2018-19 LiDAR, except the finished
heights of Stantec Tower.  Ranks are those of docs/edmonton-buildings/tall-buildings.  Heights are metres above the ground at the origin; walls
go below it so nothing floats on a slope.
"""

import json
import math
from pathlib import Path
import sys

from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path[:0] = [
    str(HERE),
    str(HERE.parents[1] / "scenery-edmonton-bridges" / "tools"),
    str(HERE.parents[1] / "tools"),
]

import bldlib as B  # noqa: E402
from exclusions import polygon_xml  # noqa: E402
from model_lights import add_flash  # noqa: E402

SCENERY = (
    B.ROOT
    / "PackageSources"
    / "Scenery"
    / "edmonton-buildings"
    / "edmonton-buildings.xml"
)
OUT = json.loads((HERE / "outlines.json").read_text())
DOWN = -4.0
# Red obstruction lights on the towers over 90 m that the sim draws itself: [rank, title, lat, lon, metres above sea level of the sim's roof
# there].  Read off sim photos, because its roofs are up to 16 m lower than the LiDAR's.
ROOFS = json.loads((HERE / "roof_lights.json").read_text(encoding="utf-8"))
# One flash rate for all: the sim runs lights of the same rate in step, so the whole city blinks together (William, 2026-12-29).
RATE = 30.0


class Site:
    """shift: metres east and north from the OpenStreetMap outline to where the LiDAR shows the building (check_lidar.py)."""

    def __init__(self, key, rank, title, lat, lon, shift=(0.0, 0.0)):
        self.key, self.rank, self.title, self.lat, self.lon = key, rank, title, lat, lon
        self.kx = 111320 * math.cos(math.radians(lat))
        self.osm = lat, lon
        self.lat, self.lon = lat + shift[1] / 111300, lon + shift[0] / self.kx
        self.base, self.detail, self.clear = B.Mesh(), B.Mesh(), []
        self.margin = 4.0  # exclusion polygon beyond the plan
        self.lamps = []  # feet of the red obstruction lights (x, y, z)
        self.alt = None  # metres above sea level; None: on the sim's ground

    def plan(self, name, shifted=True):
        la0, lo0 = self.osm if shifted else (self.lat, self.lon)
        return B.ccw(
            [((lo - lo0) * self.kx, (la - la0) * 111300) for la, lo in OUT[name]["ll"]]
        )

    def ll(self, x, z):
        return self.lat + z / 111300, self.lon + x / self.kx


def lamp(m, x, y, z, foot=0.0):
    """Two red lenses on a forked post, like the pair on the old CYXD control tower.  foot: how far the post goes on below y.  Returns
    where the light goes."""
    m.box(x - 0.06, x + 0.06, z - 0.06, z + 0.06, y - foot, y + 1.2, "steel")
    m.box(x - 0.4, x + 0.4, z - 0.05, z + 0.05, y + 1.2, y + 1.3, "steel", bottom=True)
    for u in (-0.32, 0.32):
        m.box(x + u - 0.12, x + u + 0.12, z - 0.12, z + 0.12, y + 1.3, y + 1.75, "red")
    return x, y + 2.0, z


def red_flash(name, at):
    add_flash(
        B.MODELLIB / name,
        name,
        (-at[0], at[1], at[2]),  # models are mirrored when written
        color=(1.0, 0.05, 0.02),
        intensity=60000.0,
        per_minute=RATE,
        seconds=0.6,
    )


def far_corners(p, t=0.25):
    """The two corners of a plan farthest apart, on its parapet."""
    a, b = max(((a, b) for a in p for b in p), key=lambda k: math.dist(*k))
    c = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    f = 1 - t * 2**0.5 / math.dist(a, c)
    return [tuple(c[i] + (q[i] - c[i]) * f for i in (0, 1)) for q in (a, b)]


def centre(name):
    p = OUT[name]["ll"]
    return sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p)


def edges(p):
    return list(zip(p, p[1:] + p[:1]))


def rect(x0, x1, z0, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


def turned(cx, cz, w, d, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [
        (cx + x * c - z * s, cz + x * s + z * c)
        for x, z in rect(-w / 2, w / 2, -d / 2, d / 2)
    ]


def floors_of(y0, y1, h):
    n = round((y1 - y0) / h)
    return [y0 + (y1 - y0) * i / n for i in range(1, n)]


# Ice District ------------------------------------------------------------------------------------
def stantec():
    s = Site("stantec_tower", 1, "Stantec Tower", *centre("stantec_slab"))
    m, d = s.base, s.detail
    pod, off, slab = (
        s.plan("stantec_outline"),
        s.plan("stantec_office"),
        s.plan("stantec_slab"),
    )
    m.block(pod, DOWN, 16.8, "edmonton_podium", floors=4)
    m.block(off, 16.8, 121.0, "stantec_office", None, floors=26)
    m.block(off, 121.0, 125.4, "dark", "roofd")
    x1, z0, z1 = (
        max(p[0] for p in slab),
        min(p[1] for p in slab),
        max(p[1] for p in slab),
    )
    for a, b in edges(slab):
        if math.dist(a, b) > 40:
            L, east = math.dist(a, b), a[0] > 0
            # the lift core stands against the southern half of the east side, so only the northern balconies show there
            m.strips(
                a,
                b,
                125.4,
                236.0,
                [
                    (10, "stantec_res"),
                    (6.4, "stantec_res" if east else "stantec_corner"),
                    (19, "stantec_res"),
                    (6.4, "stantec_corner"),
                    (10, "stantec_res"),
                ],
                floors=35,
            )
            for k0 in (35.4 / 51.8,) if east else (10 / 51.8, 35.4 / 51.8):
                d.slabs(
                    a,
                    b,
                    k0 * L,
                    k0 * L + 6.4 / 51.8 * L,
                    floors_of(125.4, 236, 110.6 / 35),
                    1.2,
                )
        elif math.dist(a, b) > 12:
            m.quad(a, b, 125.4, 236.0, "stantec_corner", floors=35)
        else:
            m.quad(a, b, 125.4, 236.0, "stantec_res", floors=35)
        m.quad(a, b, 236.0, 250.8, "crown", floors=2)
    m.parapet(slab, 238.0, 250.8, "crown", rim="steel")
    m.box(-7, 5, -9, 16, 238.0, 246.0, "steel", "roofd")
    core = rect(x1 - 0.5, x1 + 6.0, -11.0, 13.0)
    m.block(core, 125.4, 236.0, "stantec_res", "roofd", floors=35, skip=(3,))
    w = [e for e in edges(slab) if math.dist(*e) > 40 and e[0][0] < 0][0]
    m.sign(*w, 122.9, "STANTEC", 16.0, 0.3)
    n = [
        e
        for e in edges(off)
        if abs(e[0][1] - e[1][1]) < 1 and math.dist(*e) > 12 and e[0][1] > 10
    ][0]
    m.sign(*n, 123.0, "STANTEC", 11.0, 0.3)
    s.clear = [pod]
    s.lamps = [(x, 250.8, z) for x, z in far_corners(slab)]
    return s


def jw():
    s = Site(
        "jw_marriott",
        2,
        "JW Marriott and Legends Private Residences",
        *centre("jw_tower"),
    )
    m, d = s.base, s.detail
    pod, tow = s.plan("jw_podium"), s.plan("jw_tower")
    m.block(pod, DOWN, 10.0, "edmonton_podium", floors=2)
    P = Polygon(pod).buffer(-2.0, join_style=2)
    lo = P.intersection(Polygon(rect(-45, 60, -60, 60)))
    hi = P.intersection(Polygon(rect(-36, 60, -16.0, 60)))
    m.block(list(lo.exterior.coords)[:-1], 10.0, 20.0, "jw_hotel", floors=3)
    m.block(
        list(hi.buffer(-0.5, join_style=2).exterior.coords)[:-1],
        20.0,
        26.0,
        "jw_hotel",
        floors=2,
    )
    m.block(tow, 20.0, 81.0, "jw_hotel", None, floors=20)
    m.block(
        [(-9.9, -18.2), (-14.4, 12.0), (-17.9, 0.0), (-17.6, -18.4)],
        26.0,
        81.0,
        "jw_hotel",
        floors=17,
    )
    m.block(tow, 81.0, 84.0, "dark", None)
    for a, b in edges(tow):
        L = math.dist(a, b)
        if L > 20:
            m.strips(
                a,
                b,
                84.0,
                186.0,
                [
                    (8, "jw_res"),
                    (5, "jw_balcony"),
                    (8, "jw_res"),
                    (5, "jw_balcony"),
                    (6, "jw_res"),
                ],
                floors=33,
            )
            for k in (8 / 32, 21 / 32):
                d.slabs(
                    a, b, k * L, (k + 5 / 32) * L, floors_of(84, 186, 102 / 33), 1.0
                )
        else:
            m.quad(a, b, 84.0, 186.0, "jw_res", floors=33)
        m.quad(a, b, 186.0, 198.0, "crown", floors=2)
    m.parapet(tow, 188.0, 198.0, "crown", rim="steel")
    m.box(-6, 8, -10, 12, 188.0, 194.5, "steel", "roofd")
    m.sign((12, 21.1), (-12, 21.1), 77.5, "JW MARRIOTT", 20.0)
    m.sign((-9.0, -18.2), (9.5, -19.7), 77.5, "JW MARRIOTT", 16.0)
    s.clear = [pod]
    s.lamps = [(x, 198.0, z) for x, z in far_corners(tow)]
    return s


def edmonton_tower():
    s = Site("edmonton_tower", 26, "Edmonton Tower", *centre("edmonton_tower"))
    m = s.base
    m.block(s.plan("edmonton_podium"), DOWN, 15.0, "edmonton_podium", floors=3)
    p = s.plan("edmonton_tower")
    x = sorted({round(a, 1) for a, _ in p})
    zs = [b for _, b in p]
    z0, z1 = min(zs), max(zs)
    zm = z0 + 21.6  # line between the wide north part and the narrower south part
    xw, xe, xs, xt = (
        x[0],
        x[-1],
        min(a for a, b in p if b < z0 + 1),
        max(a for a, b in p if b < z0 + 1),
    )
    xm = -5.6
    m.block(rect(xs, xt, z0, zm), 15.0, 112.0, "edmonton", floors=24, skip=(2,))
    m.block(
        rect(xs + 6, xt - 5, z0 + 5, zm), 112.0, 122.0, "edmonton", floors=2, skip=(2,)
    )
    m.block(rect(-12, 8, zm - 9.2, zm - 0.2), 122.0, 128.4, "steel", "roofd")
    # north part: two masses with a dark recess between them
    m.block(
        rect(xw, xm - 0.8, zm, z1 - 0.4), 15.0, 123.5, "edmonton", floors=27, skip=(1,)
    )
    m.block(rect(xm + 0.8, xe, zm, z1), 15.0, 129.4, "edmonton", floors=28, skip=(3,))
    m.block(rect(xm - 0.8, xm + 0.8, zm + 1.5, z1 - 2.2), 15.0, 123.0, "dark", "roofd")
    m.quad((xm + 0.8, z1), (xm + 0.8, z1 - 2.2), 15, 129.4, "dark")
    m.quad((xm + 0.8, z1 - 2.2), (xm + 0.8, zm), 123.5, 129.4, "dark")
    m.quad((xm - 0.8, z1 - 2.2), (xm - 0.8, z1 - 0.4), 15, 123.5, "dark")
    m.box(2, 30, zm + 3, z1 - 3, 129.4, 132.0, "steel", "roofd")
    m.sign((xm + 26, z1), (xm + 2, z1), 126.9, "EDMONTON TOWER", 22.0)
    m.sign((xs + 8, z0 + 5), (xs + 36, z0 + 5), 118.6, "EDMONTON TOWER", 24.0)
    s.clear = [s.plan("edmonton_podium")]
    s.lamps = [(16.0, 132.0, (zm + z1) / 2)]
    return s


def encore():
    """Cross-shaped plan, steps and roof frame from the aerial and OpenStreetMap way 1164576063; heights: 129 m on the City's permit, 138 m
    to the top of the frame (Skyscraper Center).  Step heights and balconies are read off photos.
    """
    s = Site("encore_tower", 99, "Encore Tower", 53.54283, -113.497736)
    m, d = s.base, s.detail
    pod = [(-36.2, 8.5), (-36.6, -21.8), (8.7, -21.7), (8.9, -3.5), (6.9, -3.5)]
    pod.append((6.9, 8.5))
    m.block(pod, DOWN, 9.5, "encore_podium", None, floors=2)
    m.parapet(pod, 8.7, 9.5, "dark", rim="taupe")
    m.block(rect(1.8, 7.3, 2.6, 8.9), 0.0, 9.2, "edmonton_podium", "roofd", floors=2)
    lv = lambda k: 8.7 + (129.0 - 8.7) * k / 41
    core = [(-24.4, 8.2), (-24.4, -17.4), (-1.0, -17.4), (-1.0, 0.2), (2.4, 0.2)]
    core.append((2.4, 8.2))
    m.block(core, 8.7, 129.8, "encore", None, floors=41)
    m.parapet(core, 129.0, 129.8, "steel", rim="steel")
    m.block(rect(-21.0, -7.0, 8.0, 8.6), 9.6, lv(35), "encore", "steel", floors=35)
    m.block(rect(-26.6, -24.0, -17.0, 7.8), 8.7, lv(37), "encore", "roofd", floors=37)
    for x0, x1, z0, z1, k, (a, b), parts in (  # wings, with the balcony side
        (-26.8, -0.9, -21.2, -17.2, 37, ((-26.8, -21.2), (-0.9, -21.2)), 2),
        (-33.7, -24.2, -11.6, -0.5, 34, ((-33.7, -0.5), (-33.7, -11.6)), 1),
        (-1.2, 6.8, -10.4, 0.0, 33, ((6.8, -10.4), (6.8, 0.0)), 1),
    ):
        p, top = B.ccw(rect(x0, x1, z0, z1)), lv(k)
        for u, v in edges(p):
            if math.dist(u, a) > 0.1 or math.dist(v, b) > 0.1:
                m.quad(u, v, 8.7, top, "encore", floors=k)
        L = math.dist(a, b)
        spans = [(0.08, 0.92)] if parts == 1 else [(0.04, 0.36), (0.64, 0.96)]
        cuts = [0.0] + [q for sp in spans for q in sp] + [1.0]
        m.strips(
            a,
            b,
            8.7,
            top,
            [
                (q - r, "encore_balcony" if i % 2 else "encore")
                for i, (r, q) in enumerate(zip(cuts, cuts[1:]))
            ],
            floors=k,
        )
        for r, q in spans:
            d.slabs(a, b, r * L, q * L, [lv(i) for i in range(1, k)], 1.5)
        m.cap(p, top, "roofd")
    m.box(-15.6, -6.4, -11.0, 3.6, 129.0, 133.2, "steel", "roofd")
    xs, zs = (-24.1, -15.4, -6.7, 2.1), (7.9, -0.1)  # the steel frame on the roof
    for x in xs:
        for z in zs if x < 0 else zs[:1]:
            m.box(x - 0.2, x + 0.2, z - 0.2, z + 0.2, 129.0, 137.5, "steel")
        m.box(x - 0.22, x + 0.22, -0.3, 8.1, 137.5, 138.0, "steel", bottom=True)
    for z in zs:
        m.box(-23.9, 1.9, z - 0.2, z + 0.2, 137.55, 137.95, "steel", bottom=True)
    s.clear = [pod]
    s.lamps = [(-24.1, 138.0, 7.9), (2.1, 138.0, 7.9)]
    return s


# The light-bulb Christmas trees on the south wall of the old TELUS tower (ATB Place), 1988 to 2026: (colour, apex and foot as (share of the
# wall from its west corner, share of its height down from the parapet), left and right foot, tiers).  Read off a press photo and a skyline
# photo (docs/edmonton-buildings/STATUS.md).
TREES = [
    ("red", (0.74, 0.045), (0.53, 0.97), 0.28, 4),
    ("green", (0.375, 0.14), (0.04, 0.73), 0.435, 5),
    ("yellow", (0.485, 0.38), (0.09, 0.885), 0.755, 6),
    ("red", (0.37, 0.70), (0.03, 0.71), 0.96, 4),
]
TREE_COLOURS = {
    "red": (1, 0.04, 0.02),
    "green": (0.05, 1, 0.2),
    "yellow": (1, 0.6, 0.05),
}
TREE_CYCLE = 6.0  # seconds; each colour is lit for half of it, a third after the last, so one or two are lit at a time


def telus_trees():
    """Returns (mesh, {colour: bulb places}, lat, lon, metres above sea level).  The wall is the sim's own, measured on photos."""
    a, b, H = (-15.0, -28.7), (21.0, -25.0), 120.0
    L = math.dist(a, b)
    n = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L)
    P = lambda u, f, off=0.9: (
        a[0] + (b[0] - a[0]) * u + n[0] * off,
        H * (1 - f),
        a[1] + (b[1] - a[1]) * u + n[1] * off,
    )
    m, bulbs = B.Mesh(), {}
    for u in (0.004, 0.996):  # a string of orange bulbs down each corner
        x, _, z = P(u, 0)
        for c, e in edges(rect(x - 0.15, x + 0.15, z - 0.15, z + 0.15)):
            m.quad(c, e, 0.04 * H, 0.955 * H, "bulbs", floors=150)
    for colour, (ua, fa), feet, ff, tiers in TREES:
        for foot in feet:
            line, w = [(ua, fa)], foot - ua
            for i in range(1, tiers + 1):
                line.append((ua + w * i / tiers, fa + (ff - fa) * i / tiers))
                if i < tiers:
                    line.append(
                        (
                            ua + w * (i - 0.85) / tiers,
                            fa + (ff - fa) * (i - 0.12) / tiers,
                        )
                    )
            line.append((foot - w * 0.28, ff))
            at, s = [], 0.0
            for q, r in zip(line, line[1:]):
                k = math.dist((q[0] * L, q[1] * H), (r[0] * L, r[1] * H))
                while s < k:
                    at.append(P(*(q[i] + (r[i] - q[i]) * s / k for i in (0, 1))))
                    s += 1.1
                s -= k
            bulbs.setdefault(colour, []).extend(at)
    return m, bulbs, 53.54008, -113.49141, 672.0


# apartments --------------------------------------------------------------------------------------
def northbank(key, rank, title, out, top, core):
    s = Site(key, rank, title, *centre(out))
    m, d = s.base, s.detail
    p = s.plan(out)
    m.block(p, DOWN, 5.0, "glenora_podium", None, floors=1)
    n = round((top - 5.0) / 3.05)
    cut = 5.0 + (top - 5.0) * (n - 4) / n
    for a, b in edges(p):
        L = math.dist(a, b)
        if L > 14:
            parts = [
                (0.28, "north_light"),
                (0.44, "north_balcony"),
                (0.28, "north_light"),
            ]
            m.strips(a, b, 5.0, cut, parts, floors=n - 4)
            m.strips(
                a,
                b,
                cut,
                top,
                [(0.28, "north_dark"), (0.44, "north_balcony"), (0.28, "north_dark")],
                floors=4,
            )
            d.slabs(a, b, 0.28 * L, 0.72 * L, floors_of(5.0, top, 3.05), 1.5)
        elif L > 6:
            m.quad(a, b, 5.0, top, "north_light", floors=n)
        else:
            m.quad(a, b, 5.0, top, "north_dark", floors=n)
    m.parapet(p, top - 0.8, top, "taupe", 0.4)
    m.block(turned(-1.0, 2.2, 20, 16, -34), top - 0.8, top + 3.6, "taupe")
    m.block(turned(2.2, 0.6, 11, 10, -34), top + 3.6, core, "taupe", "roofd")
    s.clear = [p]
    if core > 90:
        s.lamps = [(2.2, core, 0.6)]
    return s


def glenora():
    s = Site(
        "stony_plain_142",
        17,
        "Tower at 142 Street and Stony Plain Road",
        *centre("glenora_e"),
        (1.0, -3.0),
    )
    m, d = s.base, s.detail
    pod, body = s.plan("glenora_podium"), s.plan("glenora_e")
    m.block(pod, -9.0, 11.0, "glenora_podium", floors=3)
    m.block(body, 11.0, 57.8, "glenora", None, floors=15)
    m.parapet(body, 57.0, 57.8, "dark", 0.4)
    m.box(-4.5, 4.5, -4, 8, 57.0, 61.2, "steel", "roofd")
    for a, b in edges(body):
        L = math.dist(a, b)
        if L > 20:  # long sides: balconies at both ends
            for q in ((0.02 * L, 0.24 * L), (0.76 * L, 0.98 * L)):
                d.slabs(
                    a, b, *q, floors_of(11.0, 57.8, 46.8 / 15), 1.6, "white", "glassd"
                )
        elif 4 < L < 9:
            d.slabs(
                a,
                b,
                0.3,
                L - 0.3,
                floors_of(11.0, 57.8, 46.8 / 15),
                1.6,
                "white",
                "glassd",
            )
    s.clear = [pod, s.plan("glenora_podium", False)]
    return s


def capilano():
    s = Site("capilano_6205", 36, "6205 101 Avenue", *centre("capilano"), (1.7, -5.0))
    m, d = s.base, s.detail
    p = s.plan("capilano")
    m.block(p, DOWN, 3.5, "dark", None)
    for a, b in edges(p):
        L = math.dist(a, b)
        n = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L)
        panel = abs(n[0] * 0.82 + n[1] * 0.57) > 0.7
        if panel:
            m.quad(a, b, 3.5, 39.6, "capilano" if L > 4 else "white", floors=13)
        elif L > 5:
            m.quad(a, b, 3.5, 39.6, "capilano_balcony", floors=13)
            d.slabs(
                a,
                b,
                0.2,
                L - 0.2,
                floors_of(3.5, 39.6, 36.1 / 13),
                1.3,
                "white",
                "steel",
            )
        else:
            m.quad(a, b, 3.5, 39.6, "white")
    m.parapet(p, 39.0, 39.6, "white", 0.4, rim="white")
    m.block(turned(-2.0, -1.5, 18, 11, -34), 39.0, 45.0, "white", "roofd")
    for i in range(7):
        x, z = turned(-2.0, -1.5, 16, 9, -34)[i % 4]
        x, z = x * (0.4 + 0.1 * i), z * (0.4 + 0.1 * i)
        d.box(x - 0.09, x + 0.09, z - 0.09, z + 0.09, 45.0, 49.0, "steel")
    s.clear = [p, s.plan("capilano", False)]
    return s


def callingwood(key, rank, title, out, lat, lon, deg):
    """Three alike: plan, place and angle (deg, anticlockwise) from the current aerial.  The OpenStreetMap outlines are lopsided and up to
    11 m too wide; they only mark what the sim draws, for the exclusion polygon."""
    s = Site(key, rank, title, lat, lon)
    m, d = s.base, s.detail
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    P = lambda u, v: (u * c - v * n, u * n + v * c)
    east = [(11.75, -26.0), (11.75, 26.0)]
    north = [(5.7, 26.0), (5.7, 29.6), (-5.7, 29.6), (-5.7, 26.0)]
    west = [(-11.75, 26), (-11.75, 8.6), (-13.6, 8.6), (-13.6, -8.8), (-11.75, -8.8)]
    south = [(-11.75, -26.0), (-5.7, -26.0), (-5.7, -29.6), (5.7, -29.6), (5.7, -26.0)]
    q = east + north + west + south
    p = [P(*k) for k in q]
    m.block(p, DOWN, 5.2, "dark", None)
    for (a, b), (g, h) in zip(edges(p), edges(q)):
        L = math.dist(a, b)
        if g[0] == h[0] and L > 8:
            m.quad(a, b, 5.2, 46.6, "calling_balcony", floors=15)
            ys = floors_of(5.2, 46.6, 41.4 / 15)
            d.slabs(a, b, 0.2, L - 0.2, ys, 1.0, "beige", "beige")
        else:
            m.quad(a, b, 5.2, 46.6, "calling_end" if L > 5 else "beige", floors=15)
    # walls between the balconies, a little beyond the roof edge
    for v in (-25.8, -17.4, -8.6, 0.0, 8.4, 17.3, 25.8):
        x = 13.6 if -8.7 < v < 8.5 else 11.75
        for u in (11.75, -x - 1.2):
            r = rect(u, u + 1.2, v - 0.12, v + 0.12)
            d.block([P(*k) for k in r], 5.2, 46.4, "beige", "beige")
    m.parapet(p, 46.0, 46.6, "beige", 0.4, rim="beige")
    m.block(turned(*P(-0.8, 2.2), 6.3, 14.6, deg), 46.0, 52.6, "beige", "roofd")
    m.block(turned(*P(-0.4, 21.5), 3.3, 9.0, deg), 46.0, 48.8, "beige", "roofd")
    s.clear = [p, s.plan(out)]
    return s


def meadowlark(key, rank, title, lat, lon, turn):
    """The two towers are alike; the balconies face south-west on the north one and north-west on the south one."""
    s = Site(key, rank, title, lat, lon)
    m, d = s.base, s.detail
    la, lo = centre("meadowlark_n")
    n = Site("", 0, "", la, lo)
    p = n.plan("meadowlark_n")
    c = Polygon(p).minimum_rotated_rectangle.centroid
    p = [(x - c.x, z - c.y) for x, z in p]
    if turn:
        p = [(z, -x) for x, z in p]
    m.block(p, DOWN, 4.5, "cream", None)
    for a, b in edges(p):
        L = math.dist(a, b)
        k = "meadow" if L > 6.5 else "meadow_brick" if L > 3 else "beige"
        if L > 9:
            k = "meadow_balcony"
            d.slabs(
                a,
                b,
                0.1,
                L - 0.1,
                floors_of(4.5, 47.3, 42.8 / 16),
                1.6,
                "beige",
                "glassd",
            )
            d.slabs(a, b, 0.1, L - 0.1, [47.3], 1.6, "white", "white")
        m.quad(a, b, 4.5, 47.3, k, floors=16)
    m.parapet(p, 46.6, 47.3, "beige", 0.4, rim="slab")
    m.block(turned(0, 0, 8, 7, 45), 46.6, 53.0, "beige", "roofd")
    m.block(turned(1.5, -1.5, 4, 4, 45), 53.0, 56.0, "beige", "roofd")
    s.clear = [p]
    if turn:  # the outline there takes in the parking deck beside the tower
        deck = s.plan("meadowlark_s")
        m.block(deck, DOWN, 3.4, "conc")
        s.clear.append(deck)
    return s


def longman():
    s = Site("os_longman", 40, "O.S. Longman Building", 53.505824, -113.530418)
    m = s.base
    p = rect(-17.2, 16.3, -13.8, 18.4)
    m.block(p, DOWN, 4.5, "dark", None)
    m.block(p, 4.5, 36.4, "longman", None, floors=8)
    m.parapet(p, 35.4, 36.4, "conc", 0.5, rim="conc")
    m.block(rect(-13, 11, -10.5, 13.8), 35.4, 42.2, "conc")
    m.block(rect(-4, 5, -8, 5), 42.2, 45.0, "steel", "roofd")
    e = rect(16.3, 53.5, -13.8, 18.4)
    m.block(e, DOWN, 5.4, "conc", skip=(3,))
    s.clear = [p, e]
    return s


def hat():
    """Plan from the current aerial, its lean at the roof taken off.  The sim has a pit 10 m deep here, so the model stands at the street's
    level (city roof data: ground 662.92 m) and covers the pit with a slab that follows the streets' slope.
    """
    s = Site("hat_five_corners", 8, "Hat at Five Corners", 53.54594, -113.47870)
    s.alt = 662.92
    m, d = s.base, s.detail
    P = lambda u, v: (0.950 * u - 0.312 * v, 0.312 * u + 0.950 * v)  # 95 Street grid
    box = lambda u0, u1, v0, v1: [P(*q) for q in rect(u0, u1, v0, v1)]
    ring = lambda g: B.ccw(list(g.exterior.coords)[:-1])
    full = Polygon(s.plan("hat")).buffer(-1.2, join_style=2).buffer(1.2, join_style=2)
    south = Polygon([(-10.9, -29.3), (5.8, -18.5), (40.0, -7.2), (40, -60), (-40, -60)])
    high = full.difference(south)
    # podium: glass set back under two white bands
    m.block(
        ring(full.buffer(-2.0, join_style=2)), DOWN, 4.3, "hat_black", None, floors=1
    )
    m.block(ring(full), 4.3, 6.3, "white", None)
    m.cap(ring(full), 4.3, "white", up=False)
    m.cap(ring(full), 6.0, "conc")
    m.block(
        ring(high.buffer(-1.6, join_style=2)), 6.0, 8.6, "hat_black", None, floors=1
    )
    m.block(ring(high), 8.6, 10.8, "white", None)
    m.cap(ring(high), 8.6, "white", up=False)
    m.cap(ring(high), 10.5, "conc")
    # tower: 3 black and 17 white floors, black recesses with balconies
    W, K, C = "white", "recess", "corner"
    walls = [
        ((-16.3, -13.3), C),
        ((-12.8, -13.3), K),
        ((-12.8, -15.1), W),
        ((-4.3, -15.1), K),
        ((-4.3, -13.2), "balcony"),
        ((1.1, -13.2), K),
        ((1.1, -15.1), W),
        ((10.0, -15.1), C),
        ((14.2, -15.1), C),
        ((14.2, -10.6), W),
        ((14.3, -1.5), "balcony"),
        ((14.4, 5.0), W),
        ((14.6, 15.6), C),
        ((14.6, 20.0), C),
        ((10.2, 20.0), W),
        ((3.0, 20.0), K),
        ((3.0, 17.4), "balcony"),
        ((-4.0, 17.4), K),
        ((-4.0, 18.6), W),
        ((-12.4, 18.4), C),
        ((-16.8, 18.3), W),
        ((-16.8, 9.4), K),
        ((-15.2, 9.4), "balcony"),
        ((-15.2, -0.9), K),
        ((-16.6, -0.9), W),
    ]
    p = [P(*q) for q, _ in walls]
    y0, y1, y2 = 10.5, 19.8, 71.8
    ys = floors_of(y0, y2, 3.065)
    for (a, b), (_, k) in zip(edges(p), walls):
        L = math.dist(a, b)
        if k == "balcony":
            m.quad(a, b, y0, y2, "hat_balcony", floors=20)
            d.slabs(a, b, 0.5, L - 0.5, ys, 1.5)
        elif k == K:
            m.quad(a, b, y0, y2, "dark")
        else:
            m.quad(a, b, y0, y1, "hat_black", floors=3)
            m.quad(a, b, y1, y2, "hat_white", floors=17)
            if k == C:
                d.slabs(a, b, 0.3, L - 0.3, ys, 1.3)
    m.parapet(p, 71.2, y2, "white", 0.4, rim="white")
    # penthouse and plant level
    ph = box(-12.7, 12.3, -9.5, 17.0)
    m.block(ph, 71.2, 77.0, "hat_black", None, floors=2)
    m.block(ph, 77.0, 77.6, "white", "roof")
    m.block(box(-5.6, 12.0, -9.2, 16.7), 77.6, 82.8, "dark", "roof")
    for a, b, c, e in ((-2, 6, 8.5, 11), (-3, 6, -1, 3.5), (3, 7, -7, -4.5)):
        d.block(box(a, b, c, e), 82.8, 84.0, "white", "white")
    # slab over the pit, with the plaza at the point and its red hat
    tip = Polygon(
        [(-10.9, -29.3), (-5.5, -45.2), (0.0, -47.4), (14.1, -30.7), (5, -24)]
    )
    lid = unary_union([full, tip]).buffer(2.5, join_style=2)
    street = lambda x, z: round(-0.05 - 0.012 * x - 0.006 * z, 3)
    q = ring(lid)
    n = len(m.pos)
    m.cap(q, 0.0, "conc")
    for a, b in edges(q):
        m.quad(a, b, -2.0, 0.0, "conc")
    m.pos[n:] = [(x, street(x, z) if y == 0.0 else y, z) for x, y, z in m.pos[n:]]
    for a, b, h0, h1 in (
        (-3.0, 3.0, 1.2, 1.8),
        (-1.6, -1.0, 1.8, 5.4),
        (1.0, 1.6, 1.8, 5.0),
        (-1.6, 1.6, 5.4, 6.0),
    ):
        x0, z0 = -1.0, -38.5
        d.block(rect(x0 + a, x0 + b, z0 - 0.3, z0 + 0.3), h0, h1, "red", "red")
    d.block(rect(-2.2, 0.2, -39.5, -37.5), -1.0, 1.2, "conc", "conc")
    s.clear = [ring(full), ring(tip)]
    s.margin = 0.8
    return s


# industry ----------------------------------------------------------------------------------------
def terminal():
    s = Site("grain_terminal", 18, "Edmonton Grain Terminal", 53.584505, -113.547973)
    m = s.base
    # silo bank: a flat-topped core with a row of round silos along each side and across the north end
    m.block(rect(-14, 14.5, -24, 54), DOWN, 32.2, "conc", "conc")
    for i in range(10):
        z = -20 + 8.1 * i
        for x, a0 in ((14.5, -90), (-14.0, 90)):
            m.cyl(x, z + 0.05, 4.0, DOWN, 28.4, "conc", 6, a0, a0 + 180)
    for i in range(4):
        m.cyl(-10.4 + 7.1 * i, 54, 3.5, DOWN, 31.0, "conc", 6, 0, 180)
    m.block(rect(-3, 3, -24, 52), 32.2, 34.2, "beige", "roof")
    # headhouse, its lower north step, the shed to the south and the annexe on the east
    m.block(rect(-18.5, 17.0, -48, -28), DOWN, 52.6, "headhouse", floors=9)
    m.block(rect(-16, 16, -28, -24), DOWN, 44.0, "conc", "roof")
    m.block(rect(-14, -7, -41, -34), 52.6, 58.6, "conc", "roofd")
    m.block(rect(2, 12, -43, -36), 52.6, 55.0, "conc", "roofd")
    m.block(rect(-18.0, 16.0, -52.5, -48), DOWN, 24.0, "conc")
    m.block(rect(-22.0, 15.0, -60, -52.5), DOWN, 15.0, "steel", "roofd")
    m.block(rect(17.0, 26.5, -43, -27), DOWN, 9.0, "steel", "roofd")
    m.block(rect(-22.5, -18.5, -45, -28), DOWN, 31.0, "conc")
    s.clear = [s.plan("terminal"), rect(-22.5, 27, -60, -24)]
    return s


def refinery():
    """Strathcona Refinery process units (ranks 30 and 34), in place of the long shed the sim draws from the OpenStreetMap outline."""
    s = Site(
        "refinery_units",
        30,
        "Strathcona Refinery process units (ranks 30 and 34)",
        53.5317,
        -113.3648,
    )
    m, d = s.base, s.detail
    m.block(rect(-134, 118, 14, 31), DOWN, 18.5, "rack", "steel", floors=3)
    m.block(rect(-29, -15, -58, 14), DOWN, 21.0, "rack", "steel", floors=4)
    m.block(rect(-29, -15, 31, 88), DOWN, 21.0, "rack", "steel", floors=4)
    # reactor and regenerator structures
    m.block(rect(-54, -44, -16, -5), DOWN, 47.0, "rack", "steel", floors=9)
    m.block(rect(-65, -56, -2, 8), DOWN, 42.0, "rack", "steel", floors=8)
    m.block(rect(-61, -52, -26, -17), DOWN, 41.0, "rack", "steel", floors=8)
    m.block(rect(-31, -29, 14, 14.5), 18.5, 21.0, "steel")
    m.block(rect(92, 104, 52, 63), DOWN, 28.0, "rack", "steel", floors=5)
    m.block(rect(-122, -98, -34, -24), DOWN, 10.0, "steel", "roof")
    m.block(rect(-146, -128, -18, -8), DOWN, 9.0, "steel", "roof")
    m.block(rect(108, 148, -45, -28), DOWN, 8.5, "steel", "roof")
    cols = [
        (54, 10.5, 2.2, 68.9),
        (112, 43, 2.0, 73.1),
        (131, 12, 2.0, 71.0),
        (112, 3, 1.9, 57.2),
        (-73, -7, 2.0, 63.2),
        (-49, -10, 3.2, 53.8),
        (-24, 8, 3.0, 37.7),
        (68, 6, 1.6, 41),
        (82, 9, 1.5, 34),
        (96, 7, 1.7, 46),
        (-92, 9, 1.6, 38),
        (-106, 36, 1.7, 33),
        (36, 36, 1.6, 36),
        (150, 18, 1.5, 32),
    ]
    for x, z, r, h in cols:
        m.cyl(x, z, r, DOWN, h, "column", 8 if h > 50 else 6)
        for k in (0.35, 0.6, 0.82, 0.96):  # ladder platforms
            y = round(h * k, 1)
            if y > 20:
                d.cyl(x, z, r + 1.2, y, y + 0.25, "steel", 8)
                d.cyl(x, z, r + 1.2, y + 0.25, y + 1.3, "rail", 8, top=False)
    for x, z, r, h in (
        (-40, 48, 6.5, 12),
        (-58, 46, 5.5, 11),
        (22, 60, 8, 13),
        (44, 60, 8, 13),
        (66, 62, 6, 10),
        (124, -14, 5, 9),
        (60, -14, 5, 9),
        (76, -14, 5, 9),
    ):
        (m if r > 5 else d).cyl(x, z, r, DOWN, h, "white", 8 if r > 5 else 12)
    for i in range(9):  # heat exchangers and drums along the main rack
        x = -122 + 26 * i
        if not -40 < x < -10:
            d.box(x, x + 12, 34, 37, DOWN, 5.5, "pipe")
            d.box(x + 2, x + 14, 4, 7, 2.5, 6.0, "column")
    for i in range(6):
        d.box(
            -134,
            118,
            15 + 2.6 * i,
            15.7 + 2.6 * i,
            18.5,
            19.3,
            "pipe" if i % 2 else "white",
        )
        d.box(
            -28.4 + 2.2 * i,
            -27.7 + 2.2 * i,
            -58,
            14,
            21.0,
            21.8,
            "pipe" if i % 2 else "white",
        )
    s.clear = [s.plan("refinery")]
    s.ground = s.plan("refinery")
    return s


SITES = [
    stantec,
    jw,
    edmonton_tower,
    encore,
    lambda: northbank(
        "northbank_north", 7, "Northbank, north tower", "northbank_n", 92.4, 99.6
    ),
    lambda: northbank(
        "northbank_south", 15, "Northbank, south tower", "northbank_s", 80.4, 87.5
    ),
    glenora,
    hat,
    terminal,
    refinery,
    capilano,
    lambda: callingwood(
        "callingwood_north",
        39,
        "Apartments on 69 Avenue, north",
        "callingwood_a",
        53.5035485,
        -113.6235651,
        19,
    ),
    lambda: callingwood(
        "callingwood_mid",
        46,
        "Apartments on 69 Avenue, middle",
        "callingwood_b",
        53.5028583,
        -113.6235086,
        10,
    ),
    lambda: callingwood(
        "callingwood_south",
        45,
        "Apartments on 69 Avenue, south",
        "callingwood_c",
        53.5022313,
        -113.6238410,
        0,
    ),
    longman,
    lambda: meadowlark(
        "meadowlark_north",
        41,
        "Meadowlark towers, north",
        53.5213162,
        -113.6081958,
        False,
    ),
    lambda: meadowlark(
        "meadowlark_south",
        47,
        "Meadowlark towers, south",
        53.5208185,
        -113.6082073,
        True,
    ),
]


def main():
    B.write_textures()
    objs, polys = [], []
    for f in SITES:
        s = f()
        name = "edmbld_" + s.key
        lights = [lamp(s.base, *p) for p in s.lamps]
        guid = B.save(name, s.base, s.detail)
        for at in lights:
            red_flash(name, at)
        print(
            f"{s.rank:>3} {s.key:<20} LOD0 {len(s.base.pos) + len(s.detail.pos):>6}  last {len(s.base.pos):>4}  top {max(p[1] for p in s.base.pos):.1f} m"
        )
        objs.append(
            f'\t<!-- rank {s.rank}: {s.title} ({name}) -->\n\t<SceneryObject lat="{s.lat:.8f}" lon="{s.lon:.8f}" alt="{s.alt or 0:.3f}" pitch="0.000000" bank="0.000000" heading="0.000000" imageComplexity="VERY_SPARSE" altitudeIsAgl="{'TRUE' if s.alt is None else 'FALSE'}" snapToGround="FALSE" snapToNormal="FALSE">\n'
            f'\t\t<LibraryObject name="{guid}" scale="1.000000"/>\n\t</SceneryObject>'
        )
        g = unary_union(
            [Polygon(p).buffer(s.margin, join_style=2) for p in s.clear]
        ).simplify(0.3)
        for i, q in enumerate(g.geoms if isinstance(g, MultiPolygon) else [g]):
            polys.append(
                polygon_xml(
                    f"{s.title} exclusion",
                    0.0,
                    [s.ll(x, z) for x, z in B.ccw(list(q.exterior.coords)[:-1])],
                    f"{name}_{i}",
                )
            )
    m, name = B.Mesh(), "edmbld_red_light"
    at = lamp(m, 0.0, 0.0, 0.0, foot=8.0)  # some roofs are sunk behind a rim
    guid = B.save(name, m, B.Mesh())
    red_flash(name, at)
    lights = [(r, t, la, lo, alt, guid) for r, t, la, lo, alt in ROOFS]
    m, bulbs, lat, lon, alt = telus_trees()
    name = "edmbld_telus_trees"
    guid = B.save(name, m, B.Mesh())
    for i, (colour, at) in enumerate(bulbs.items()):
        add_flash(
            B.MODELLIB / name,
            name,
            [(-x, y, z) for x, y, z in at],  # models are mirrored when written
            color=TREE_COLOURS[colour],
            intensity=6000.0,
            per_minute=60.0 / TREE_CYCLE,
            seconds=TREE_CYCLE / 2,
            phase=TREE_CYCLE * i / 3,
        )
    print("TELUS trees:", {k: len(v) for k, v in bulbs.items()}, "bulbs")
    objs.append(
        f'\t<!-- TELUS Christmas trees on ATB Place ({name}) -->\n\t<SceneryObject lat="{lat:.8f}" lon="{lon:.8f}" alt="{alt:.3f}" pitch="0.000000" bank="0.000000" heading="0.000000" imageComplexity="VERY_SPARSE" altitudeIsAgl="FALSE" snapToGround="FALSE" snapToNormal="FALSE">\n'
        f'\t\t<LibraryObject name="{guid}" scale="1.000000"/>\n\t</SceneryObject>'
    )
    for rank, title, lat, lon, alt, guid in lights:
        objs.append(
            f'\t<!-- rank {rank}: red light on {title} -->\n\t<SceneryObject lat="{lat:.8f}" lon="{lon:.8f}" alt="{alt:.3f}" pitch="0.000000" bank="0.000000" heading="0.000000" imageComplexity="VERY_SPARSE" altitudeIsAgl="FALSE" snapToGround="FALSE" snapToNormal="FALSE">\n'
            f'\t\t<LibraryObject name="{guid}" scale="1.000000"/>\n\t</SceneryObject>'
        )
    SCENERY.parent.mkdir(parents=True, exist_ok=True)
    SCENERY.write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<FSData version="9.0">\n\t<!-- generated by scenery-edmonton-buildings/tools/gen_buildings.py -->\n'
        + "\n".join(objs + polys)
        + "\n</FSData>\n",
        encoding="utf-8",
        newline="\n",
    )


if __name__ == "__main__":
    main()
