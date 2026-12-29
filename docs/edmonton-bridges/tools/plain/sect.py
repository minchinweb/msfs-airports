"""LiDAR height above the ground across and along a deck. sect.py WAY..."""

import json
import math
import sys

import numpy as np
from pyproj import Transformer

T = Transformer.from_crs(4326, 3979, always_xy=True)
M = json.load(open("merged.json"))
for i, n, D in M["sites"]:
    for d in D:
        if str(d["way"]) not in sys.argv[1:]:
            continue
        Z = np.load(f"lid/{i}.npz")
        P = [T.transform(o, l) for l, o in d["nodes"]]
        k = 1 / (
            math.dist(P[0], P[-1])
            / sum(
                [
                    math.dist(
                        (
                            (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])),
                            (a[0] - b[0]) * 111290,
                        ),
                        (0, 0),
                    )
                    for a, b in [(d["nodes"][0], d["nodes"][-1])]
                ]
            )
        )

        def at(s):
            s = s / k
            for a, b in zip(P, P[1:]):
                l = math.dist(a, b)
                if s <= l or b == P[-1]:
                    return (
                        a[0] + (b[0] - a[0]) * s / l,
                        a[1] + (b[1] - a[1]) * s / l,
                        (b[0] - a[0]) / l,
                        (b[1] - a[1]) / l,
                    )
                s -= l

        def v(g, s, t):
            x, y, ux, uy = at(d["a0"] + s)
            x -= uy * t / k
            y += ux * t / k
            r, c = int(Z["y0"] - y), int(x - Z["x0"])
            return g[r, c] if 0 <= r < g.shape[0] and 0 <= c < g.shape[1] else np.nan

        print(n, d["way"], d["name"], "L", d["L"], "t", d["t"], "lev", d["lev"])
        ds, dt = Z["dsm"], Z["dtm"]
        for s in np.linspace(-40, d["L"] + 40, 15):
            print(
                "%5.0f" % s,
                " ".join("%3.0f" % ((v(ds, s, t) - 1000)) for t in range(-36, 37, 4)),
                "| dtm",
                " ".join("%3.0f" % (v(dt, s, t) - 1000) for t in (-12, 0, 12)),
            )
