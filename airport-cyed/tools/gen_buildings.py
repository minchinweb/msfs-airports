"""Generate Namao's hangars, towers and nose dock as flat-colour glTF models.
    python -I airport-cyed/tools/gen_buildings.py
Run gen_cyed.py afterwards; it writes the placements.

Outlines: Esri imagery for what still stands, the 1957 Department of Transport plan for what is gone.  Heights: 2018 LiDAR
for what still stands.  Colours: the 2011 Commons photos of the south hangar and its tower.  What is guessed is listed in
docs/cyed/STATUS.md.  Coordinates are the local frame of cyed.py; wall "f" faces the frame's heading (north unless given).
"""

import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cyed as c  # noqa: E402

gp = c.gp
SKIRT = -1.2  # walls run this far into the ground
# BQ: the federal topo map 83H/11 (1977 data) marks two masts and a building here (docs/cyed/STATUS.md).  The masts are fitted
# to the fenced lot that is still there, 5 to 10 m from the map's symbols.  gen_cyed.py puts the signal midway between them.
BQ_LATLON = 53.587666, -113.294432
BQ_HUT_LATLON = 53.588478, -113.294487
BQ_SPAN = 66.0  # m between the masts, north to south
SKYBLUE = 21  # H28's blue-grey, nearest to the squadron badge's field


def local(la, lo):
    return (lo - c.LON0) * c.KX, (la - c.LAT0) * c.KY


class Site:
    """One model: origin (x, y), frame heading, and the footprints (x0, x1, z0, z1) of its blocks."""

    def __init__(self, title, x, y, hdg=0.0):
        self.title, self.x, self.y, self.hdg = title, x, y, hdg
        self.m, self.rects = c.Mesh(), []

    def block(self, x0, x1, z0, z1, h, wall, roof=c.ROOFGREY, base=0.0, foot=True):
        """Flat-roofed block with a thin proud roof edge and, if base > 0, a darker base course."""
        m = self.m
        m.box(x0, x1, SKIRT, h, z0, z1, wall, top=False)
        m.box(
            x0 - 0.15, x1 + 0.15, h, h + 0.35, z0 - 0.15, z1 + 0.15, roof, bottom=True
        )
        if base:
            m.box(x0 - 0.06, x1 + 0.06, SKIRT, base, z0 - 0.06, z1 + 0.06, c.BASE)
        if foot:
            self.rects.append((x0, x1, z0, z1))

    def face(self, side, at):
        """Wall plane: side e/w/n/s of the frame at x or z = at; `along` runs with +x or +z."""
        return {
            "e": gp.face("x", at, 1),
            "w": gp.face("x", at, -1),
            "n": gp.face("z", at, 1),
            "s": gp.face("z", at, -1),
        }[side]

    def doors(self, side, at, a0, a1, h, leaves, sw=c.DOORBLUE):
        """Sliding hangar doors a0..a1 along the wall: leaves split by ribs, a header rail and a lit window strip."""
        f = self.face(side, at)
        self.m.panel(f, a0, a1, 0.0, h, 0.12, sw)
        for k in range(leaves + 1):
            b = min(max(a0 + (a1 - a0) * k / leaves, a0 + 0.12), a1 - 0.12)
            self.m.panel(f, b - 0.12, b + 0.12, 0.1, h - 0.1, 0.2, c.BASE)
        self.m.panel(f, a0 - 0.6, a1 + 0.6, h, h + 0.5, 0.3, gp.GREY)
        w = (a1 - a0) / leaves
        for k in range(leaves):
            b = a0 + w * k
            self.m.panel(
                f, b + 0.22 * w, b + 0.78 * w, h * 0.55, h * 0.7, 0.16, gp.GLASS, True
            )

    def strip(self, side, at, a0, a1, y0, y1, n, frame=gp.WHITE):
        """n windows spread evenly over a0..a1."""
        w = (a1 - a0) / n
        for k in range(n):
            b = a0 + w * k
            self.m.window(
                self.face(side, at), b + 0.2 * w, b + 0.8 * w, y0, y1, frame, 3
            )


FONT = (
    "C:/Windows/Fonts/LSANSD.TTF"  # Lucida Sans Demibold, close to the sign's lettering
)


