"""The highway in batch.json and every bridge within 700 m of it, in slices from west to east."""

import collections
from concurrent.futures import ThreadPoolExecutor
import json
import re
import time
import urllib.parse
import urllib.request

B = json.load(open("batch.json"))
s, w, n, e = B["bbox"]
N = B.get("slices", 3)


def go(k):
    a, b = w + (e - w) * k / N, w + (e - w) * (k + 1) / N
    q = """[out:json][timeout:60];
way(%.4f,%.4f,%.4f,%.4f)["highway"~"^(motorway|trunk)$"]["ref"~"%s"]->.h;
.h out tags geom;
way(around.h:700)["bridge"]["bridge"!="no"];
out tags geom;""" % (s, a, n, b, B["ref"])
    for t in range(12):
        time.sleep(4)
        try:
            return json.loads(
                urllib.request.urlopen(
                    urllib.request.Request(
                        "https://overpass-api.de/api/interpreter",
                        data=urllib.parse.urlencode({"data": q}).encode(),
                        headers={"User-Agent": "scenery-research/1.0"},
                    ),
                    timeout=70,
                ).read()
            )["elements"]
        except Exception as x:
            print(k, x, flush=True)
            time.sleep(75)
    raise SystemExit("no answer for slice %d" % k)


with ThreadPoolExecutor(1) as p:
    R = list(p.map(go, range(N)))
E = {x["id"]: x for r in R for x in r}
E = list(E.values())
json.dump(dict(elements=E), open("../osm/" + B["raw"], "w"))
H = [
    x
    for x in E
    if re.search(B["ref"], x["tags"].get("ref", ""))
    and x["tags"].get("highway") in ("motorway", "trunk")
]
K = [x for x in E if x["tags"].get("bridge")]
print(len(E), "highway ways", len(H), "bridge ways", len(K))
print(
    collections.Counter(
        x["tags"].get("highway") or "rail:" + str(x["tags"].get("railway")) for x in K
    )
)
print(collections.Counter(x["tags"].get("name") for x in H).most_common(8))
lo = [p["lon"] for x in H for p in x["geometry"]]
print(min(lo), max(lo))
