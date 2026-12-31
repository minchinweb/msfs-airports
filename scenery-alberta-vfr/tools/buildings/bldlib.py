"""Mesh, window textures and glTF writer for the Edmonton buildings package.

Walls are single quads with a tiled window texture (a few floors by a few bays), so a tower needs a few hundred vertices.  Balconies and
other small parts are in the first LOD only; the last LOD stays under 1,000 vertices, which MSFS 2024 never holds back (see CLAUDE.md).
Meshes are built in metres east (x), up (y), north (z) and mirrored once when written: the sim puts model +X to the west.
"""

import json
import math
from pathlib import Path
import random
import struct
import uuid

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
MODELLIB = ROOT / "PackageSources" / "edmonton-buildings" / "modelLib"
# Written into every model. It is the script's old path, kept so that a model made again stays byte-identical.
GENERATOR = "scenery-edmonton-buildings/tools/bldlib.py"
NS = uuid.UUID("5d0c6c7e-0c1d-4a53-9b6e-0c7d00000005")

# The sim shows flat colours much brighter than their values (52 comes out near 130), so these are dark on purpose.
FLAT = dict(
    roof=(84, 84, 82),
    roofd=(50, 50, 50),
    conc=(118, 112, 100),
    white=(118, 118, 114),
    beige=(122, 110, 88),
    dark=(30, 31, 34),
    steel=(74, 78, 82),
    pipe=(104, 108, 110),
    column=(128, 130, 130),
    red=(120, 22, 24),
    slab=(112, 110, 104),
    glassd=(22, 32, 42),
    taupe=(80, 72, 64),
    cream=(112, 107, 94),
    rail=(58, 70, 80),
    gravel=(98, 92, 82),
)
FLAT_KEYS = list(FLAT)
LIT = (255, 214, 150)


# textures ----------------------------------------------------------------------------------------
class Tile:
    """cols x rows cells; draw() paints one cell and returns the rectangles that can be lit at night."""

    def __init__(self, bay, cols, rows, size, draw, rough=0.85, lit=0.0):
        self.bay, self.cols, self.rows, self.size, self.draw, self.rough, self.lit = (
            bay,
            cols,
            rows,
            size,
            draw,
            rough,
            lit,
        )


def jit(rnd, c, d):
    k = rnd.uniform(-d, d)
    return tuple(max(0, min(255, int(v + k))) for v in c)


def curtain(
    glass,
    spandrel,
    mull,
    pale=None,
    pale_p=0.0,
    var=6,
    mw=0.06,
    sp=0.24,
    tone=(1, 1, 1),
):
    """Curtain wall: a spandrel strip at the floor line, glass above, thin mullions."""

    def draw(d, r, x, y, w, h):
        d.rectangle((x, y, x + w, y + h), fill=jit(r, glass, var))
        if r.random() < pale_p:
            d.rectangle(
                (x, y + h * 0.06, x + w, y + h * r.uniform(0.35, 0.65)),
                fill=jit(r, pale, 12),
            )
        d.rectangle((x, y + h * (1 - sp), x + w, y + h), fill=jit(r, spandrel, var / 2))
        d.rectangle((x, y, x + max(1, w * mw), y + h), fill=mull)
        d.rectangle((x, y + h - 1, x + w, y + h), fill=mull)
        return [(x + w * 0.1, y + h * 0.08, x + w * 0.95, y + h * (1 - sp) - 1)]

    return draw


def punched(wall, glass, wins, line=None, var=4, frame=None):
    """Solid wall with window openings: wins = [(x0, x1, y0, y1)] as fractions of the cell, y from the floor."""

    def draw(d, r, x, y, w, h):
        d.rectangle((x, y, x + w, y + h), fill=jit(r, wall, var))
        if line:
            d.rectangle((x, y + h - max(1, h * 0.06), x + w, y + h), fill=line)
        out = []
        for a, b, c, e in wins:
            q = (x + a * w, y + (1 - e) * h, x + b * w, y + (1 - c) * h)
            if frame:
                d.rectangle((q[0] - 1, q[1] - 1, q[2] + 1, q[3] + 1), fill=frame)
            d.rectangle(q, fill=jit(r, glass, 9))
            out.append(q)
        return out

    return draw


