import collections
import glob
import json
import math
import re

from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon

BT = json.load(open("batch.json"))
MAIN = json.load(open("main.json"))
LA = (BT["bbox"][0] + BT["bbox"][2]) / 2
KX = 111320 * math.cos(math.radians(LA))
KZ = 111250
xy = lambda la, lo: ((lo + 113.5) * KX, (la - 53.5) * KZ)
pl = json.load(
    open("D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/placements.json")
)
polys = []
nm = []
for k, v in pl["_exclusions"].items():
    for t, alt, vs in v:
        if len(vs) >= 3:
            polys.append(Polygon([xy(*p[:2]) for p in vs]).buffer(0))
            nm.append(k)
for k, v in pl.items():
    if k[0] == "_":
        continue
    for l in v.values():
        for p in l:
            polys.append(Point(xy(p[1], p[2])).buffer(1))
            nm.append(k)
tree = STRtree(polys)


def ours(g, r=12):
    i = tree.query(g.buffer(r))
    i = [j for j in i if polys[j].distance(g) < r]
    return nm[i[0]] if i else None


ways = set()
for p in glob.glob("D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/site_*.py"):
    ways |= set(map(int, re.findall(r"way=(\d{6,})", open(p, encoding="utf-8").read())))
els = {}
for fn in (MAIN[:-5],):
    for e in json.load(open(f"../osm/{fn}.json"))["elements"]:
        if (
            e.get("tags", {}).get("bridge")
            and e.get("geometry")
            and e["tags"]["bridge"] != "no"
        ):
            els[e["id"]] = e
O = []
for e in els.values():
    t = e["tags"]
    g = LineString([xy(p["lat"], p["lon"]) for p in e["geometry"]])
    c = g.interpolate(0.5, True)
    la, lo = c.y / KZ + 53.5, c.x / KX - 113.5
    o = dict(
        id=e["id"],
        lat=la,
        lon=lo,
        L=round(g.length, 1),
        hw=t.get("highway"),
        rail=t.get("railway"),
        name=t.get("name") or t.get("ref"),
        tags=t,
        g=g,
        R=math.hypot(c.x - xy(*BT["centre"])[0], c.y - xy(*BT["centre"])[1]) / 1000,
    )
    o["ours"] = "way" if e["id"] in ways else ours(g)
    if o["R"] <= BT["rmax"]:
        O.append(o)
A = json.load(open("ab.json"))
at = STRtree([o["g"] for o in O])
used = set()
for a in A:
    if not (
        BT["bbox"][0] < a["lat"] < BT["bbox"][2]
        and BT["bbox"][1] < a["lon"] < BT["bbox"][3]
        and a["dist"] <= BT["rmax"]
    ):
        a["skip"] = 1
        continue
    p = Point(xy(a["lat"], a["lon"]))
    a["ours"] = ours(p, 40)
    i = [
        (O[j]["g"].distance(p), j)
        for j in at.query(p.buffer(120))
        if O[j]["g"].distance(p) < 120
    ]
    a["osm"] = [(round(d), O[j]["id"]) for d, j in sorted(i)][:6]
    for d, j in i:
        O[j].setdefault("ab", []).append(a["id"])
hw = json.load(open("../osm/" + MAIN))["elements"]
H = [
    LineString([xy(p["lat"], p["lon"]) for p in e["geometry"]])
    for e in hw
    if e.get("geometry")
    and re.search(BT["ref"], e["tags"].get("ref", ""))
    and e["tags"].get("highway") in ("motorway", "trunk")
]
from shapely.ops import unary_union

HU = unary_union(H)
for o in O:
    o["dh"] = o["g"].distance(HU)
for a in A:
    if "skip" not in a:
        a["dh"] = HU.distance(Point(xy(a["lat"], a["lon"])))
json.dump([{k: v for k, v in o.items() if k != "g"} for o in O], open("O.json", "w"))
json.dump([a for a in A if "skip" not in a], open("A.json", "w"))
kind = lambda o: (
    "rail"
    if o["rail"]
    else (
        "path"
        if o["hw"]
        in ("footway", "cycleway", "path", "steps", "track", "bridleway", "pedestrian")
        else "road" if o["hw"] else "other"
    )
)
C = collections.Counter(
    (kind(o), "<350" if o["dh"] < 350 else "350-700", "ours" if o["ours"] else "new")
    for o in O
)
print(C)
for o in sorted(O, key=lambda o: o["dh"]):
    if (
        o["dh"] >= 350
        and kind(o) != "path"
        or kind(o) == "other"
        or o["hw"] in ("proposed", "construction")
    ):
        print(
            o["id"],
            "%.4f %.4f" % (o["lat"], o["lon"]),
            o["hw"] or o["rail"],
            o["name"],
            "L%g" % o["L"],
            "d%d" % o["dh"],
            o.get("ab", [])[:3],
            o["tags"].get("proposed") or o["tags"].get("construction") or "",
        )
print("Alberta within 350 m, >=20 m, no OSM:")
for a in A:
    if "skip" not in a and a["dh"] < 700 and a["L"] >= 15 and not a["osm"]:
        print(
            a["id"],
            a["lat"],
            a["lon"],
            a["L"],
            a["yr"],
            a["desc"],
            "|",
            a["over"],
            round(a["dh"]),
        )
R = [a for a in A if "skip" not in a and a["dh"] < 700]
print("Alberta near ring", len(R), ">=20m", sum(a["L"] >= 20 for a in R))
print(collections.Counter(a["yr"] for a in R if a["L"] >= 20).most_common(40))
