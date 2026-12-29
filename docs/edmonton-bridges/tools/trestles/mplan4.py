import json
import math

exec(
    open("tprof.py")
    .read()
    .split("B='https")[0]
    .split("T=Transformer")[0]
    .replace(",rasterio", "")
    .replace("from pyproj import Transformer", "")
)
E = {e["id"]: e for e in json.load(open("tq.json"))["elements"]}
src = open("tprof.py").read()
exec(src[src.index("W=dict") : src.index("B='https")])
P = {}
for n, ws in W.items():
    if n == "lethbridge":
        continue
    g = [(p["lat"], p["lon"]) for w in ws for p in E[w]["geometry"]]
    la0, lo0 = g[0]
    kx = 111320 * math.cos(math.radians(la0))
    X = [((b - lo0) * kx, (a - la0) * 111300) for a, b in g]
    c = [0]
    [c.append(c[-1] + math.dist(a, b)) for a, b in zip(X, X[1:])]
    L = c[-1]

    def at(s):
        k = next((k for k in range(len(c) - 1) if s <= c[k + 1]), len(c) - 2)
        u = (s - c[k]) / (c[k + 1] - c[k])
        a, b = X[k], X[k + 1]
        return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u

    N = max(6, round(L / 20))
    st = (
        [-150, -90, -50, -25, -8]
        + [L * i / N for i in range(N + 1)]
        + [L + q for q in (8, 25, 50, 90, 150)]
    )
    rows = [
        [round(s, 1), 0, None, 0, [la0 + at(s)[1] / 111300, lo0 + at(s)[0] / kx]]
        for s in st
    ]
    P[n] = dict(lat=la0, lon=lo0, L=L, segs=[dict(rows=rows)])
json.dump(P, open("mplan4.json", "w"))
print(len(P), sum(len(p["segs"][0]["rows"]) for p in P.values()))
