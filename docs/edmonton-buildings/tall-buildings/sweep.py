"""Find City roofs listed under 12 m that the LiDAR shows are tall.   python -I sweep.py DATA_DIR

Samples a 4 m overview of DSM minus DTM over every City roof of 200 m2 or more listed below 12 m, and
appends those whose median is 13 m or more to DATA_DIR/roofs.json. Run it before measure.py.
"""

from concurrent.futures import ThreadPoolExecutor
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.features import rasterize
from rasterio.windows import from_bounds
from scipy import ndimage
from shapely import transform as tf
from shapely.geometry import shape

DATA = sys.argv[1]
t0 = time.time()
os.environ.update(
    GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    GDAL_HTTP_MAX_RETRY="4",
    GDAL_HTTP_RETRY_DELAY="1",
)
API = "https://data.edmonton.ca/resource/jpxi-a9a5.json?"
URL = "/vsicurl/https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-lidar/AB-Edmonton-1m-%s.tif"
COLS = "layer,building_height,elevation_ground,elevation_rooftop,area,the_geom"
to3979 = Transformer.from_crs(4326, 3979, always_xy=True)


def query(q):
    for k in range(4):
        try:
            r = urllib.request.Request(
                API + urllib.parse.urlencode({"$query": q}),
                headers={"User-Agent": "Mozilla/5.0"},
            )
            return json.load(urllib.request.urlopen(r, timeout=90))
        except OSError as e:
            err = e
            time.sleep(3 * (k + 1))
    raise err


W = "where area>=200 and building_height<12"
total = int(query(f"select count(*) as n {W}")[0]["n"])
with ThreadPoolExecutor(4) as ex:
    roofs = [
        r
        for p in ex.map(
            lambda o: query(f"select {COLS} {W} order by :id limit 5000 offset {o}"),
            range(0, total, 5000),
        )
        for r in p
    ]
print(len(roofs), "of", total, "roofs", f"{time.time() - t0:.0f} s", flush=True)
assert len(roofs) == total
G = [
    tf(
        shape(r["the_geom"]),
        lambda a: np.column_stack(to3979.transform(a[:, 0], a[:, 1])),
    )
    for r in roofs
]
B = np.array([g.bounds for g in G])
x0, y0 = B[:, :2].min(0) - 8
x1, y1 = B[:, 2:].max(0) + 8
N = 4
ys = np.linspace(y0, y1, 9)


def strip(a):
    kind, lo, hi = a
    with rasterio.open(URL % kind) as ds:
        w = from_bounds(x0, lo, x1, hi, ds.transform)
        z = ds.read(
            1,
            window=w,
            boundless=False,
            masked=True,
            out_shape=(int((hi - lo) / N), int((x1 - x0) / N)),
        )
        return z.astype("f4").filled(np.nan)


jobs = [(k, ys[i], ys[i + 1]) for k in ("dsm", "dtm") for i in range(8)]
with ThreadPoolExecutor(8) as ex:
    Z = list(ex.map(strip, jobs))
print("LiDAR read", f"{time.time() - t0:.0f} s", flush=True)
found = []
for i in range(8):
    h = Z[i] - Z[i + 8]
    lo, hi = ys[i], ys[i + 1]
    tr = rasterio.transform.from_bounds(x0, lo, x1, hi, h.shape[1], h.shape[0])
    idx = [j for j in range(len(G)) if lo <= (B[j, 1] + B[j, 3]) / 2 < hi]
    lab = rasterize(((G[j], j + 1) for j in idx), h.shape, transform=tr, dtype="int32")
    lab[np.isnan(h)] = 0
    ids = np.unique(lab)
    ids = ids[ids > 0]
    med = ndimage.median(h, lab, ids)
    found += [(float(v), roofs[j - 1]) for j, v in zip(ids, med) if v >= 13]
path = f"{DATA}/roofs.json"
have = json.load(open(path, encoding="utf8"))
seen = {json.dumps(r["the_geom"]) for r in have}
new = [r for v, r in found if json.dumps(r["the_geom"]) not in seen]
json.dump(have + new, open(path, "w", encoding="utf8"))
print(
    len(found),
    "tall roofs with a low City height;",
    len(new),
    "added",
    f"{time.time() - t0:.0f} s",
)
for v, r in sorted(found, key=lambda f: -f[0])[:25]:
    c = shape(r["the_geom"]).centroid
    print(
        f"{v:.0f} m, City {r['building_height']}, {float(r['area']):.0f} m2, {c.y:.5f} {c.x:.5f} {r['layer']}"
    )