def balcony(slab, back, rail, post=None):
    """Recessed balconies: dark opening, slab edge at the floor line, railing above it."""

    def draw(d, r, x, y, w, h):
        d.rectangle((x, y, x + w, y + h), fill=jit(r, back, 7))
        q = (x + w * 0.12, y + h * 0.2, x + w * 0.88, y + h * 0.6)
        d.rectangle(q, fill=jit(r, (34, 44, 54), 10))
        d.rectangle((x, y + h * 0.56, x + w, y + h * 0.88), fill=jit(r, rail, 4))
        d.rectangle((x, y + h * 0.88, x + w, y + h), fill=slab)
        if post:
            d.rectangle((x, y, x + w * 0.07, y + h), fill=post)
        return [q]

    return draw


def lattice(d, r, x, y, w, h):
    """Process structure: steel frame with pipes, floors and dark gaps."""
    d.rectangle((x, y, x + w, y + h), fill=jit(r, (34, 35, 36), 5))
    for _ in range(3):
        yy = y + r.uniform(0.15, 0.8) * h
        d.rectangle(
            (x, yy, x + w, yy + r.uniform(2, 5)), fill=jit(r, (112, 114, 112), 14)
        )
    if r.random() < 0.5:
        xx = x + r.uniform(0.2, 0.7) * w
        d.rectangle((xx, y, xx + 5, y + h), fill=jit(r, (120, 122, 120), 12))
    d.rectangle((x, y + h - 4, x + w, y + h), fill=(76, 78, 80))
    d.rectangle((x, y, x + 3, y + h), fill=(76, 78, 80))
    return [(x + w * 0.45, y + h * 0.1, x + w * 0.55, y + h * 0.16)]


def bulbs(d, r, x, y, w, h):
    """String of light bulbs, one to a cell."""
    d.rectangle((x, y, x + w, y + h), fill=(60, 50, 40))
    q = (x + w * 0.1, y + h * 0.1, x + w * 0.9, y + h * 0.9)
    d.rectangle(q, fill=(200, 130, 60))
    return [q]


