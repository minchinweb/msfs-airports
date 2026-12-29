from concurrent.futures import ThreadPoolExecutor
import csv
import json
import math
import os
import sys

import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.windows import from_bounds

os.environ.update(
    GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    CPL_VSIL_CURL_CACHE_SIZE="64000000",
    GDAL_HTTP_MULTIRANGE="YES",
    GDAL_HTTP_TIMEOUT="40",
    GDAL_HTTP_MAX_RETRY="3",
    CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif",
)
T = Transformer.from_crs(4326, 3979, always_xy=True)
S = json.load(open("sites.json"))
U = "/vsicurl/https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-mosaic-1m/%s-mosaic-1m-%s.tif"
import threading

L = threading.local()


def ds(t, k):
    if not hasattr(L, "d"):
        L.d = {}
    if (t, k) not in L.d:
        L.d[t, k] = rasterio.open(U % (t, k))
    return L.d[t, k]


def one(i):
    fn = f"lid/{i}.npz"
    if os.path.exists(fn):
        return
    s = S[i]
    t = s.get("tile")
    pts = [p for w in s["ways"] for p in geo[w["id"]]]
    X, Y = T.transform([p[1] for p in pts], [p[0] for p in pts])
    m = 130
    b = (min(X) - m, min(Y) - m, max(X) + m, max(Y) + m)
    for tt in ([t] if t else ["3_4", "3_3"]):
        try:
            o = {}
            for k in ("dsm", "dtm"):
                d = ds(tt, k)
                w = from_bounds(*b, d.transform).round_offsets().round_lengths()
                a = d.read(1, window=w, boundless=True, fill_value=d.nodata).astype(
                    "f4"
                )
                a[a == d.nodata] = np.nan
                o[k] = a
                tr = d.window_transform(w)
            if np.isfinite(o["dtm"]).mean() < 0.3:
                continue
            np.savez_compressed(fn, x0=tr.c, y0=tr.f, **o)
            return
        except Exception as e:
            err = str(e)[:80]
            print(i, tt, err, flush=True)
    print(i, "none", flush=True)


geo = {}
for f in os.listdir("../osm"):
    if f.endswith(".json"):
        for e in json.load(open("../osm/" + f))["elements"]:
            if e.get("geometry") and e["type"] == "way":
                geo[e["id"]] = [(p["lat"], p["lon"]) for p in e["geometry"]]
if __name__ == "__main__":
    os.makedirs("lid", exist_ok=True)
    a, b = int(sys.argv[1]), int(sys.argv[2])
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(one, range(a, min(b, len(S)))))
    print("done", a, b)
