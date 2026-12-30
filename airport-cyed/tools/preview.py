"""Draw CYED.xml's layout over the aerial, and the building models, for checking by eye.
py -3.15 -I airport-cyed/tools/preview.py OUTDIR      (needs shapely, Pillow, numpy and docs/cyed/esri/main.png)
"""

import json
import math
from pathlib import Path
import sys

from PIL import Image, ImageDraw
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cyed as c  # noqa: E402
import gen_buildings as gb  # noqa: E402
import gen_cyed as g  # noqa: E402


def plan(out):
    im = Image.open(c.ROOT / "docs/cyed/esri/main.png").convert("RGB")
    w, h = im.size
    q = lambda p: ((p[0] + 1250) * w / 4000, (2250 - p[1]) * h / 3750)  # noqa: E731
    over = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(over)
    pts, edges, spots, _holds = g.network()
    paved = g.pavement(pts, edges)
    for s in g.compound(paved):
        d.polygon([q(p) for p in s.exterior.coords], fill=(40, 150, 40, 120))
    for s in g.solid(paved):
        d.polygon(
            [q(p) for p in s.exterior.coords],
            fill=(60, 60, 200, 80),
            outline=(80, 80, 255, 255),
        )
    for _k, a, b, _w, _n in edges:
        d.line([q(pts[a][0]), q(pts[b][0])], fill=(255, 220, 0, 255), width=3)
    for p, kind in pts.values():
        if kind == "HOLD_SHORT":
            x, y = q(p)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 0, 0, 255))
    for s in spots:
        (x, y), r, a = q(s[4]), s[3], math.radians(s[5])
        d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 120, 0, 255), width=3)
        d.line(
            [x, y, x + r * math.sin(a), y - r * math.cos(a)],
            fill=(255, 120, 0, 255),
            width=3,
        )
    for _n, s in gb.sites():
        for r in s.rects:
            d.polygon(
                [q(p) for p in gb.outline(s, r)], outline=(255, 0, 255, 255), width=3
            )
    im = Image.alpha_composite(im.convert("RGBA"), over).convert("RGB")
    im.resize((2000, 2000 * h // w)).save(out / "plan.png")
    im.crop((1000, 1550, 1500, 2550)).resize((1000, 2000)).save(out / "plan-ramp.png")


def model(name, az, out, size=(1100, 520)):
    f = c.MODELLIB / name / f"{name}.gltf"
    j = json.loads(f.read_text())
    blob = (f.parent / j["buffers"][0]["uri"]).read_bytes()

    def arr(i):
        a = j["accessors"][i]
        v = j["bufferViews"][a["bufferView"]]
        t = {5126: "f4", 5125: "u4", 5123: "u2"}[a["componentType"]]
        n = {"VEC3": 3, "VEC2": 2, "SCALAR": 1}[a["type"]]
        o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
        return np.frombuffer(blob, t, a["count"] * n, o).reshape(-1, n)

    tri = []
    for p in j["meshes"][0]["primitives"]:
        pos, uv = arr(p["attributes"]["POSITION"]), arr(p["attributes"]["TEXCOORD_0"])
        idx = arr(p["indices"]).ravel().reshape(-1, 3)
        tri.append((pos[idx] * [-1, 1, 1], uv[idx]))  # undo the writer's mirror
    v = np.concatenate([t[0] for t in tri])
    uv = np.concatenate([t[1] for t in tri])
    tex = np.array(
        Image.open(c.MODELLIB / "texture" / c.PALETTE_PNG).convert("RGB"), float
    )
    a, e = math.radians(az), math.radians(18)
    look = np.array(
        [-math.sin(a) * math.cos(e), -math.sin(e), -math.cos(a) * math.cos(e)]
    )  # seen from bearing az
    right = np.array([-math.cos(a), 0, math.sin(a)])
    up = np.cross(look, right)
    up *= np.sign(up[1])
    x, y, z = v @ right, v @ up, v @ look
    n = np.cross(
        v[:, 2] - v[:, 0], v[:, 1] - v[:, 0]
    )  # un-mirrored, so the winding is reversed
    n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    front = n @ look < 0
    k = min(size[0] / (np.ptp(x) + 4), size[1] / (np.ptp(y) + 4))
    sx = (x - (x.min() + x.max()) / 2) * k + size[0] / 2
    sy = size[1] / 2 - (y - (y.min() + y.max()) / 2) * k
    img, zb = np.full((size[1], size[0], 3), (170, 195, 215), np.uint8), np.full(
        (size[1], size[0]), 1e9
    )
    shade = 0.6 + 0.4 * np.clip(n @ np.array([0.5, 0.75, 0.43]), 0, 1)
    for t in np.where(front)[0]:
        X, Y = sx[t], sy[t]
        x0, x1 = int(max(X.min(), 0)), int(min(X.max() + 1, size[0] - 1))
        y0, y1 = int(max(Y.min(), 0)), int(min(Y.max() + 1, size[1] - 1))
        den = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
        if x1 < x0 or y1 < y0 or abs(den) < 1e-9:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        l0 = ((Y[1] - Y[2]) * (gx - X[2]) + (X[2] - X[1]) * (gy - Y[2])) / den
        l1 = ((Y[2] - Y[0]) * (gx - X[2]) + (X[0] - X[2]) * (gy - Y[2])) / den
        l2 = 1 - l0 - l1
        depth = l0 * z[t, 0] + l1 * z[t, 1] + l2 * z[t, 2]
        ok = (
            (l0 >= -1e-6)
            & (l1 >= -1e-6)
            & (l2 >= -1e-6)
            & (depth < zb[y0 : y1 + 1, x0 : x1 + 1])
        )
        zb[y0 : y1 + 1, x0 : x1 + 1][ok] = depth[ok]
        u, w = (
            l0[ok, None] * uv[t, 0] + l1[ok, None] * uv[t, 1] + l2[ok, None] * uv[t, 2]
        ).T
        px = (u * tex.shape[1]).astype(int) % tex.shape[1]  # the sheet repeats sideways
        py = (w * tex.shape[0]).astype(int) % tex.shape[0]
        img[y0 : y1 + 1, x0 : x1 + 1][ok] = (tex[py, px] * shade[t]).astype(np.uint8)
    return Image.fromarray(img)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    plan(out)
    views = [
        ("cyed_south_hangar", 55),
        ("cyed_south_hangar", 260),
        ("cyed_hangar1", 50),
        ("cyed_hangar2", 50),
    ]
    views += [("cyed_midfield_tower", 60), ("cyed_nose_dock", 30), ("cyed_support", 20)]
    views += [("cyed_ndb_eb", 70), ("cyed_ndb_bq", 70), ("cyed_ndb_bq_hut", 150)]
    sheet = Image.new("RGB", (2200, 520 * 5))
    for i, (n, az) in enumerate(views):
        sheet.paste(model(n, az, out), (1100 * (i % 2), 520 * (i // 2)))
    sheet.save(out / "models.png")


if __name__ == "__main__":
    main()
