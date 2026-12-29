"""Decks and approaches that run into another deck. Usage: clash.py  (reads merged.json)"""

import json
import math

from shapely import STRtree
from shapely.geometry import LineString, Polygon

M = json.load(open("merged.json"))
la0 = M["sites"][0][2][0]["nodes"][0][0]
lo0 = M["sites"][0][2][0]["nodes"][0][1]
kx = 111320 * math.cos(math.radians(la0))
from shapely.ops import substring


def strip(d, a, b):
    g = LineString([((o - lo0) * kx, (l - la0) * 111290.0) for l, o in d["nodes"]])
    s = substring(g, max(0, d["a0"] + a), min(g.length, d["a0"] + b))
    lo, hi = d["t"]
    if s.geom_type != "LineString" or s.length < 1:
        return None
    c = list(s.coords)
    N = []
    for i, p in enumerate(c):
        q, r = c[max(i - 1, 0)], c[min(i + 1, len(c) - 1)]
        l = math.dist(q, r) or 1
        N.append((-(r[1] - q[1]) / l, (r[0] - q[0]) / l))
    e = lambda t: [(p[0] + n[0] * t, p[1] + n[1] * t) for p, n in zip(c, N)]
    return Polygon(e(lo + 0.3) + e(hi - 0.3)[::-1]).buffer(0)


L = [(n, d) for i, n, D in M["sites"] for d in D]
K = [strip(d, 0, d["L"]) for n, d in L]
T = STRtree(K)


def lev(d, s):
    e = d["lev"]
    L = d["L"]
    s = min(max(s, 0), L)
    return (
        e[0]
        + (e[2] - e[0]) * s / L
        + (e[1] - (e[0] + e[2]) / 2) * 4 * s / L * (1 - s / L)
    )


def where(d, p):
    g = LineString([((o - lo0) * kx, (l - la0) * 111290.0) for l, o in d["nodes"]])
    return g.project(p) - d["a0"]


def run():
    out = []
    for a, (n, d) in enumerate(L):
        for b in T.query(K[a]):
            if b > a:
                I = K[a].intersection(K[b])
                if I.area > 3:
                    c = I.centroid
                    dz = lev(d, where(d, c)) - lev(L[b][1], where(L[b][1], c))
                    if abs(dz) < 5.5:
                        out.append(
                            (
                                "deck",
                                n,
                                d["way"],
                                L[b][0],
                                L[b][1]["way"],
                                round(I.area),
                                round(dz, 1),
                            )
                        )
        for sg in (-1, 1):
            if sg in d.get("noapp", []):
                continue
            S = strip(d, -45, 0) if sg < 0 else strip(d, d["L"], d["L"] + 45)
            if S is None:
                continue
            for b in T.query(S):
                if b == a:
                    continue
                I = S.intersection(K[b])
                if I.area > 3:
                    c = I.centroid
                    dz = lev(d, where(d, c)) - lev(L[b][1], where(L[b][1], c))
                    g = LineString(
                        [((o - lo0) * kx, (l - la0) * 111290.0) for l, o in d["nodes"]]
                    )
                    dist = min(
                        abs(
                            g.project(__import__("shapely").Point(p))
                            - d["a0"]
                            - (0 if sg < 0 else d["L"])
                        )
                        for p in I.convex_hull.exterior.coords
                    )
                    if abs(dz) < 9:
                        out.append(
                            (
                                "app",
                                n,
                                d["way"],
                                sg,
                                L[b][0],
                                L[b][1]["way"],
                                round(I.area),
                                round(dz, 1),
                                round(dist),
                            )
                        )
    return out


if __name__ == "__main__":
    for r in run():
        print(*r)
    for n, d in L:
        p = [((o - lo0) * kx, (l - la0) * 111290.0) for l, o in d["nodes"]]
        s = 0
        for a, b, c in zip(p, p[1:], p[2:]):
            s += math.dist(a, b)
            u = math.atan2(b[1] - a[1], b[0] - a[0])
            v = math.atan2(c[1] - b[1], c[0] - b[0])
            t = abs((math.degrees(v - u) + 180) % 360 - 180)
            if (
                t > 14
                and d["a0"] - 10 < s < d["a0"] + d["L"] + 10
                and d["kind"] != "path"
            ):
                print(
                    "kink",
                    n,
                    d["way"],
                    round(t),
                    "at",
                    round(s - d["a0"]),
                    "of",
                    d["L"],
                )