def zigzag(d, r, x, y, w, h):
    """Citizen on Jasper: grey panels, with white bands that outline blocks two bays wide and four floors high, staggered."""
    i, j = round(x / w), round(y / h)
    d.rectangle(
        (x, y, x + w, y + h),
        fill=jit(r, (62, 63, 68) if (i // 2 + j // 4) % 2 else (76, 77, 82), 3),
    )
    q = (x + w * 0.3, y + h * 0.16, x + w * 0.8, y + h * 0.74)
    d.rectangle(q, fill=jit(r, (38, 52, 60), 9))
    white = (186, 187, 188)
    if (j + 2 * (i // 2)) % 4 == 3:
        d.rectangle((x, y + h * 0.8, x + w, y + h), fill=white)
    if i % 2 == ((j + 2 * (i // 2)) // 4) % 2:
        d.rectangle((x, y, x + w * 0.2, y + h), fill=white)
    return [q]


BLUE, BLUES, BLUEM = (30, 52, 78), (38, 62, 88), (66, 84, 100)
TILES = {
    "ultima": Tile(
        1.5,
        16,
        8,
        512,
        curtain((40, 62, 80), (40, 47, 56), (38, 44, 52), (66, 88, 104), 0.25),
        0.22,
        0.25,
    ),
    "ultima_white": Tile(
        3.0,
        8,
        8,
        512,
        punched(
            (128, 132, 134),
            (44, 66, 84),
            [(0.1, 0.48, 0.12, 0.88), (0.54, 0.92, 0.12, 0.88)],
            (112, 116, 118),
            3,
        ),
        0.4,
        0.25,
    ),
    "ultima_balcony": Tile(
        3.2, 4, 8, 256, balcony((116, 116, 112), (30, 38, 48), (60, 76, 88)), 0.4, 0.25
    ),
    "ultima_brick": Tile(
        4.0,
        4,
        2,
        256,
        punched(
            (94, 50, 42),
            (36, 44, 52),
            [(0.12, 0.44, 0.22, 0.8), (0.56, 0.88, 0.22, 0.8)],
            (84, 45, 38),
            3,
            frame=(30, 32, 34),
        ),
        0.85,
        0.35,
    ),
    "enbridge": Tile(
        1.5,
        16,
        8,
        512,
        curtain((62, 86, 88), (36, 50, 54), (50, 64, 68), (86, 106, 104), 0.3, sp=0.22),
        0.16,
        0.35,
    ),
    "enbridge_west": Tile(
        1.5,
        16,
        8,
        512,
        curtain((44, 74, 94), (54, 82, 100), (60, 84, 98), (62, 92, 110), 0.15, sp=0.1),
        0.14,
        0.3,
    ),
    "enbridge_brick": Tile(
        3.4,
        6,
        3,
        512,
        punched(
            (116, 78, 54),
            (34, 42, 48),
            [(0.14, 0.46, 0.18, 0.84), (0.54, 0.86, 0.18, 0.84)],
            (134, 122, 98),
            4,
            frame=(134, 122, 98),
        ),
        0.9,
        0.3,
    ),
    "enbridge_stone": Tile(
        3.4,
        3,
        3,
        256,
        punched(
            (130, 121, 100),
            (40, 48, 54),
            [(0.14, 0.86, 0.18, 0.84)],
            (118, 109, 90),
            3,
            frame=(104, 96, 80),
        ),
        0.9,
        0.3,
    ),
    "fox": Tile(
        3.2,
        8,
        8,
        512,
        punched(
            (136, 132, 118),
            (40, 50, 62),
            [(0.3, 0.74, 0.32, 0.78)],
            (128, 124, 110),
            2,
            frame=(150, 148, 138),
        ),
        0.85,
        0.25,
    ),
    "fox_balcony": Tile(
        3.4,
        4,
        8,
        256,
        balcony((146, 144, 134), (118, 114, 102), (128, 130, 126)),
        0.8,
        0.25,
    ),
    "fox_glass": Tile(
        1.5,
        8,
        8,
        256,
        curtain((34, 42, 52), (30, 36, 44), (62, 66, 70), (54, 64, 74), 0.15),
        0.25,
        0.15,
    ),
    "fox_brick": Tile(
        5.0,
        4,
        4,
        512,
        punched(
            (132, 96, 68),
            (32, 38, 44),
            [(0.12, 0.47, 0.14, 0.8), (0.53, 0.88, 0.14, 0.8)],
            (144, 128, 98),
            4,
            frame=(60, 52, 46),
        ),
        0.9,
        0.3,
    ),
    "shops": Tile(
        3.0,
        8,
        1,
        256,
        curtain(
            (36, 44, 50),
            (134, 126, 108),
            (110, 104, 92),
            (66, 74, 78),
            0.3,
            sp=0.2,
            mw=0.1,
        ),
        0.3,
        0.7,
    ),
    "citizen": Tile(2.0, 8, 8, 512, zigzag, 0.6, 0.25),
    "citizen_balcony": Tile(
        3.4, 4, 8, 256, balcony((172, 173, 174), (44, 46, 50), (40, 48, 54)), 0.5, 0.25
    ),
    "encore": Tile(
        1.5,
        16,
        8,
        512,
        curtain((40, 62, 88), (58, 78, 98), (70, 82, 94), (66, 88, 110), 0.2, sp=0.16),
        0.2,
        0.25,
    ),
    "encore_balcony": Tile(
        3.2, 4, 8, 256, balcony((130, 132, 130), (28, 38, 50), (60, 80, 96)), 0.4, 0.25
    ),
    "encore_podium": Tile(
        5.2,
        4,
        2,
        256,
        punched(
            (96, 50, 42),
            (34, 44, 54),
            [(0.14, 0.86, 0.06, 0.8)],
            (150, 144, 130),
            3,
            frame=(150, 144, 130),
        ),
        0.8,
        0.5,
    ),
    "bulbs": Tile(0.3, 1, 8, 64, bulbs, 0.6, 1.5),
    "stantec_office": Tile(
        1.5,
        16,
        8,
        512,
        curtain(BLUE, BLUES, (52, 72, 92), (62, 84, 104), 0.12),
        0.22,
        0.22,
    ),
    "stantec_res": Tile(
        1.6,
        16,
        8,
        512,
        curtain(
            (32, 54, 80), (54, 74, 94), (84, 100, 114), (58, 78, 98), 0.22, mw=0.12
        ),
        0.25,
        0.25,
    ),
    "stantec_corner": Tile(
        3.2, 4, 8, 256, balcony((112, 114, 112), (26, 34, 44), (52, 70, 86)), 0.5, 0.25
    ),
    "crown": Tile(
        1.6,
        16,
        2,
        256,
        curtain((66, 90, 112), (66, 90, 112), (110, 122, 130), mw=0.12, sp=0.05),
        0.2,
        0.0,
    ),
    "jw_hotel": Tile(
        1.5,
        16,
        8,
        512,
        curtain((36, 66, 100), (44, 76, 110), (54, 84, 114), (56, 88, 120), 0.1),
        0.2,
        0.3,
    ),
    "jw_res": Tile(
        1.7,
        16,
        8,
        512,
        curtain((34, 60, 90), (62, 86, 108), (48, 72, 96), (60, 84, 108), 0.2, sp=0.16),
        0.22,
        0.25,
    ),
    "jw_balcony": Tile(
        3.4, 4, 8, 256, balcony((104, 102, 92), (20, 28, 38), (44, 66, 88)), 0.4, 0.25
    ),
    "edmonton": Tile(
        1.5,
        16,
        8,
        512,
        curtain((28, 48, 64), (34, 56, 72), (64, 82, 92), (50, 72, 84), 0.28),
        0.22,
        0.2,
    ),
    "edmonton_podium": Tile(
        3.0,
        8,
        3,
        256,
        curtain(
            (34, 50, 62), (118, 118, 114), (92, 98, 100), (70, 86, 94), 0.2, sp=0.3
        ),
        0.3,
        0.4,
    ),
    "north_light": Tile(
        3.6,
        8,
        8,
        512,
        punched(
            (112, 106, 92),
            (26, 34, 42),
            [(0.2, 0.75, 0.28, 0.82)],
            (96, 90, 78),
            frame=(70, 70, 66),
        ),
        0.85,
        0.25,
    ),
    "north_dark": Tile(
        3.6,
        8,
        8,
        512,
        punched(
            (62, 55, 48),
            (28, 36, 44),
            [(0.12, 0.88, 0.2, 0.85)],
            (52, 46, 40),
            frame=(40, 38, 36),
        ),
        0.7,
        0.25,
    ),
    "north_balcony": Tile(
        3.6, 4, 8, 256, balcony((94, 90, 80), (28, 30, 34), (40, 48, 56)), 0.6, 0.25
    ),
    "glenora": Tile(
        1.5,
        16,
        8,
        512,
        curtain((18, 26, 36), (24, 32, 42), (40, 46, 54), (46, 58, 68), 0.12),
        0.2,
        0.25,
    ),
    "glenora_podium": Tile(
        1.8,
        16,
        2,
        512,
        curtain(
            (20, 30, 42),
            (28, 36, 46),
            (132, 134, 132),
            (44, 58, 70),
            0.1,
            mw=0.1,
            sp=0.12,
        ),
        0.2,
        0.4,
    ),
    "capilano": Tile(
        4.6,
        5,
        8,
        512,
        punched(
            (118, 118, 116),
            (24, 28, 32),
            [(0.68, 0.98, 0.42, 0.96), (0.68, 0.98, 0.0, 0.36)],
            None,
            2,
        ),
        0.8,
        0.2,
    ),
    "capilano_balcony": Tile(
        3.6,
        6,
        8,
        512,
        balcony((116, 116, 112), (34, 34, 36), (66, 68, 70), (112, 112, 108)),
        0.8,
        0.25,
    ),
    "calling_end": Tile(
        14.0,
        1,
        8,
        256,
        punched(
            (124, 110, 86),
            (28, 30, 32),
            [(0.3, 0.41, 0.35, 0.72), (0.56, 0.67, 0.35, 0.72)],
            (108, 95, 74),
            3,
        ),
        0.9,
        0.2,
    ),
    "calling_balcony": Tile(
        3.9,
        6,
        8,
        512,
        balcony((126, 112, 88), (40, 36, 32), (112, 100, 80), (128, 114, 90)),
        0.9,
        0.25,
    ),
    "meadow": Tile(
        6.0,
        3,
        8,
        256,
        punched(
            (122, 108, 78),
            (52, 64, 78),
            [(0.15, 0.9, 0.4, 0.68)],
            (108, 95, 68),
            4,
            frame=(130, 130, 126),
        ),
        0.9,
        0.25,
    ),
    "meadow_brick": Tile(
        4.0,
        4,
        8,
        256,
        punched(
            (88, 48, 36),
            (46, 54, 62),
            [(0.25, 0.75, 0.4, 0.68)],
            (78, 42, 32),
            4,
            frame=(128, 128, 124),
        ),
        0.9,
        0.2,
    ),
    "meadow_balcony": Tile(
        3.6,
        4,
        8,
        256,
        balcony((112, 102, 82), (36, 32, 30), (30, 38, 52), (116, 106, 86)),
        0.9,
        0.25,
    ),
    "longman": Tile(
        1.9,
        12,
        5,
        512,
        punched(
            (112, 106, 94), (30, 32, 34), [(0.36, 0.8, 0.22, 0.9)], (100, 94, 82), 3
        ),
        0.9,
        0.12,
    ),
    "headhouse": Tile(
        6.0,
        5,
        5,
        256,
        punched((126, 120, 104), (44, 48, 50), [(0.38, 0.62, 0.3, 0.75)], None, 3),
        0.95,
        0.04,
    ),
    "hat_white": Tile(
        3.0,
        8,
        8,
        512,
        punched(
            (110, 116, 112),
            (40, 52, 58),
            [(0.14, 0.49, 0.26, 0.84), (0.53, 0.88, 0.26, 0.84)],
            (88, 94, 92),
            3,
        ),
        0.45,
        0.25,
    ),
    "hat_black": Tile(
        1.5,
        16,
        4,
        512,
        curtain((26, 34, 42), (22, 26, 32), (44, 48, 54), (48, 58, 64), 0.12),
        0.25,
        0.25,
    ),
    "hat_balcony": Tile(
        3.0, 4, 8, 256, balcony((92, 94, 92), (20, 23, 27), (50, 60, 66)), 0.5, 0.25
    ),
    "rack": Tile(5.0, 6, 4, 512, lattice, 0.7, 0.35),
}
SIGNS = (
    "STANTEC",
    "EDMONTON TOWER",
    "JW MARRIOTT",
    "ENBRIDGE",
)  # one 512 x 64 row each in edmbld_signs.png


def sign_font(text):
    """Largest font that fits the row, and the text's box in it."""
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    for size in range(60, 10, -2):
        f = ImageFont.truetype("arialbd.ttf", size)
        b = d.textbbox((0, 0), text, font=f)
        if b[2] - b[0] < 490 and b[3] - b[1] < 46:
            return f, b


def _save(img, path, slot):
    img.save(path, optimize=True)
    Path(str(path) + ".xml").write_text(
        f"<BitmapConfiguration>\n\t<BitmapSlot>{slot}</BitmapSlot>\n</BitmapConfiguration>\n",
        newline="\n",
    )


def write_textures():
    folder = MODELLIB / "texture"
    folder.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (16 * 32, 32))
    for i, k in enumerate(FLAT_KEYS):
        img.paste(FLAT[k], (32 * i, 0, 32 * i + 32, 32))
    _save(img, folder / "edmbld_flat.png", "MTL_BITMAP_DECAL0")
    for name, t in TILES.items():
        r = random.Random(name)
        col, em = Image.new("RGB", (t.size, t.size)), Image.new("RGB", (t.size, t.size))
        dc, de = ImageDraw.Draw(col), ImageDraw.Draw(em)
        w, h = t.size / t.cols, t.size / t.rows
        for j in range(t.rows):
            run = False
            for i in range(t.cols):
                for q in t.draw(dc, r, i * w, j * h, w, h):
                    run = r.random() < (
                        0.55 if run else t.lit * 0.7
                    )  # lit windows come in short runs
                    if run:
                        de.rectangle(
                            q,
                            fill=jit(
                                r, tuple(int(c * r.uniform(0.45, 1)) for c in LIT), 8
                            ),
                        )
        _save(col, folder / f"edmbld_{name}.png", "MTL_BITMAP_DECAL0")
        if t.lit:
            _save(em, folder / f"edmbld_{name}_lit.png", "MTL_BITMAP_EMISSIVE")
    img = Image.new("RGB", (512, 256), (18, 28, 38))
    d = ImageDraw.Draw(img)
    for row, text in enumerate(SIGNS):
        f, b = sign_font(text)
        d.text(
            (256 - (b[2] + b[0]) / 2, row * 64 + 32 - (b[3] + b[1]) / 2),
            text,
            font=f,
            fill=(225, 228, 230),
        )
    _save(img, folder / "edmbld_signs.png", "MTL_BITMAP_DECAL0")
    lit = img.point(lambda v: 0 if v < 80 else v)
    _save(lit, folder / "edmbld_signs_lit.png", "MTL_BITMAP_EMISSIVE")


# mesh --------------------------------------------------------------------------------------------
def ccw(p):
    a = sum(q[0] * r[1] - r[0] * q[1] for q, r in zip(p, p[1:] + p[:1]))
    return list(p) if a > 0 else list(p)[::-1]


class Mesh:
    def __init__(self):
        self.pos, self.nrm, self.uv, self.tri = (
            [],
            [],
            [],
            [],
        )  # tri: (i, j, k, material)

    def face(self, pts, uvs, n, mat, tris=((0, 1, 2), (0, 2, 3))):
        """Points anticlockwise seen from outside; n: outward normal."""
        b = len(self.pos)
        self.pos += pts
        self.nrm += [n] * len(pts)
        self.uv += uvs
        self.tri += [(b + i, b + j, b + k, mat) for i, j, k in tris]

    def quad(self, a, b, y0, y1, mat, off=0.0, floors=None, y_top=None):
        """Wall a -> b with the building on its left.  mat: a tile name, or a flat colour."""
        L = math.dist(a, b)
        n = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L)
        p, q = ((k[0] + n[0] * off, k[1] + n[1] * off) for k in (a, b))
        if mat in TILES:
            t = TILES[mat]
            u = max(1, round(L / t.bay)) / t.cols
            v = (floors if floors else max(1, round((y1 - y0) / 3.2))) / t.rows
            uv = [(0, 0), (u, 0), (u, -v), (0, -v)]
        else:
            uv = [flat_uv(mat)] * 4
        self.face(
            [(p[0], y0, p[1]), (q[0], y0, q[1]), (q[0], y1, q[1]), (p[0], y1, p[1])],
            uv,
            (n[0], 0.0, n[1]),
            mat if mat in TILES else "flat",
            ((0, 2, 1), (0, 3, 2)),
        )

    def sign(self, a, b, y, text, width, off=0.25):
        """Lettering of the given width, centred on the wall a -> b with its middle at y."""
        L = math.dist(a, b)
        d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        n = (d[1], -d[0])
        _f, bb = sign_font(text)
        w = bb[2] - bb[0] + 16  # px of the row to show, 64 px high
        h = width * 64 / w / 2
        p, q = (
            (a[0] + d[0] * k + n[0] * off, a[1] + d[1] * k + n[1] * off)
            for k in (L / 2 - width / 2, L / 2 + width / 2)
        )
        r, u0, u1 = SIGNS.index(text), 0.5 - w / 1024, 0.5 + w / 1024
        self.face(
            [
                (p[0], y - h, p[1]),
                (q[0], y - h, q[1]),
                (q[0], y + h, q[1]),
                (p[0], y + h, p[1]),
            ],
            [(u0, (r + 1) / 4), (u1, (r + 1) / 4), (u1, r / 4), (u0, r / 4)],
            (n[0], 0.0, n[1]),
            "signs",
            ((0, 2, 1), (0, 3, 2)),
        )

    def cap(self, pts, y, mat, up=True):
        from shapely import constrained_delaunay_triangles
        from shapely.geometry import Polygon

        P = pts if isinstance(pts, Polygon) else Polygon(pts)
        v = list(P.exterior.coords)[:-1] + [
            q for r in P.interiors for q in list(r.coords)[:-1]
        ]
        at = {q: i for i, q in enumerate(v)}
        tris = []
        for t in constrained_delaunay_triangles(P).geoms:
            i, j, k = (at[q] for q in ccw(list(t.exterior.coords)[:3]))
            tris.append((i, k, j) if up else (i, j, k))
        self.face(
            [(x, y, z) for x, z in v],
            [flat_uv(mat)] * len(v),
            (0.0, 1.0 if up else -1.0, 0.0),
            "flat",
            tris,
        )

    def block(self, pts, y0, y1, mat, roof="roof", floors=None, skip=()):
        """Extruded plan.  mat: a tile name or a flat colour; roof None: no top; skip: edges with no wall (hidden by another part)."""
        pts = ccw(pts)
        for i, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1])):
            if i not in skip:
                self.quad(a, b, y0, y1, mat, floors=floors)
        if roof:
            self.cap(pts, y1, roof)
        return pts

    def strips(self, a, b, y0, y1, parts, floors=None):
        """Wall a -> b in vertical strips: parts = [(share of the length, material)]."""
        s, tot = 0.0, sum(p[0] for p in parts)
        P = lambda k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        for w, mat in parts:
            self.quad(P(s / tot), P((s + w) / tot), y0, y1, mat, floors=floors)
            s += w

    def parapet(self, pts, y_roof, y1, inner, t=0.5, roof="roof", rim="slab"):
        """Inside faces, rim and sunken roof for a block whose outer walls go up to y1."""
        from shapely.geometry import Polygon

        o = Polygon(ccw(pts))
        i = o.buffer(-t, join_style=2)
        q = ccw(list(i.exterior.coords)[:-1])
        for a, b in zip(q, q[1:] + q[:1]):
            self.quad(b, a, y_roof, y1, inner)
        self.cap(Polygon(o.exterior.coords, [q]), y1, rim)
        self.cap(q, y_roof, roof)

    def box(self, x0, x1, z0, z1, y0, y1, mat, roof=None, floors=None, bottom=False):
        p = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
        self.block(p, y0, y1, mat, roof or (mat if mat in FLAT else "roof"), floors)
        if bottom:
            self.cap(p, y0, mat if mat in FLAT else "dark", up=False)

    def cyl(self, x, z, r, y0, y1, mat, n=10, a0=0.0, a1=360.0, top=True):
        P = [
            (
                x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                z + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)),
            )
            for i in range(n + 1)
        ]
        for a, b in zip(P, P[1:]):
            self.quad(a, b, y0, y1, mat)
        if top:
            self.cap(P[:-1] if a1 - a0 >= 360 else P, y1, mat)

    def slabs(self, a, b, s0, s1, ys, depth, mat="slab", rail="rail", th=0.25):
        """Balconies on the wall a -> b between s0 and s1 m along it, one at each height."""
        L = math.dist(a, b)
        d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        n = (d[1], -d[0])
        P = lambda s, t: (a[0] + d[0] * s + n[0] * t, a[1] + d[1] * s + n[1] * t)
        q = [P(s0, 0.02), P(s0, depth), P(s1, depth), P(s1, 0.02)]
        for y in ys:
            for u, v in zip(q, q[1:]):
                self.quad(u, v, y - th, y, mat)
                self.quad(u, v, y, y + 1.05, rail, off=-0.06)
            self.cap(q, y, mat)
            self.cap(q, y - th, mat, up=False)

    def add(self, other):
        b = len(self.pos)
        self.pos += other.pos
        self.nrm += other.nrm
        self.uv += other.uv
        self.tri += [(i + b, j + b, k + b, m) for i, j, k, m in other.tri]


