"""Join bridge ways that run on from one another (OSM splits a deck where its tags change)."""

import collections
import json
import math
import sys

raw, dst = sys.argv[1:3]
J = json.load(open(raw))
E = {e["id"]: e for e in J["elements"]}
gone = []
ok = (
    lambda e: e["tags"].get("bridge") not in (None, "no")
    and e.get("geometry")
    and (
        e["tags"].get("highway") not in (None, "proposed", "construction")
        or e["tags"].get("railway")
    )
)
PT = {"footway", "cycleway", "path", "steps"}


def cls(e):
    t = e["tags"]
    h = t.get("highway")
    return (
        "rail"
        if t.get("railway")
        else "path" if h in PT else "link" if h.endswith("_link") else "road"
    )


key = lambda p: (round(p["lat"], 6), round(p["lon"], 6))


def d(a, b):
    return (
        (b["lon"] - a["lon"]) * math.cos(math.radians(a["lat"])),
        b["lat"] - a["lat"],
    )


ch = True
while ch:
    ch = False
    N = collections.defaultdict(list)
    for e in E.values():
        if ok(e):
            for k in (0, -1):
                N[key(e["geometry"][k])].append((e["id"], k))
    for q in N.values():
        best = None
        for i in range(len(q)):
            for j in range(i + 1, len(q)):
                (a, ka), (b, kb) = q[i], q[j]
                A, B = E[a], E[b]
                if a == b or cls(A) != cls(B):
                    continue
                if (
                    (A["tags"].get("oneway") == "yes")
                    != (B["tags"].get("oneway") == "yes")
                    or A["tags"].get("oneway") == "yes"
                    and ka == kb
                ):
                    continue
                ga = A["geometry"] if ka == -1 else A["geometry"][::-1]
                gb = B["geometry"] if kb == 0 else B["geometry"][::-1]
                u, v = d(ga[-2], ga[-1]), d(gb[0], gb[1])
                cs = (u[0] * v[0] + u[1] * v[1]) / (
                    math.hypot(*u) * math.hypot(*v) + 1e-15
                )
                if cs > 0.97 and (best is None or cs > best[0]):
                    best = (cs, a, b, ga + gb[1:], ka)
        if best:
            _, a, b, g, ka = best
            if ka == 0:
                g = g[::-1]
            keep, lose = (a, b) if len(E[a]["tags"]) >= len(E[b]["tags"]) else (b, a)
            E[keep] = dict(E[keep], geometry=g)
            del E[lose]
            gone.append(lose)
            ch = True
            break
J["elements"] = list(E.values())
json.dump(J, open(dst, "w"))
json.dump(gone, open("joined.json", "w"))
print("joined", len(gone))
