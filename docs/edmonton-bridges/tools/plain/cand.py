import collections
import csv
import json
import math

BT = __import__("json").load(open("batch.json"))
rows = list(csv.DictReader(open("../ab/Structure-Export.csv", encoding="utf-8-sig")))


def f(v):
    try:
        return float(v)
    except:
        return None


D = 111320.0


def d(a, b, c, e):
    return math.hypot((a - c) * D, (b - e) * D * math.cos(math.radians((a + c) / 2)))


pl = json.load(
    open("D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/placements.json")
)
P = {
    (p[1], p[2], k) for k, v in pl.items() if k[0] != "_" for l in v.values() for p in l
}
txt = ""
import glob

for p in glob.glob(
    "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/site_*.py"
) + glob.glob("D:/Code/msfs-airports/docs/edmonton-bridges/*.md"):
    txt += open(p, encoding="utf-8").read()
import re

known = set((a.lstrip("0"), b) for a, b in re.findall(r"\b(0?\d{4,5})-(\d)\b", txt))
# "77303-1 and -2", "-1, -2"
for m in re.finditer(r"\b(0?\d{4,5})-(\d)((?:(?:,| and|,? and)? ?-(\d))+)", txt):
    for x in re.findall(r"-(\d)", m.group(3)):
        known.add((m.group(1).lstrip("0"), x))
out = []
for r in rows:
    if r["STRUCTURE_TYPE"] not in (
        "MAJOR BRIDGE",
        "STANDARD BRIDGE",
        "Undefined BRIDGE",
    ):
        continue
    if r["STRUCTURE_STATUS"] not in ("IN SERVICE", "RSTRCT SERV", "CLOSED"):
        continue
    a, b = f(r["LATITUDE"]), f(r["LONGITUDE"])
    if not a:
        continue
    dist = d(a, b, *BT["centre"]) / 1000
    c = None
    if dist <= BT["rmax"]:
        c = "R"
    r2 = dict(
        id=r["FILE_NUMBER"].lstrip("0") + "-" + r["STRUCTURE_NUMBER"],
        lat=a,
        lon=b,
        dist=round(dist, 1),
        type=r["STRUCTURE_TYPE"].split()[0],
        L=f(r["NOMINAL_BRIDGE_LENGTH"]) or 0,
        W=f(r["GROSS_DECK_WIDTH"]),
        yr=r["FIRST_IN_SERVICE_YEAR"],
        desc=r["LOCATION_DESCRIPTION"],
        over=r["LOCATED_OVER"],
        use=r["PRIMARY_USAGE_CODE"],
        raw=r,
    )
    r2["known"] = (r["FILE_NUMBER"].lstrip("0"), r["STRUCTURE_NUMBER"]) in known
    r2["near"] = min((round(d(a, b, x, y)), k) for x, y, k in P)
    out.append(r2)
json.dump(out, open("ab.json", "w"))
R = [r for r in out if r["dist"] <= BT["rmax"]]
print(len(R), "in radius; >=20m:", sum(r["L"] >= 20 for r in R))
M = [r for r in R if not r["known"]]
for lo, hi in ((0, 10), (10, 15), (15, 20), (20, 30), (30, 50), (50, 100), (100, 9999)):
    print(
        lo,
        hi,
        "all",
        sum(lo <= r["L"] < hi for r in R),
        "missing",
        sum(lo <= r["L"] < hi for r in M),
        "of which major",
        sum(lo <= r["L"] < hi and r["type"] == "MAJOR" for r in M),
    )
