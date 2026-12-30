"""Every OSM building, tagged or not, near each roof that build.py could not match to OSM.

python -I fetch-near.py tall-buildings.csv DATA_DIR/osm-near.json
"""

from concurrent.futures import ThreadPoolExecutor
import csv
import json
import sys
import time
import urllib.parse
import urllib.request

R = [
    r
    for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))
    if "no OSM building here" in r["note"]
]


def f(c):
    q = (
        "[out:json][timeout:50];("
        + "".join(f"wr[building](around:60,{r['lat']},{r['lon']});" for r in c)
        + ");out tags geom;"
    )
    for k in range(4):
        try:
            return json.load(
                urllib.request.urlopen(
                    urllib.request.Request(
                        "https://overpass-api.de/api/interpreter",
                        urllib.parse.urlencode({"data": q}).encode(),
                        {"User-Agent": "building-survey/1.0"},
                    ),
                    timeout=70,
                )
            )["elements"]
        except Exception as e:
            print("retry", e, flush=True)
            time.sleep(5 * (k + 1))
    raise SystemExit("failed")


ch = [R[i : i + 90] for i in range(0, len(R), 90)]
with ThreadPoolExecutor(2) as p:
    E = {(e["type"], e["id"]): e for x in p.map(f, ch) for e in x}
json.dump({"elements": list(E.values())}, open(sys.argv[2], "w"))
print(len(R), "roofs", len(E), "buildings")
