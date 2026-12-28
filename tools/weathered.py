"""A weathered texture sheet for our flat-colour model writers: dirt, streaks, seams and soft shading instead of plain swatches.

    sheet = Sheet(palette, {swatch: style, ...})
    sheet.uvs(points, swatch, normal)     # texture coordinates of one polygon, model frame in metres, y up
    sheet.write(path)                     # the PNG, and the .xml the SDK wants beside it

Each weathered swatch is a band across the sheet.  It repeats every 32 m along a wall and is stretched once from the ground to the top
of the polygon, so splash dirt lies at the foot and streaks hang from the roof edge.  Parts under 1.2 m across, and swatches with no
style, take a plain colour from the strip at the bottom.
"""

import math

from PIL import Image
import numpy as np

W = H = 2048
SPAN = 32.0  # metres of wall across the sheet
STRIP, PAD = (
    64,
    6,
)  # pixels: the plain strip; repeated edge rows that keep a band's mipmaps clean
# style: (dirt at the foot, streaks from the top, blotches), each 0 to 1
AMOUNT = {
    "ribbed": (0.42, 0.24, 0.10),
    "door": (0.40, 0.26, 0.14),
    "panel": (0.36, 0.30, 0.13),
    "block": (0.30, 0.22, 0.20),
    "shingle": (0.30, 0.22, 0.22),
    "siding": (0.38, 0.26, 0.12),
    "roof": (0.0, 0.16, 0.30),
}
DIRT = np.array([92.0, 80.0, 64.0])
SOOT = np.array([66.0, 62.0, 58.0])