def lettering(m, face, right, y0, runs, sw, fit=None, rows=16):
    """Flat lettering that ends at `right` along a wall.  runs: (text, capital height in metres); y0 is the baseline; `fit`
    squeezes it to that width.

    `face`'s "along" must be the reader's left-to-right.  Each line of a letter is cut into `rows` bands of trapezoids.
    """
    from PIL import Image, ImageDraw, ImageFont

    font = ImageFont.truetype(FONT, 200)
    cap = -font.getbbox("H", anchor="ls")[1]
    width = sum(font.getlength(t) * h / cap for t, h in runs)
    o, t, n = face
    squeeze = (fit or width) / width
    x = right - width * squeeze
    for text, h in runs:
        k = h / cap  # metres per pixel, up; `e` across
        e = k * squeeze
        w = int(font.getlength(text)) + 8
        im = Image.new("1", (w, 2 * cap))
        ImageDraw.Draw(im).text((0, cap + 6), text, fill=1, font=font, anchor="ls")
        px = im.load()

        def spans(row):
            out, on = [], None
            for i in range(w):
                if px[i, row] and on is None:
                    on = i
                elif not px[i, row] and on is not None:
                    out.append((on, i))
                    on = None
            return out

        for j in range(rows * 4 // 3):  # on below the line, for the tail of a Q
            a, c_ = 6 + cap * j / rows, 6 + cap * (j + 1) / rows
            hi, lo = spans(int(a + 1)), spans(int(c_ - 1))
            if len(hi) != len(lo) or any(
                abs(p - q) > 0.6 * cap / rows + 3
                for u, v in zip(hi, lo)
                for p, q in zip(u, v)
            ):  # a stroke starts, ends or joins in this band
                hi = lo = spans(int((a + c_) / 2))
            for (a0, a1), (b0, b1) in zip(hi, lo):
                yt, yb = y0 + (6 + cap - a) * k, y0 + (6 + cap - c_) * k
                q = [
                    (x + b0 * e, yb),
                    (x + b1 * e, yb),
                    (x + a1 * e, yt),
                    (x + a0 * e, yt),
                ]
                m.poly_out(
                    [
                        tuple(
                            o[i] + t[i] * s + (y if i == 1 else 0.0) for i in range(3)
                        )
                        for s, y in q
                    ],
                    sw,
                    n,
                )
        x += font.getlength(text) * e


def disc(m, face, a, y, r, sw, n=24):
    o, t, out = face
    ang = [2 * math.pi * i / n for i in range(n)]
    pts = [(a + r * math.cos(g), y + r * math.sin(g)) for g in ang]
    m.poly_out(
        [
            tuple(o[i] + t[i] * s + (h if i == 1 else 0.0) for i in range(3))
            for s, h in pts
        ],
        sw,
        out,
    )


def squadron_sign(s, west, south):
    """408 Squadron's entrance front as in the 2011 photo: lettering, badge, windows, louvres and canopy, measured from the
    block's south corner (`south`) on its height.  The badge is simplified: its goose is left out.
    """
    m = s.m

    def f(off):  # the reader stands to the west, so "along" runs from north to south
        return (west - off, 0.0, 0.0), (0.0, 0.0, -1.0), (-1.0, 0.0, 0.0)

    right = -(south + 5.3)
    big, small = 1.15, 0.86
    runs = [
        ("W", big),
        ("ELCOME", small),
        ("  TO  ", small),
        ("408 ", small),
        ("S", big),
        ("QUADRON", small),
    ]
    lettering(m, f(0.12), right, 7.6, runs, c.BLACK, fit=14.5)
    badge = -(south + 25.7)
    m.panel(f(0.05), badge - 1.2, badge + 1.2, 8.2, 10.6, 0.08, c.BASE)
    disc(m, f(0.15), badge, 9.4, 1.05, gp.WHITE)
    disc(m, f(0.17), badge, 9.4, 0.95, SKYBLUE)
    lettering(m, f(0.19), badge + 0.62, 9.15, [("408", 0.5)], c.BLACK, rows=8)
    side = s.face("w", west - 0.05)
    for a in (1.3, 3.5, 22.2, 49.8, 58.0, 66.0):  # windows
        m.window(side, south + a - 0.8, south + a + 0.8, 7.7, 9.0, gp.GREY, 1)
    for k in range(4):  # louvres under the roof edge
        m.panel(
            side,
            south + 28.6 + 1.65 * k,
            south + 30.15 + 1.65 * k,
            9.9,
            11.1,
            0.06,
            gp.GREY,
        )
    m.box(
        west - 4.2,
        west - 0.1,
        3.0,
        4.6,
        south + 7.7,
        south + 24.0,
        c.DOORBLUE,
        bottom=True,
    )
    m.door(side, south + 19.8, south + 21.8, 2.3)


def ring(r, y, n=8, turn=0.5):
    a = [2 * math.pi * (i + turn) / n for i in range(n)]
    return [(r * math.cos(t), y, r * math.sin(t)) for t in a]


def drum(m, x, z, levels, sw, glow=False):
    """Eight-sided shaft through (radius, height) levels."""
    for (r0, y0), (r1, y1) in zip(levels, levels[1:]):
        a, b = ring(r0, y0), ring(r1, y1)
        for i in range(8):
            j = (i + 1) % 8
            t = 2 * math.pi * (i + 1) / 8
            q = [(p[0] + x, p[1], p[2] + z) for p in (a[i], a[j], b[j], b[i])]
            m.poly_out(q, sw, (math.cos(t), 0, math.sin(t)), glow)


def cap(m, x, z, r, y, sw, up=1):
    m.poly_out([(p[0] + x, y, p[2] + z) for p in ring(r, y)], sw, (0, up, 0))


def tower_cab(m, x, z, r, floor, glass, masts):
    """Walkway, sloped glazing, roof and aerials on a shaft of radius r; returns the roof height."""
    drum(m, x, z, [(r, SKIRT), (r, floor)], c.WHITEMETAL)
    drum(m, x, z, [(r + 1.2, floor), (r + 1.2, floor + 0.35)], c.CONCRETE)
    cap(m, x, z, r + 1.2, floor + 0.35, c.CONCRETE)
    cap(m, x, z, r + 1.2, floor, c.CONCRETE, -1)
    for y in (floor + 0.9, floor + 1.4):  # handrail
        p = ring(r + 1.1, y)
        for i in range(8):
            a, b = p[i], p[(i + 1) % 8]
            m.strut((a[0] + x, y, a[2] + z), (b[0] + x, y, b[2] + z), 0.04, c.BASE)
    s = floor + 0.35
    drum(m, x, z, [(r - 0.1, s), (r - 0.1, s + 1.0)], c.WHITEMETAL)
    drum(m, x, z, [(r - 0.1, s + 1.0), (r + 0.45, s + 1.0 + glass)], gp.GLASS, True)
    top = s + 1.0 + glass
    lo, hi = ring(r - 0.05, s + 1.0), ring(r + 0.5, top)
    for a, b in zip(lo, hi):  # mullions at the corners
        m.strut(
            (a[0] + x, a[1], a[2] + z), (b[0] + x, b[1], b[2] + z), 0.09, c.WHITEMETAL
        )
    drum(m, x, z, [(r + 0.7, top), (r + 0.7, top + 0.9)], c.WHITEMETAL)
    cap(m, x, z, r + 0.7, top, c.WHITEMETAL, -1)
    cap(m, x, z, r + 0.7, top + 0.9, c.ROOFGREY)
    for p in ring(r + 0.4, 0)[:: max(1, 8 // masts)]:
        m.strut(
            (p[0] + x, top + 0.8, p[2] + z),
            (p[0] + x, top + 4.0, p[2] + z),
            0.06,
            c.BLACK,
        )
    return top + 0.9


def double_hangar():
    """The big wartime hangar: two halls side by side, doors at both ends, office annex along the ramp.  93 x 126 m and
    16.4 m high; the army's later extensions at both ends are left off."""
    s = Site("Hangar 1, the 1940s double hangar", -152.5, 485.0)
    w, d, h = 46.5, 63.0, 16.4
    s.block(-w, w, -d, d, h, c.OLDWALL, base=1.5)
    s.block(w, w + 13, -46, 46, 6.5, c.OLDWALL, base=1.0)
    for side, at in (("n", d), ("s", -d)):
        for a in (-24.5, 24.5):
            s.doors(side, at, a - 19, a + 19, 11.5, 8)
        z0, z1 = (d, d + 4) if side == "n" else (-d - 4, -d)
        s.block(-4.5, 4.5, z0, z1, 13.0, c.OLDWALL)  # the notch on the 1957 plan
    for y in (1.6, 4.4):
        s.strip("e", w + 13, -44, 44, y, y + 1.3, 14)
    s.strip("w", -w, -58, 58, 2.0, 4.0, 14)
    s.strip("w", -w, -58, 58, 11.0, 13.4, 14)
    s.strip("e", w, -58, 58, 11.0, 13.4, 14)
    return s


def single_hangar(title, y):
    """One of the two 49 x 66 m hangars on the 1957 plan, now gone.  Height, roof and doors are assumed."""
    s = Site(title, -117.5, y)
    m, w, d, eave, rise = s.m, 21.5, 33.0, 10.5, 4.0
    m.box(-w, w, SKIRT, eave, -d, d, c.OLDWALL, top=False)
    m.box(-w - 0.06, w + 0.06, SKIRT, 1.2, -d - 0.06, d + 0.06, c.BASE)
    m.gable_ns(-w - 0.4, w + 0.4, eave, rise, -d - 0.3, d + 0.3, c.ROOFGREY, c.OLDWALL)
    s.rects.append((-w, w, -d, d))
    s.block(w, w + 5, -d + 1, d - 1, 4.0, c.OLDWALL)
    for side, at in (("n", d), ("s", -d)):
        s.doors(side, at, -17, 17, 8.5, 6)
    s.strip("e", w + 5, -30, 30, 1.4, 2.8, 10)
    s.strip("e", w, -30, 30, 6.4, 8.6, 10)
    s.strip("w", -w, -30, 30, 3.0, 5.0, 10)
    return s


def south_hangar():
    """The later hangar line with the control tower in its face (408 Squadron's in the 2011 photos)."""
    s = Site("South hangar line and control tower", -73.0, -66.0)
    X, Y = -73.0, -66.0
    # x0, x1, y0, y1, height; from the roof edges on the imagery
    blocks = {
        "N": (-92, -47, 24, 55, 12.0),
        "B": (-97, -46.4, -18, 24, 12.6),
        "C": (-98, -46, -100, -18, 12.2),
        "D": (-99, -47.5, -187, -100, 9.6),
        "W": (-160, -97, -6, 44, 14.0),
    }
    for k, (x0, x1, y0, y1, h) in blocks.items():
        wall = c.WHITEMETAL if k == "W" else c.PALEWALL
        s.block(x0 - X, x1 - X, y0 - Y, y1 - Y, h, wall, base=2.4)
    for k, y0, y1, h, n in (
        ("N", 28, 51, 8.5, 5),
        ("B", -13, 20, 8.5, 6),
        ("C", -52, -24, 8.5, 6),
        ("D", -128, -106, 6.5, 4),
        ("D", -158, -136, 6.5, 4),
    ):
        s.doors("e", blocks[k][1] - X + 0.06, y0 - Y, y1 - Y, h, n)
    west = (
        -99.0 - X
    )  # landside, white cladding: offices, canopy and the low wing's ribbon windows
    s.m.panel(
        s.face("w", -98 - X - 0.06), -100 - Y, -18.2 - Y, 2.4, 12.1, 0.05, c.WHITEMETAL
    )
    s.m.panel(
        s.face("w", west - 0.06), -186.8 - Y, -100.2 - Y, 2.4, 9.5, 0.05, c.WHITEMETAL
    )
    squadron_sign(s, -98 - X - 0.11, -100 - Y)
    s.strip("w", west - 0.12, -184 - Y, -104 - Y, 5.6, 6.6, 10)
    for x, y, r, h in (
        (-70, -40, 2.5, 12.2),
        (-75, 5, 3.0, 12.6),
        (-60, -150, 3.5, 9.6),
    ):
        s.m.box(x - X - r, x - X + r, h + 0.3, h + 2.3, y - Y - r, y - Y + r, gp.GREY)
    tower_cab(s.m, -46.5 - X, -90.0 - Y, 3.9, 17.2, 2.4, 8)
    return s


def midfield_tower():
    """The separate tower the 1978 guide marks between the runways.  Site from its paved pad and access road; the building
    itself is a generic 1950s RCAF one, because no picture was found."""
    s = Site("Midfield control tower (form assumed)", 1138.0, -312.0, 45.0)
    s.block(-7, 7, -6, 6, 7.0, gp.WHITE, base=0.8)
    s.block(-4.2, 4.2, -4.2, 4.2, 10.4, gp.WHITE, foot=False)
    tower_cab(s.m, 0, 0, 3.6, 11.0, 2.2, 4)
    for side, at, a in (("n", 6, 7), ("s", -6, 7), ("e", 7, 6), ("w", -7, 6)):
        for y in (1.2, 4.5):
            s.strip(side, at, -a + 0.6, a - 0.6, y, y + 1.4, 3)
    return s


def nose_dock():
    """Strategic Air Command's nose dock: a deep-gabled shed open to the ramp on the north-east.  LiDAR: 11.8 m at the
    sides, 14.9 m at the ridge, with a low lean-to behind."""
    s = Site("SAC nose dock", 1848.0, -1163.0, 45.0)
    m, w, d, eave = s.m, 20.0, 9.5, 11.6
    m.gable_ns(-w - 0.3, w + 0.3, eave, 3.2, -d, d + 2.0, c.ROOFGREY, c.WHITEMETAL)
    m.box(-w, -w + 0.5, SKIRT, eave, -d, d, c.WHITEMETAL)
    m.box(w - 0.5, w, SKIRT, eave, -d, d, c.WHITEMETAL)
    m.box(-w + 0.5, w - 0.5, SKIRT, eave, -d, -d + 0.5, c.WHITEMETAL)
    s.rects.append((-w, w, -d, d))
    for x0, x1 in (
        (-w, -w + 6),
        (w - 6, w),
    ):  # doors slid back either side of the opening
        m.box(x0, x1, SKIRT, eave - 0.3, d - 0.05, d + 0.35, c.DOORBLUE)
    s.block(-7, 7, -d - 8, -d, 8.0, c.WHITEMETAL)
    s.strip("w", -w, -7, 7, 3.0, 5.0, 3)
    s.strip("e", w, -7, 7, 3.0, 5.0, 3)
    return s


def readiness():
    """The low building beside the nose dock (62 x 97 m, 5.4 and 6.7 m)."""
    s = Site("South ramp support building", 1934.0, -1304.0, 45.0)
    s.block(-48.5, 16, -31, 31, 5.4, c.WHITEMETAL, base=1.0)
    s.block(16, 48.5, -31, 31, 6.7, c.WHITEMETAL, base=1.0)
    for a in (-40, -28, 24, 36):
        s.doors("n", 31.06, a - 3, a + 3, 4.0, 2)
    s.strip("n", 31, -20, 14, 1.6, 2.8, 6)
    s.strip("s", -31, -46, 14, 1.6, 2.8, 10)
    s.strip("w", -48.5, -28, 28, 1.6, 2.8, 8)
    s.strip("e", 48.5, -28, 28, 1.6, 2.8, 8)
    return s


def ndb_site(title, x, y):
    """EB's aerial, measured: a guyed white mast 13.5 m high (LiDAR 13.1 m), six 3 m spokes at its head, three guys anchored
    12.6 m out and a tuning cabinet 7.5 m to the east (Esri imagery).
    """
    s = Site(title, x, y)
    m, h = s.m, 13.5
    m.box(-0.5, 0.5, SKIRT, 0.3, -0.5, 0.5, c.CONCRETE)
    m.strut((0, 0.3, 0), (0, h, 0), 0.12, c.WHITEMETAL)
    for k in range(6):
        a = math.radians(15 + 60 * k)
        m.strut(
            (0, h - 0.1, 0),
            (3 * math.sin(a), h - 0.5, 3 * math.cos(a)),
            0.05,
            c.WHITEMETAL,
        )
    for brg in (46, 165, 285):
        a = math.radians(brg)
        p = 12.6 * math.sin(a), 12.6 * math.cos(a)
        m.strut((0, h - 0.6, 0), (p[0], 0.4, p[1]), 0.02, c.BASE)
        m.box(p[0] - 0.4, p[0] + 0.4, SKIRT, 0.4, p[1] - 0.4, p[1] + 0.4, c.CONCRETE)
    m.box(6.7, 7.7, SKIRT, 1.5, -2.6, -1.8, gp.GREY)
    s.rects.append((-8.0, 8.0, -8.0, 8.0))
    return s


def bq_aerial():
    """BQ's two masts with a T aerial strung between them.  Position and spacing from the map; the 20 m height, guys, wires
    and tuning cabinet are assumed."""
    s = Site("BQ masts and aerial (form assumed)", *local(*BQ_LATLON))
    m, h, half = s.m, 20.0, BQ_SPAN / 2
    for side in (-1, 1):  # south mast, north mast
        z = side * half
        m.box(-0.6, 0.6, SKIRT, 0.3, z - 0.6, z + 0.6, c.CONCRETE)
        m.strut((0, 0.3, z), (0, h, z), 0.15, c.WHITEMETAL)
        for brg in (0, 120, 240):  # one guy straight back from the aerial's pull
            a = math.radians(brg)
            x, w = 10 * math.sin(a), z + side * 10 * math.cos(a)
            for top in (h - 0.4, h / 2):
                m.strut((0, top, z), (x, 0.4, w), 0.02, c.BASE)
            m.box(x - 0.4, x + 0.4, SKIRT, 0.4, w - 0.4, w + 0.4, c.CONCRETE)
        s.rects.append((-3.0, 3.0, z - 3.0, z + 3.0))
    m.strut((0, h - 0.3, -half), (0, h - 1.3, 0), 0.02, c.BASE)
    m.strut((0, h - 1.3, 0), (0, h - 0.3, half), 0.02, c.BASE)
    m.strut((0, h - 1.3, 0), (0, 1.5, 0), 0.02, c.BASE)
    m.box(-0.6, 0.6, SKIRT, 1.5, -0.5, 0.5, gp.GREY)
    s.rects.append((-3.0, 3.0, -3.0, 3.0))
    return s


def bq_hut():
    """BQ's transmitter building.  Position from the map; size and look assumed."""
    s = Site("BQ transmitter hut (form assumed)", *local(*BQ_HUT_LATLON))
    m = s.m
    m.box(-2.5, 2.5, SKIRT, 2.6, -2.0, 2.0, c.WHITEMETAL, top=False)
    m.gable_ns(-2.7, 2.7, 2.6, 1.0, -2.2, 2.2, c.ROOFGREY, c.WHITEMETAL)
    m.door(s.face("s", -2.0), -0.5, 0.5, 2.0, lite=False)
    s.rects.append((-2.5, 2.5, -2.0, 2.0))
    return s


def sites():
    return [
        ("cyed_hangar1", double_hangar()),
        ("cyed_hangar2", single_hangar("Hangar 2 (gone; 1957 plan)", 268.0)),
        ("cyed_hangar3", single_hangar("Hangar 3 (gone; 1957 plan)", 143.5)),
        ("cyed_south_hangar", south_hangar()),
        ("cyed_midfield_tower", midfield_tower()),
        ("cyed_nose_dock", nose_dock()),
        ("cyed_support", readiness()),
        ("cyed_ndb_eb", ndb_site("EB aerial", 1154.1, -405.0)),
        ("cyed_ndb_bq", bq_aerial()),
        ("cyed_ndb_bq_hut", bq_hut()),
    ]


def outline(s, rect, grow=0.0):
    """A block's footprint in the local frame."""
    x0, x1, z0, z1 = rect
    a = math.radians(s.hdg)
    co, si = math.cos(a), math.sin(a)
    q = [
        (x0 - grow, z0 - grow),
        (x1 + grow, z0 - grow),
        (x1 + grow, z1 + grow),
        (x0 - grow, z1 + grow),
    ]
    return [(s.x + x * co + z * si, s.y - x * si + z * co) for x, z in q]


if __name__ == "__main__":
    c.write_palette()
    for name, s in sites():
        n = len(s.m.pos)
        s.m.save(name)
        print(name, n, "vertices")
