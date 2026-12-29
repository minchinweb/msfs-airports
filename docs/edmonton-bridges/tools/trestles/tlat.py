# sideways offset of the real deck from the OSM line, from the LiDAR surface (left +)
from concurrent.futures import ThreadPoolExecutor
import json
import math

import numpy as np
from pyproj import Transformer
import rasterio

T = Transformer.from_crs(4326, 3979, always_xy=True)
src = open("tprof.py").read()
exec(src[src.index("W=dict") : src.index("def one")])
E = {e["id"]: e for e in json.load(open("tq.json"))["elements"]}
O = json.load(open("tprof.json"))


def one(n):
    o = O[n]
    g = [p for w in W[n] for p in E[w]["geometry"]]
    P = [T.transform(p["lon"], p["lat"]) for p in g]
    c = [0]
    [c.append(c[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]
    L = c[-1]
    r = []
    with rasterio.open(B % (o["tile"], "dsm")) as f:
        xs = [p[0] for p in P]
        ys = [p[1] for p in P]
        win = (
            rasterio.windows.from_bounds(
                min(xs) - 20, min(ys) - 20, max(xs) + 20, max(ys) + 20, f.transform
            )
            .round_offsets()
            .round_lengths()
        )
        a = f.read(1, window=win)
        tr = ~f.window_transform(win)
    for q in range(1, 12):
        s = L * q / 12
        k = next(k for k in range(len(c) - 1) if s <= c[k + 1])
        u = (s - c[k]) / (c[k + 1] - c[k])
        A, Bb = P[k], P[k + 1]
        l = math.dist(A, Bb)
        d = ((Bb[0] - A[0]) / l, (Bb[1] - A[1]) / l)
        lev = np.nanmedian([v for v in o["dsm"] if v])
        ts = np.arange(-9, 9.1, 0.25)
        z = []
        for t in ts:
            v = []
            for ds in (-4, -2, 0, 2, 4):
                x = A[0] + (Bb[0] - A[0]) * u + d[0] * ds - d[1] * t
                y = A[1] + (Bb[1] - A[1]) * u + d[1] * ds + d[0] * t
                i, j = tr * (x, y)
                v.append(a[int(j), int(i)])
            z.append(np.median(v))
        z = np.array(z)
        m = z > max(z) - 2.0 if max(z) < lev + 6 else z < 0
        r.append(
            (
                round(s),
                round(float(ts[m].mean()), 1) if m.any() else None,
                round(float(m.sum() * 0.25), 1),
            )
        )
    return n, r


for n, r in ThreadPoolExecutor(5).map(
    one,
    [
        k
        for k, o in O.items()
        if o.get("tile") and "dtm30" not in o and k != "lethbridge"
    ],
):
    print(n, r)
