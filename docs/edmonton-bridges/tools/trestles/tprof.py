from concurrent.futures import ThreadPoolExecutor
import json
import math
import sys

import numpy as np
from pyproj import Transformer
import rasterio

T = Transformer.from_crs(4326, 3979, always_xy=True)
E = {e["id"]: e for e in json.load(open("tq.json"))["elements"]}
W = dict(
    fabyan=[149242409],
    mintlaw=[75759512],
    monarch=[180180005],
    beaver=[398641618],
    carmangay=[225573650],
    wapiti=[197736333],
    manning=[291289608],
    peace=[286006272],
    gcache_a=[371262659],
    gcache_a2=[494427597],
    gcache_b=[907890521],
    reddeer3h=[142115602],
    smoky=[328239582],
    maskuta=[291661085],
    taunton=[1414378112],
    heart=[286005646],
    lethbridge=[18263553],
)
B = "https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-mosaic-1m/%s-mosaic-1m-%s.tif"


def one(n):
    g = [p for w in W[n] for p in E[w]["geometry"]]
    P = [T.transform(p["lon"], p["lat"]) for p in g]
    c = [0]
    [c.append(c[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]
    L = c[-1]

    def at(s):
        i = max(
            0,
            min(
                len(c) - 2,
                next((k for k in range(len(c) - 1) if s <= c[k + 1]), len(c) - 2),
            ),
        )
        u = (s - c[i]) / (c[i + 1] - c[i])
        a, b = P[i], P[i + 1]
        l = math.dist(a, b)
        d = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, d

    x, y, _ = at(L / 2)
    col = int((x + 3000000) // 500000)
    row = int(y // 500000)
    out = {"L": L}
    t = "%d_%d" % (int((x + 3000000) // 500000), int((y + 0) // 500000) + 3)
    ss = np.arange(-150, L + 151, 3.0)
    X = [at(s) for s in ss]
    xs = [p[0] for p in X]
    ys = [p[1] for p in X]
    for tile in ("3_4", "3_3", "2_4", "2_3", "4_4", "4_3", "3_5", "2_5"):
        try:
            with rasterio.open(B % (tile, "dtm")) as r:
                b = r.bounds
                if not (b.left < x < b.right and b.bottom < y < b.top):
                    continue
        except Exception:
            continue
        w = (min(xs) - 15, min(ys) - 15, max(xs) + 15, max(ys) + 15)
        out["tile"] = tile
        for k in ("dtm", "dsm"):
            with rasterio.open(B % (tile, k)) as r:
                win = (
                    rasterio.windows.from_bounds(*w, r.transform)
                    .round_offsets()
                    .round_lengths()
                )
                a = r.read(1, window=win, boundless=True, fill_value=r.nodata)
                tr = ~r.window_transform(win)

                def v(px, py):
                    q, m = tr * (px, py)
                    q, m = int(q), int(m)
                    z = (
                        a[m, q]
                        if 0 <= m < a.shape[0] and 0 <= q < a.shape[1]
                        else r.nodata
                    )
                    return None if z == r.nodata else float(z)

                if k == "dtm":
                    out[k] = [v(*p) for p in zip(xs, ys)]
                else:
                    out[k] = [
                        max(
                            [
                                z
                                for z in (
                                    v(p[0] - p[2][1] * o, p[1] + p[2][0] * o)
                                    for o in (-1.5, -0.7, 0, 0.7, 1.5)
                                )
                                if z is not None
                            ]
                            or [None],
                            key=lambda z: z if z else -1,
                        )
                        for p in X
                    ]
        break
    if not out.get("dtm") or sum(v is not None for v in out["dtm"]) < 0.5 * len(ss):
        with rasterio.open(
            "https://canelevation-dem.s3.ca-central-1.amazonaws.com/mrdem-30/mrdem-30-dtm.tif"
        ) as r:
            out["dtm30"] = [float(z[0]) for z in r.sample(list(zip(xs, ys)))]
    return n, out


R = dict(ThreadPoolExecutor(5).map(one, W))
json.dump(R, open("tprof.json", "w"))
f = lambda v: "  -- " if v is None else "%5.0f" % v
for n, o in R.items():
    k = max(1, int(len(o.get("dtm") or o["dtm30"]) // 18))
    print(n, round(o["L"]), o.get("tile"), "LIDAR" if "dtm30" not in o else "30m only")
    for q in ("dsm", "dtm", "dtm30"):
        if q in o and any(v is not None for v in o[q]):
            print("  ", q, " ".join(f(v) for v in o[q][::k]))