def noise(rng, h, w, cy, cx):
    """Smooth noise about 0, +-1, with cells of cy x cx pixels; it repeats across the sheet."""
    ny, nx = max(2, round(h / cy) + 2), max(2, round(w / cx))
    g = rng.uniform(-1, 1, (ny, nx))
    y, x = np.arange(h) / h * (ny - 1.001), np.arange(w) / w * nx
    i, j = y.astype(int), x.astype(int)
    fy, fx = y - i, x - j
    fy, fx = (fy * fy * (3 - 2 * fy))[:, None], (fx * fx * (3 - 2 * fx))[None]
    i1, j1 = np.minimum(i + 1, ny - 1), (j + 1) % nx
    a, b = g[np.ix_(i, j)], g[np.ix_(i, j1)]
    c, d = g[np.ix_(i1, j)], g[np.ix_(i1, j1)]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def band(colour, style, h, seed):
    """One swatch's band, h x W x 3; row 0 is the top of the wall."""
    rng = np.random.default_rng(seed)
    foot, streak, blotch = AMOUNT[style]
    up = np.linspace(1, 0, h)[:, None]  # 1 at the top, 0 at the ground
    m = W / SPAN  # pixels per metre
    x = np.arange(W) / m
    pale = (
        max(0.0, sum(colour) / 3 - 150) / 80
    )  # pale paint washes out in the sim's sun, so it is toned down most
    light = np.full((h, W), 0.92 - 0.15 * pale)
    if style in ("ribbed", "door"):
        pitch = 0.5 if style == "ribbed" else 0.25
        p = (x / pitch) % 1.0
        light *= (
            1
            - 0.20 * np.exp(-(((p - 0.10) / 0.09) ** 2))
            + 0.05 * np.exp(-(((p - 0.3) / 0.09) ** 2))
        )
        sheets = rng.uniform(-0.035, 0.035, 8)  # 4 m sheets, none quite alike
        light *= 1 + sheets[(x // 4).astype(int) % 8]
    if style == "panel":
        light *= 1 - 0.30 * (np.minimum(x % 4.0, 4.0 - x % 4.0) < 0.04)
        light *= 1 + rng.uniform(-0.05, 0.05, 8)[(x // 4).astype(int) % 8]
        light *= 1 - 0.18 * (np.abs(up - 0.5) < 1.2 / h)
    if style == "siding":  # clapboard: a shadow under every board
        light *= 1 - 0.24 * (((up * 18) % 1.0) < 0.16)
    if style in ("block", "shingle"):
        rows, wide = (12, 0.5) if style == "block" else (20, 0.25)
        r = np.minimum((up * rows).astype(int), rows - 1)
        q = (x[None] + (r % 2) * wide / 2) % SPAN
        k = np.minimum((q / wide).astype(int), int(SPAN / wide) - 1)
        light *= 1 + rng.uniform(-0.10, 0.10, (rows, int(SPAN / wide)))[r, k]
        light *= 1 - 0.22 * (((up * rows) % 1.0) < 0.14)
        light *= 1 - 0.18 * ((q % wide) < 1.4 / m)
    if style == "roof":
        light *= 1 - 0.14 * (np.minimum(x % 8.0, 8.0 - x % 8.0) < 0.05)
    if style != "roof":
        light *= (
            1 - 0.26 * np.exp(-(1 - up) * 22) - 0.12 * np.exp(-up * 9)
        )  # shade under the eaves and at the foot
    light *= 1 + blotch * (
        0.6 * noise(rng, h, W, h / 3, 200) + 0.4 * noise(rng, h, W, h / 9, 50)
    )
    light *= 1 + 0.05 * noise(rng, h, W, 3, 3)
    out = np.array(colour, float)[None, None] * light[..., None]
    # streaks: thin columns that fade as they run down, each from its own start
    s = np.clip(
        noise(rng, 2, W, 2, 7)[:1] * 0.6 + noise(rng, 2, W, 2, 22)[:1] * 0.7 - 0.12,
        0,
        1,
    )
    length = 0.45 + 0.45 * noise(rng, 2, W, 2, 40)[:1]
    a = streak * 2.2 * s * np.clip(1 - (1 - up) / np.maximum(length, 0.08), 0, 1)
    out += (SOOT - out) * np.clip(a, 0, 0.6)[..., None]
    # splash dirt, ragged along its top edge
    edge = (
        0.16 + 0.08 * noise(rng, 2, W, 2, 60)[:1] + 0.04 * noise(rng, 2, W, 2, 12)[:1]
    )
    a = foot * np.clip(1 - up / np.maximum(edge, 0.03), 0, 1) ** 0.8
    out += (DIRT - out) * a[..., None]
    return out


class Sheet:
    def __init__(self, palette, styles):
        self.palette, self.styles = list(palette), dict(styles)
        self.order = sorted(self.styles)
        self.h = (H - STRIP) // max(1, len(self.order))

    def plain(self, sw):
        return (sw + 0.5) / len(self.palette), 1 - (STRIP / 2) / H

    def uvs(self, pts, sw, n):
        """v runs down the picture, as in glTF."""
        size = [max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3)]
        flat = abs(n[1]) > 0.97
        run = max(size[0], size[2])
        rise = min(size[0], size[2]) if flat else size[1]
        if sw not in self.styles or run < 1.2 or rise < 1.2:
            return [self.plain(sw)] * len(pts)
        top = self.order.index(sw) * self.h + PAD
        ln = math.hypot(n[0], n[2]) or 1.0
        lo, hi = min(p[1] for p in pts), max(p[1] for p in pts)
        out = []
        for x, y, z in pts:
            if flat:  # a roof: across its longer side, once over the shorter
                a, b, c = (0, 2, size[2]) if size[0] >= size[2] else (2, 0, size[0])
                p = (x, y, z)
                u, t = p[a] / SPAN, (p[b] - min(q[b] for q in pts)) / c
            else:
                u = (x * n[2] - z * n[0]) / ln / SPAN
                # off the ground: no splash dirt; below ground: out of sight
                t = max(0.0, y / hi) if lo < 0.5 else 0.3 + 0.7 * (y - lo) / (hi - lo)
            out.append((u, (top + (1 - t) * (self.h - 2 * PAD)) / H))
        return out

    def write(self, path):
        im = np.zeros((H, W, 3))
        for k, sw in enumerate(self.order):
            b = band(self.palette[sw], self.styles[sw], self.h - 2 * PAD, 100 + sw)
            im[k * self.h : (k + 1) * self.h] = np.pad(
                b, ((PAD, PAD), (0, 0), (0, 0)), "edge"
            )
        cols = (np.arange(W) * len(self.palette) // W).clip(0, len(self.palette) - 1)
        im[len(self.order) * self.h :] = np.array(self.palette, float)[cols][None]
        path.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(path, optimize=True)
        path.with_name(path.name + ".xml").write_text(
            "<BitmapConfiguration>\n\t<BitmapSlot>MTL_BITMAP_DECAL0</BitmapSlot>\n</BitmapConfiguration>\n"
        )
