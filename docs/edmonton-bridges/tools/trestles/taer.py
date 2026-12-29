# aerial strip along each trestle, turned so the track runs left to right (0 = first OSM node); World_Imagery z18
from concurrent.futures import ThreadPoolExecutor
import io
import json
import math
import urllib.request

from PIL import Image, ImageDraw
import numpy as np

src = open("tprof.py").read()
exec(src[src.index("W=dict") : src.index("B='https")])
E = {e["id"]: e for e in json.load(open("tq.json"))["elements"]}
Z = 18
N = 256 * 2**Z
HW = 45


def px(a, b):
    r = math.radians(a)
    return (b + 180) / 360 * N, (1 - math.asinh(math.tan(r)) / math.pi) / 2 * N


def tile(t):
    try:
        return t, np.asarray(
            Image.open(
                io.BytesIO(
                    urllib.request.urlopen(
                        urllib.request.Request(
                            f"https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{t[1]}/{t[0]}",
                            headers={"User-Agent": "scenery-tools/1.0"},
                        ),
                        timeout=20,
                    ).read()
                )
            ).convert("RGB")
        )
    except Exception:
        return t, np.zeros((256, 256, 3), "uint8")


with ThreadPoolExecutor(12) as ex:
    for n in W:
        if n == "lethbridge":
            continue
        g = [px(p["lat"], p["lon"]) for w in W[n] for p in E[w]["geometry"]]
        la = E[W[n][0]]["geometry"][0]["lat"]
        mp = 2 * math.pi * 6378137 * math.cos(math.radians(la)) / N
        c = [0]
        [c.append(c[-1] + math.dist(a, b) * mp) for a, b in zip(g, g[1:])]
        L = c[-1]
        R = 0.35
        s = np.arange(-30, L + 30, R)
        k = np.clip(np.searchsorted(c, s) - 1, 0, len(c) - 2)
        A = np.array(g)
        C = np.array(c)
        d = (A[k + 1] - A[k]) / (C[k + 1] - C[k])[:, None]
        p = A[k] + d * (s - C[k])[:, None]
        t = np.arange(-HW, HW, R)
        nn = np.stack([-d[:, 1], d[:, 0]], 1)
        X = p[None, :, 0] + t[:, None] * nn[None, :, 0]
        Y = p[None, :, 1] + t[:, None] * nn[None, :, 1]
        ti, tj = (X // 256).astype(int), (Y // 256).astype(int)
        T = dict(ex.map(tile, set(zip(ti.ravel().tolist(), tj.ravel().tolist()))))
        im = np.zeros(X.shape + (3,), "uint8")
        for (a, b), v in T.items():
            m = (ti == a) & (tj == b)
            im[m] = v[(Y[m] - b * 256).astype(int), (X[m] - a * 256).astype(int)]
        I = Image.fromarray(im)
        w = 1800
        rows = math.ceil(I.width / w)
        O = Image.new("RGB", (w, rows * (I.height + 16)))
        D = ImageDraw.Draw(O)
        for r in range(rows):
            O.paste(
                I.crop((r * w, 0, min(I.width, r * w + w), I.height)),
                (0, r * (I.height + 16) + 16),
            )
            for q in range(-20, int(L) + 40, 20):
                x = (q + 30) / R - r * w
                if 0 <= x < w:
                    D.line(
                        (x, r * (I.height + 16) + 10, x, r * (I.height + 16) + 18),
                        fill="white",
                    )
                    D.text((x + 2, r * (I.height + 16) + 1), str(q), fill="yellow")
        O.save(f"ta/{n}.jpg", quality=88)
        print(n, O.size)