def flat_uv(k):
    return ((FLAT_KEYS.index(k) + 0.5) / 16, 0.5)


# glTF --------------------------------------------------------------------------------------------
def _gltf(m, folder, name):
    n = len(m.pos)
    assert n < 65535
    # outside faces are clockwise in (east, up, north); mirroring x turns them the right way round
    pos = b"".join(struct.pack("<3f", -x, y, z) for x, y, z in m.pos)
    nrm = b"".join(struct.pack("<3f", -x, y, z) for x, y, z in m.nrm)
    uv = b"".join(struct.pack("<2f", *t) for t in m.uv)
    blob = pos + nrm + uv
    views = [
        dict(buffer=0, byteOffset=0, byteLength=len(pos)),
        dict(buffer=0, byteOffset=len(pos), byteLength=len(nrm)),
        dict(buffer=0, byteOffset=len(pos) + len(nrm), byteLength=len(uv)),
    ]
    X = [(-x, y, z) for x, y, z in m.pos]
    accs = [
        dict(
            bufferView=0,
            componentType=5126,
            count=n,
            type="VEC3",
            min=[min(p[i] for p in X) for i in range(3)],
            max=[max(p[i] for p in X) for i in range(3)],
        ),
        dict(bufferView=1, componentType=5126, count=n, type="VEC3"),
        dict(bufferView=2, componentType=5126, count=n, type="VEC2"),
    ]
    prims, mats, texs, imgs, used = (
        [],
        [],
        [],
        [],
        ["ASOBO_normal_map_convention", "ASOBO_tags"],
    )

    def tex(uri, near):
        imgs.append({"uri": uri})
        texs.append({"sampler": 0 if near else 1, "source": len(imgs) - 1})
        return {"index": len(texs) - 1}

    for key in sorted({t[3] for t in m.tri}):
        ib = b"".join(struct.pack("<3H", i, k, j) for i, j, k, mk in m.tri if mk == key)
        views.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(ib)))
        accs.append(
            dict(
                bufferView=len(views) - 1,
                componentType=5123,
                count=len(ib) // 2,
                type="SCALAR",
            )
        )
        blob += ib + b"\x00" * (-len(ib) % 4)
        t = TILES.get(key)
        mat = {
            "name": "edmbld_" + key,
            "pbrMetallicRoughness": {
                "baseColorTexture": tex(f"edmbld_{key}.png", key == "flat"),
                "metallicFactor": 0.0,
                "roughnessFactor": t.rough if t else 0.9,
            },
            "extensions": {"ASOBO_tags": {"tags": ["Collision"]}},
        }
        if key == "signs" or (t and t.lit):
            mat["emissiveTexture"] = tex(f"edmbld_{key}_lit.png", False)
            mat["emissiveFactor"] = (
                [60.0, 60.0, 60.0] if key == "signs" else [80.0, 80.0, 80.0]
            )
            mat["extensions"]["ASOBO_material_day_night_switch"] = {"enabled": True}
            if "ASOBO_material_day_night_switch" not in used:
                used.append("ASOBO_material_day_night_switch")
        mats.append(mat)
        prims.append(
            dict(
                attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2),
                indices=len(accs) - 1,
                mode=4,
                material=len(mats) - 1,
            )
        )
    g = {
        "asset": {
            "version": "2.0",
            "generator": GENERATOR,
            "extensions": {
                "ASOBO_normal_map_convention": {"tangent_space_convention": "DirectX"}
            },
        },
        "extensionsUsed": used,
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "name": name}],
        "meshes": [{"name": name, "primitives": prims}],
        "materials": mats,
        "textures": texs,
        "samplers": [
            {"magFilter": 9728, "minFilter": 9728},
            {"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497},
        ],
        "images": imgs,
        "accessors": accs,
        "bufferViews": views,
        "buffers": [{"uri": f"{name}.bin", "byteLength": len(blob)}],
    }
    (folder / f"{name}.bin").write_bytes(blob)
    (folder / f"{name}.gltf").write_text(json.dumps(g, indent=1), newline="\n")


