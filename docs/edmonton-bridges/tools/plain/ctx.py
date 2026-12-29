import json
import os
import time
import urllib.parse
import urllib.request

S = json.load(open("sites.json"))
B = 24
for b in range(0, len(S), B):
    fn = f"../osm/ctx{b}.json"
    if os.path.exists(fn):
        continue
    pts = S[b : b + B]
    q = "[out:json][timeout:90];("
    for s in pts:
        c = "around:360,%.5f,%.5f" % tuple(s["c"])
        q += f'way({c})["highway"];way({c})["railway"];way({c})["waterway"];'
    q += ");out tags geom;"
    for k in range(6):
        try:
            r = urllib.request.urlopen(
                urllib.request.Request(
                    "https://overpass-api.de/api/interpreter",
                    data=urllib.parse.urlencode({"data": q}).encode(),
                    headers={"User-Agent": "scenery-research/1.0"},
                ),
                timeout=100,
            ).read()
            json.loads(r)
            open(fn, "wb").write(r)
            print(b, len(r), flush=True)
            break
        except Exception as e:
            print(b, str(e)[:80], flush=True)
            time.sleep(12)
    time.sleep(3)
print("done")
