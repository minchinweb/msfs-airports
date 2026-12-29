import json
import math

import numpy as np
import rasterio

exec(open("ttrace.py").read().split("def one(n)")[0])
import sys

for n in ("gcache_b", "gcache_a"):
    l, a, b = line(n)
    la0, lo0 = a
    kx = 111320 * math.cos(math.radians(la0))
    K = 111300
    en = np.array([((q - lo0) * kx, (p - la0) * K) for p, q in l])
    c = np.r_[0, np.cumsum(np.hypot(*np.diff(en, axis=0).T))]
    s0 = c[l.index(a)]
    L = c[l.index(b)] - s0
    f = rasterio.open(B % ("3_4", "dsm"))
    q = np.arange(-140, L + 141, 14.0)
    ts = np.arange(-26, 26.1, 0.5)
    rows = []
    pt = []
    for s in q:
        k = int(np.clip(np.searchsorted(c, s + s0) - 1, 0, len(c) - 2))
        d = (en[k + 1] - en[k]) / (c[k + 1] - c[k])
        p = en[k] + d * (s + s0 - c[k])
        pt.append([p + np.array([-d[1], d[0]]) * t for t in ts])
    X = np.array(
        [[T.transform(lo0 + p[0] / kx, la0 + p[1] / K) for p in r] for r in pt]
    )
    w = (
        rasterio.windows.from_bounds(
            X[..., 0].min() - 5,
            X[..., 1].min() - 5,
            X[..., 0].max() + 5,
            X[..., 1].max() + 5,
            f.transform,
        )
        .round_offsets()
        .round_lengths()
    )
    A = f.read(1, window=w)
    t = ~f.window_transform(w)
    i, j = t * (X[..., 0], X[..., 1])
    Z = A[j.astype(int), i.astype(int)]
    print(n, round(L))
    # best smooth path: 4-6 m wide flat strip (low spread) ; score = spread
    for r, s in enumerate(q):
        c5 = [
            (
                float(np.ptp(Z[r, k : k + 7])),
                float(ts[k + 3]),
                float(np.median(Z[r, k : k + 7])),
            )
            for k in range(len(ts) - 7)
        ]
        c5 = [x for x in c5 if x[0] < 0.6]
        o = []
        for x in sorted(c5):
            if all(abs(x[1] - y[1]) > 2.5 for y in o):
                o.append(x)
        print(round(s), " ".join("%g@%.1f" % (x[1], x[2]) for x in o[:6]))