def save(name, base, detail):
    """LOD 0 = base + detail, LOD 1 = base.  Returns the model's GUID."""
    assert len(base.pos) < 1000, (name, len(base.pos))
    folder = MODELLIB / name
    folder.mkdir(parents=True, exist_ok=True)
    guid = "{" + str(uuid.uuid5(NS, name)).upper() + "}"
    if detail.pos:
        full = Mesh()
        full.add(base)
        full.add(detail)
        n = len(full.pos)
        # the SDK's own floor for the vertex count (LOD Selection System): 1 % at 2,500, 2 % at 5,000, 12 % at 30,000
        ms = (
            0.6
            if n <= 2500
            else (
                1.0 + (n - 2500) / 2500
                if n <= 5000
                else 2.0 + 10.0 * (n - 5000) / 25000
            )
        )
        _gltf(full, folder, name)
        _gltf(base, folder, name + "_lod1")
        lods = [("%.1f" % ms, name), ("0", name + "_lod1")]
    else:
        _gltf(base, folder, name)
        lods = [("0", name)]
    (folder / f"{name}.xml").write_text(
        f'<?xml version="1.0" encoding="utf-8"?>\n<ModelInfo guid="{guid}" version="1.1">\n\t<LODS>\n'
        + "".join(f'\t\t<LOD minSize="{s}" ModelFile="{f}.gltf"/>\n' for s, f in lods)
        + "\t</LODS>\n</ModelInfo>\n",
        newline="\n",
    )
    return guid
