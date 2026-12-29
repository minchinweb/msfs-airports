"""LiDAR surface along a deck (highest and median within 1 m of the line) and the ground. along.py STEP WAY..."""

import json
import math
import sys

import numpy as np
from pyproj import Transformer

T = Transformer.from_crs(4326, 3979, always_xy=True)
M = json.load(open("merged.json"))
W = set(sys.argv[2:])
st = float(sys.argv[1])
for i, n, D in M["sites"]:
    for d in D:
        if str(d["way"]) not in W:
            continue
        Z = np.load(f"lid/{i}.npz")
        N = d["nodes"]
        k = [0]
        for a, b in zip(N, N[1:]):
            k.append(
                k[-1]
                + math.hypot(
                    (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])),
                    (a[0] - b[0]) * 111290,
                )
            )

        def at(s):
            j = max(q for q in range(len(k) - 1) if k[q] <= s)
            u = (s - k[j]) / ((k[j + 1] - k[j]) or 1)
            return T.transform(
                N[j][1] + (N[j + 1][1] - N[j][1]) * u,
                N[j][0] + (N[j + 1][0] - N[j][0]) * u,
            )

        print(n, d["way"], d["name"], "a0", d["a0"], "L", d["L"], "lev", d["lev"])
        o = []
        for s in np.arange(-24, d["L"] + 24, st):
            q = d["a0"] + s
            if not 0 < q < k[-1]:
                continue
            x, y = at(q)
            r, c = int(Z["y0"] - y), int(x - Z["x0"])
            g = Z["dsm"][r - 1 : r + 2, c - 1 : c + 2]
            o.append(
                "%d:%.1f/%.1f(%.1f)"
                % (s, np.nanmedian(g), np.nanmax(g), Z["dtm"][r, c])
            )
        print("  ", " ".join(o))
