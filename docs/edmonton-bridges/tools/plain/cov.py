from concurrent.futures import ThreadPoolExecutor as T
import json
import sys

from pyproj import Transformer
import rasterio

S = json.load(open("sites.json"))
tr = Transformer.from_crs(4326, 3979, always_xy=True)
U = "/vsicurl/https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-mosaic-1m/%s-mosaic-1m-dsm.tif"
import os

os.environ["GDAL_DISABLE_READDIR_ON_OPEN"] = "EMPTY_DIR"
os.environ["GDAL_HTTP_TIMEOUT"] = "20"


def go(t):
    r = {}
    try:
        with rasterio.open(U % t) as d:
            b = d.bounds
            pts = [(i, tr.transform(s["c"][1], s["c"][0])) for i, s in enumerate(S)]
            pts = [
                (i, p)
                for i, p in pts
                if b.left < p[0] < b.right and b.bottom < p[1] < b.top
            ]
            for (i, _), v in zip(pts, d.sample([p for _, p in pts])):
                r[i] = None if v[0] == d.nodata else float(v[0])
        return t, str(b), r
    except Exception as e:
        return t, str(e)[:80], r


for t, b, r in T(4).map(go, sys.argv[1:]):
    print(t, b, len(r), "valid", sum(v is not None for v in r.values()))
    for i, v in r.items():
        if v is not None:
            S[i]["tile"] = t
json.dump(S, open("sites.json", "w"))
print(
    "no lidar",
    [
        (i, round(s["c"][0], 3), round(s["c"][1], 3))
        for i, s in enumerate(S)
        if "tile" not in s
    ],
)
