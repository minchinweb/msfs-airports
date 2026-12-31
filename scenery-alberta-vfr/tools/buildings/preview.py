"""Draw the generated models without the sim, and check them against the LiDAR.

    py scenery-alberta-vfr/tools/buildings/preview.py OUT.png KEY [KEY ...] [--az DEG] [--el DEG] [--lod1] [--zoom Y0 Y1]

Each model is drawn with its real textures from the azimuth the camera looks towards (0 = north).  Faces seen from behind are left out,
as in the sim, so a wall that is wound the wrong way shows as a hole.
"""

import argparse
import json
import math
from pathlib import Path

from PIL import Image
import numpy as np

LIB = (
    Path(__file__).resolve().parents[2]
    / "PackageSources"
    / "edmonton-buildings"
    / "modelLib"
)
DT = {5126: "<f4", 5123: "<u2"}


def load(key, lod1=False):
    f = LIB / f"edmbld_{key}"
    n = f.name + ("_lod1" if lod1 and (f / (f.name + "_lod1.gltf")).exists() else "")
    g = json.loads((f / f"{n}.gltf").read_text())
    b = (f / f"{n}.bin").read_bytes()

    def acc(i):
        a = g["accessors"][i]
        v = g["bufferViews"][a["bufferView"]]
        k = {"VEC3": 3, "VEC2": 2, "SCALAR": 1}[a["type"]]
        return np.frombuffer(
            b, DT[a["componentType"]], a["count"] * k, v["byteOffset"]
        ).reshape(-1, k)

    out = []
    for p in g["meshes"][0]["primitives"]:
        m = g["materials"][p["material"]]
        uri = g["images"][
            g["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]][
                "source"
            ]
        ]["uri"]
        out.append(
            (
                acc(0) * [-1, 1, 1],
                acc(1) * [-1, 1, 1],
                acc(2),
                acc(p["indices"]).reshape(-1, 3),
                np.asarray(Image.open(LIB / "texture" / uri).convert("RGB")).astype(
                    float
                ),
            )
        )
    return out


def draw(parts, az, el, W=620, H=900, zoom=None):
    a, e = math.radians(az), math.radians(el)
    fwd = np.array([math.sin(a) * math.cos(e), -math.sin(e), math.cos(a) * math.cos(e)])
    right = np.array([math.cos(a), 0, -math.sin(a)])
    up = np.array([math.sin(a) * math.sin(e), math.cos(e), math.cos(a) * math.sin(e)])
    P = np.vstack([p[0] for p in parts])
    P = P[P[:, 1] >= (zoom[0] if zoom else 0) - 1]
    if zoom:
        P = P[P[:, 1] <= zoom[1] + 1]
    x, y = P @ right, P @ up
    s = min((W - 20) / np.ptp(x), (H - 20) / np.ptp(y))
    cx, cy = (x.min() + x.max()) / 2, (y.min() + y.max()) / 2
    img = np.full((H, W, 3), (178.0, 196, 214))
    zb = np.full((H, W), 1e9)
    sun = np.array([-0.45, 0.72, -0.53])
    for pos, nrm, uv, tri, tex in parts:
        sx, sy, sz = (
            (pos @ right - cx) * s + W / 2,
            H / 2 - (pos @ up - cy) * s,
            pos @ fwd,
        )
        for t in tri:
            X, Y = sx[t], sy[t]
            A = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
            if A >= -1e-6:  # anticlockwise on a y-down image is negative
                continue
            x0, x1, y0, y1 = (
                max(0, int(X.min())),
                min(W, int(X.max()) + 2),
                max(0, int(Y.min())),
                min(H, int(Y.max()) + 2),
            )
            if x0 >= x1 or y0 >= y1:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
            w1 = ((gx - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (gy - Y[0])) / A
            w2 = ((X[1] - X[0]) * (gy - Y[0]) - (gx - X[0]) * (Y[1] - Y[0])) / A
            w0 = 1 - w1 - w2
            z = w0 * sz[t[0]] + w1 * sz[t[1]] + w2 * sz[t[2]]
            k = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & (z < zb[y0:y1, x0:x1])
            if not k.any():
                continue
            U = (
                w0[..., None] * uv[t[0]]
                + w1[..., None] * uv[t[1]]
                + w2[..., None] * uv[t[2]]
            )[k]
            h, w = tex.shape[:2]
            c = tex[
                (np.floor(U[:, 1] * h).astype(int)) % h,
                (np.floor(U[:, 0] * w).astype(int)) % w,
            ]
            c = np.minimum(
                255, c * (0.75 + 0.85 * max(0, float(nrm[t[0]] @ sun))) * 1.25
            )
            img[y0:y1, x0:x1][k] = c
            zb[y0:y1, x0:x1][k] = z[k]
    return Image.fromarray(img.astype("u1"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("keys", nargs="+")
    ap.add_argument("--az", type=float, default=30)
    ap.add_argument("--el", type=float, default=18)
    ap.add_argument("--lod1", action="store_true")
    ap.add_argument("--zoom", type=float, nargs=2)
    q = ap.parse_args()
    ims = [draw(load(k, q.lod1), q.az, q.el, zoom=q.zoom) for k in q.keys]
    sheet = Image.new("RGB", (620 * len(ims), 900))
    for i, im in enumerate(ims):
        sheet.paste(im, (620 * i, 0))
    sheet.save(q.out)
