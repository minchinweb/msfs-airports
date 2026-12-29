import json
import math
import re

from shapely.geometry import LineString, Point

BT = json.load(open("batch.json"))
MAIN = json.load(open("main.json"))
LA = (BT["bbox"][0] + BT["bbox"][2]) / 2
O = json.load(open("O.json"))
A = {a["id"]: a for a in json.load(open("A.json"))}
geo = {}
for fn in (MAIN[:-5],):
    for e in json.load(open(f"../osm/{fn}.json"))["elements"]:
        if e.get("geometry"):
            geo[e["id"]] = e["geometry"]
KX = 111320 * math.cos(math.radians(LA))
KZ = 111250
xy = lambda la, lo: ((lo + 113.5) * KX, (la - 53.5) * KZ)
P = {"footway", "cycleway", "path", "steps", "track", "bridleway", "pedestrian"}
sel = []
left = []
for o in O:
    if o["ours"]:
        continue
    if o["dh"] >= 350 and o["id"] not in BT["extra"]:
        continue
    t = o["tags"]
    hw = o["hw"]
    rail = o["rail"]
    if (
        hw in ("proposed", "construction")
        or rail in ("proposed", "razed", "construction")
        or not (hw or rail)
    ):
        continue
    k = (
        "rail"
        if rail
        else "path" if hw in P and not (hw == "track" and o["L"] > 40) else "road"
    )
    ab = [a for a in o.get("ab", []) if A[a]["L"] > 1]
    # Alberta record that is most like it
    L = o["L"]
    near = [A[a]["L"] for a in ab]
    LL = min(near, key=lambda x: abs(x - L)) if near else L
    if abs(LL - L) > max(12, 0.35 * L):
        LL = L
    board = (
        t.get("bridge") == "boardwalk"
        or "oardwalk" in (o["name"] or "")
        or (k == "path" and t.get("surface") == "wood" and not ab)
    )
    o["k"] = k
    o["LL"] = LL
    if board:
        left.append((o, "boardwalk"))
        continue
    if (k == "path" and max(L, LL) < 40) or (k != "path" and LL < 20):
        left.append((o, "small"))
        continue
    o["g"] = LineString([xy(p["lat"], p["lon"]) for p in geo[o["id"]]])
    sel.append(o)
S = []
for o in sorted(sel, key=lambda o: (o["k"] == "path", -o["L"])):
    for s in S:
        if min(o["g"].distance(q["g"]) for q in s) < 45:
            s.append(o)
            break
    else:
        S.append([o])
# merge
ch = True
while ch:
    ch = False
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            if min(a["g"].distance(b["g"]) for a in S[i] for b in S[j]) < 45:
                S[i] += S.pop(j)
                ch = True
                break
        if ch:
            break
out = []
for s in S:
    c = [sum(o["lat"] for o in s) / len(s), sum(o["lon"] for o in s) / len(s)]
    ab = sorted({a for o in s for a in o.get("ab", [])})
    out.append(
        dict(
            c=c,
            ways=[
                dict(
                    id=o["id"],
                    k=o["k"],
                    hw=o["hw"] or o["rail"],
                    L=o["L"],
                    name=o["name"],
                    layer=o["tags"].get("layer"),
                )
                for o in s
            ],
            ab=ab,
            R=round(min(o["R"] for o in s), 1),
            dh=min(o["dh"] for o in s),
        )
    )
out.sort(key=lambda s: (False, -round(s["c"][0], 2), s["c"][1]))
json.dump(out, open("sites.json", "w"))
json.dump(
    [
        dict(
            id=o["id"],
            lat=o["lat"],
            lon=o["lon"],
            L=o["L"],
            why=w,
            name=o["name"],
            k=o["k"],
            R=o["R"],
            ab=o.get("ab", []),
        )
        for o, w in left
    ],
    open("left.json", "w"),
)
import collections

print(
    len(out),
    "sites;",
    sum(True for s in out),
    "in radius; ways",
    sum(len(s["ways"]) for s in out),
)
print(collections.Counter(w for _, w in left))
print(collections.Counter(s["ways"][0]["k"] for s in out))
print(
    "multi",
    [
        (round(s["c"][0], 3), round(s["c"][1], 3), len(s["ways"]))
        for s in out
        if len(s["ways"]) > 4
    ],
)
