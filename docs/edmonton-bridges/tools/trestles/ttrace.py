# joined line (track ways either side + bridge), traced to the LiDAR deck where there is one -> ttrace.json {name: line [[lat,lon]..] from s=-160, s0 of bridge, L, lev [(s, top of deck)], gnd [(s, bare earth)]}
from concurrent.futures import ThreadPoolExecutor
import json
import math

import numpy as np
from pyproj import Transformer
import rasterio

T = Transformer.from_crs(4326, 3979, always_xy=True)
src = open("tprof.py").read()
exec(src[src.index("W=dict") : src.index("def one")])
EL = json.load(open("tq.json"))["elements"]
E = {e["id"]: e for e in EL}
O = json.load(open("tprof.json"))
W["gcache_a"] = [494427597, 371262659]
del W["gcache_a2"], W["lethbridge"]
RW = [
    e
    for e in EL
    if e["tags"].get("railway") in ("rail", "abandoned", "disused", "razed")
]


def ends(l, front):
    k = l[0] if front else l[-1]
    for e in RW:
        g = [(p["lat"], p["lon"]) for p in e["geometry"]]
        if g[0] == k and g[1] not in l:
            return g[1:]
        if g[-1] == k and g[-2] not in l:
            return g[::-1][1:]


def line(n):
    l = []
    for w in W[n]:
        g = [(p["lat"], p["lon"]) for p in E[w]["geometry"]]
        if l and g[0] != l[-1]:
            if g[-1] == l[-1]:
                g = g[::-1]
            elif g[-1] == l[0]:
                l = l[::-1]
                g = g[::-1]
            elif g[0] == l[0]:
                l = l[::-1]
        l += g if not l else g[1:]
    a, b = l[0], l[-1]
    for _ in range(4):
        x = ends(l, True)
        l = (x[::-1] + l) if x else l
        x = ends(l, False)
        l = (l + x) if x else l
    return l, a, b


def one(n):
    l, a, b = line(n)
    la0, lo0 = a
    kx = 111320 * math.cos(math.radians(la0))
    K = 111300
    en = np.array([((q - lo0) * kx, (p - la0) * K) for p, q in l])
    i0 = l.index(a)
    i1 = l.index(b)
    c = np.r_[0, np.cumsum(np.hypot(*np.diff(en, axis=0).T))]
    s0, s1 = c[i0], c[i1]
    L = s1 - s0

    def at(s):
        k = int(np.clip(np.searchsorted(c, s) - 1, 0, len(c) - 2))
        d = (en[k + 1] - en[k]) / (c[k + 1] - c[k])
        return en[k] + d * (s - c[k]), d

    q = np.arange(-160, L + 161, 8.0)
    P = [at(s0 + s) for s in q]
    out = dict(L=float(L), lat=la0, lon=lo0)
    ll = lambda p: (la0 + p[1] / K, lo0 + p[0] / kx)
    o = O.get(n, {})
    C = np.array([p for p, _ in P])
    D = np.array([d for _, d in P])
    if o.get("tile") and "dtm30" not in o:
        R = []
        for k in ("dsm", "dtm"):
            f = rasterio.open(B % (o["tile"], k))
            XY = np.array([T.transform(ll(p)[1], ll(p)[0]) for p in C])
            w = (
                rasterio.windows.from_bounds(
                    *(XY.min(0) - 40), *(XY.max(0) + 40), f.transform
                )
                .round_offsets()
                .round_lengths()
            )
            A = f.read(1, window=w, boundless=True, fill_value=f.nodata).astype(float)
            A[A == f.nodata] = np.nan
            R.append((A, ~f.window_transform(w)))

        def v(k, p):
            A, t = R[k]
            x, y = T.transform(ll(p)[1], ll(p)[0])
            i, j = t * (x, y)
            i, j = int(i), int(j)
            return A[j, i] if 0 <= j < A.shape[0] and 0 <= i < A.shape[1] else np.nan

        ts = np.arange(-16, 16.1, 0.5)
        off = []
        lev = []
        mid = []
        Z = np.array(
            [
                [
                    np.nanmedian(
                        [
                            v(0, c0 + d * e + np.array([-d[1], d[0]]) * t)
                            for e in (-3, 0, 3)
                        ]
                    )
                    for t in ts
                ]
                for c0, d in zip(C, D)
            ]
        )
        G = np.array(
            [
                [v(1, c0 + np.array([-d[1], d[0]]) * t) for t in (0,)]
                for c0, d in zip(C, D)
            ]
        )[:, 0]
        ref = np.nanmedian([z for z in o["dsm"] if z])
        prev = None
        inn = [k for k in range(len(q)) if 10 < q[k] < L - 10]
        best = {}
        for k in inn:
            z = Z[k]
            gm = np.nanmin(z)
            m = np.isfinite(z) & (z > gm + 4)
            runs = []
            s = None
            for i, x in enumerate(list(m) + [False]):
                if x and s is None:
                    s = i
                if not x and s is not None:
                    runs.append((s, i - 1))
                    s = None
            runs = [
                (
                    (
                        ts[(a + b) // 2]
                        if (a + b) % 2 == 0
                        else (ts[(a + b) // 2] + ts[(a + b) // 2 + 1]) / 2
                    ),
                    float(np.nanmedian(z[a : b + 1])),
                )
                for a, b in runs
                if 2.0 <= (b - a + 1) * 0.5 <= 8
            ]
            if runs:
                best[k] = runs
        out["cand"] = {
            round(float(q[k])): [(round(float(t), 2), round(z, 1)) for t, z in r]
            for k, r in best.items()
        }
        out["gnd"] = [
            (float(s), None if g != g else round(float(g), 2)) for s, g in zip(q, G)
        ]
        out["Zc"] = [(float(s), round(float(z[len(ts) // 2]), 2)) for s, z in zip(q, Z)]
    out["pts"] = [
        [float(s), float(p[0]), float(p[1]), float(d[0]), float(d[1])]
        for s, p, d in zip(q, C, D)
    ]
    return n, out


R = dict(ThreadPoolExecutor(6).map(one, W))
json.dump(R, open("ttrace.json", "w"))
for n, o in R.items():
    print(
        n,
        round(o["L"]),
        " ".join(
            f"{k}:{'/'.join('%g@%g'%x for x in r)}"
            for k, r in list(o.get("cand", {}).items())[::4]
        )[:420],
    )
