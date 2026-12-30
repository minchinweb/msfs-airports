"""Measure candidate tall buildings and structures on the 2018 LiDAR (DSM minus DTM).

    python -I measure.py DATA_DIR

DATA_DIR holds roofs.json (City Rooflines), osm.json and osm-near.json (Overpass); see README.md.
Writes DATA_DIR/measured.json, and reuses the single-part results already in it (delete it to start over). Needs rasterio pyproj numpy shapely scipy.
"""

from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import sys
import threading
import time

import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.features import geometry_mask
from rasterio.windows import Window, from_bounds
from scipy import ndimage
from shapely.geometry import LineString, Point, Polygon, mapping, shape
from shapely.ops import polygonize, transform, unary_union
from shapely.strtree import STRtree

DATA = sys.argv[1]
URL = "/vsicurl/https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-lidar/%s-1m-%s.tif"
ITEMS = ("AB-Edmonton", "NRCAN-Edmonton_2018")
to3776 = Transformer.from_crs(4326, 3776, always_xy=True).transform
to3979 = Transformer.from_crs(4326, 3979, always_xy=True).transform
back = Transformer.from_crs(3979, 4326, always_xy=True).transform
os.environ.update(
    GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    GDAL_HTTP_MAX_RETRY="4",
    GDAL_HTTP_RETRY_DELAY="1",
    GDAL_CACHEMAX="1024",
    VSI_CACHE="TRUE",
)
local = threading.local()


def num(s):
    m = re.match(r"\s*([\d.]+)\s*(m|ft|')?", s or "")
    if not m:
        return None
    try:
        v = float(m[1])
    except ValueError:
        return None
    return v * 0.3048 if m[2] in ("ft", "'") else v


def osm_geom(e):
    line = lambda g: [(p["lon"], p["lat"]) for p in g if p]
    if e["type"] == "node":
        return Point(e["lon"], e["lat"])
    if e["type"] == "way":
        c = line(e.get("geometry", []))
        if len(c) >= 4 and c[0] == c[-1]:
            return Polygon(c).buffer(0)
        return LineString(c).centroid if len(c) > 1 else None
    ls = [
        LineString(line(m["geometry"]))
        for m in e.get("members", [])
        if m.get("role") != "inner" and len(m.get("geometry") or []) > 1
    ]
    ps = list(polygonize(unary_union(ls))) if ls else []
    return unary_union(ps) if ps else None


def read(kind, b):
    if not hasattr(local, "ds"):
        local.ds = {}
    out = None
    for it in ITEMS:
        k = (it, kind)
        if k not in local.ds:
            local.ds[k] = rasterio.open(URL % k)
        ds = local.ds[k]
        w = from_bounds(*b, ds.transform)
        w = Window(int(w.col_off), int(w.row_off), int(b[2] - b[0]), int(b[3] - b[1]))
        a = ds.read(1, window=w, boundless=True, fill_value=ds.nodata).astype("f4")
        a[(a == ds.nodata) | (a < -100)] = np.nan
        if out is None:
            out, tr = a, ds.window_transform(w)
        else:
            out = np.where(np.isnan(out), a, out)
        if not np.isnan(out).any():
            break
    return out, tr


def split(h, mask, lo):
    """Separate towers that share an outline: cut where two parts each rise 10 m above the cut."""
    top = np.nanpercentile(h[mask], 98)
    for t in np.arange(max(lo, 12) + 4, top - 8, 4):
        lab, n = ndimage.label(mask & (h > t))
        parts = [lab == i for i in range(1, n + 1) if (lab == i).sum() >= 200]
        parts = [p for p in parts if np.nanpercentile(h[p], 90) > t + 10]
        if len(parts) > 1:
            return [q for p in parts for q in split(h, p, t)]
    return [mask]


def measure(c):
    g = transform(to3979, c["g"])
    if c["kind"] == "structure":
        g = g.buffer(8)
    x0, y0, x1, y1 = g.bounds
    b = (np.floor(x0) - 4, np.floor(y0) - 4, np.ceil(x1) + 4, np.ceil(y1) + 4)
    for k in range(3):
        try:
            s, tr = read("dsm", b)
            t, _ = read("dtm", b)
            break
        except rasterio.errors.RasterioError as e:
            err = str(e)
            time.sleep(1 + k)
            local.ds = {}
    else:
        return {"error": err}
    h = s - t
    m = geometry_mask([mapping(g)], h.shape, tr, invert=True) & ~np.isnan(h)
    if m.sum() < 4:
        return {"parts": []}
    if c["kind"] == "structure":
        i = np.unravel_index(np.argmax(np.where(m, h, -9)), h.shape)
        return {"parts": [{"h": round(float(h[i]), 1), "n": 0}]}
    parts = split(h, m, 12) if np.nanpercentile(h[m], 98) > 25 else [m]
    own = {}
    for k, og in c.get("ogs", {}).items():  # which tower each OSM outline belongs to
        om = geometry_mask([mapping(transform(to3979, og))], h.shape, tr, invert=True)
        own[k] = int(np.argmax([(p & om).sum() for p in parts]))
    out = []
    for p in parts:
        top = float(np.nanpercentile(h[p], 98))
        hi = p & (h > max(0.6 * top, 3))
        r, q = np.nonzero(hi if hi.any() else p)
        lon, lat = back(*(tr * (float(q.mean()) + 0.5, float(r.mean()) + 0.5)))
        out.append(
            {
                "h": round(top, 1),
                "med": round(float(np.nanmedian(h[p])), 1),
                "lat": lat,
                "lon": lon,
                "n": int(p.sum()),
                "share12": round(float((h[p] > 12).mean()), 2),
            }
        )
    return {"parts": out, "own": own}


def load():
    seen = {}
    for f in ("osm.json", "osm-near.json"):
        for e in json.load(open(f"{DATA}/{f}", encoding="utf8"))["elements"]:
            if e["type"] != "relation" or "members" in e:
                seen.setdefault((e["type"], e["id"]), e)
    return seen.values()


def main():
    try:
        old = {
            m["id"]: m
            for m in json.load(open(f"{DATA}/measured.json", encoding="utf8"))
        }
    except FileNotFoundError:
        old = {}
    cands = []
    for i, r in enumerate(json.load(open(f"{DATA}/roofs.json", encoding="utf8"))):
        g = shape(r["the_geom"]).buffer(0)
        cands.append(
            {
                "id": f"city{i}",
                "kind": "building",
                "g": g,
                "city_h": float(r["building_height"]),
                "layer": r["layer"],
                "tags": {},
            }
        )
    ncity = len(cands)
    tree = STRtree([transform(to3776, c["g"]) for c in cands])
    osm = {}
    for e in load():
        t = e.get("tags", {})
        g = osm_geom(e)
        if g is None or g.is_empty:
            continue
        o = {
            "id": e["type"][0] + str(e["id"]),
            "g": g,
            "tags": t,
            "m": transform(to3776, g),
        }
        o["osm_h"] = num(t.get("height"))
        o["lev"] = num(t.get("building:levels"))
        if t.get("man_made") in (
            "tower",
            "mast",
            "chimney",
            "communications_tower",
            "water_tower",
            "flare",
            "silo",
        ) or ("man_made" in t and "building" not in t):
            o["kind"] = "structure"
            osm[o["id"]] = o
            continue
        o["kind"] = "building"
        o["tall"] = (o["osm_h"] or 0) >= 12 or (o["lev"] or 0) >= 4
        a = o["m"].area
        hit = False
        for j in tree.query(o["m"]) if a else []:
            ov = tree.geometries[j].intersection(o["m"]).area
            if ov > 0.4 * min(a, tree.geometries[j].area):
                hit = True
                cands[j].setdefault("osm", []).append(o["id"])
                cands[j].setdefault("ogs", {})[o["id"]] = g
        # Unmatched OSM buildings: measure the big or tall ones (new, or outside the city)
        if not hit and (o["tall"] or a >= 250):
            osm[o["id"]] = o
        else:
            osm[o["id"]] = {**o, "skip": True}
    todo = cands + [o for o in osm.values() if not o.get("skip")]
    print(ncity, "city roofs,", len(todo) - ncity, "OSM candidates", flush=True)
    todo.sort(key=lambda c: (round(c["g"].centroid.y, 2), c["g"].centroid.x))

    def job(c):
        m = old.get(c["id"])
        if (
            m
            and m["kind"] == c["kind"]
            and len(m.get("parts", [])) == 1
            and "error" not in m
        ):
            return {"parts": m["parts"], "own": {}}
        return measure(c)

    t0 = time.time()
    out = []
    with ThreadPoolExecutor(16) as ex:
        for n, (c, r) in enumerate(zip(todo, ex.map(job, todo)), 1):
            p = c["g"].centroid
            out.append(
                {
                    "id": c["id"],
                    "kind": c["kind"],
                    "lat": p.y,
                    "lon": p.x,
                    "tags": c["tags"],
                    "area": round(transform(to3776, c["g"]).area),
                    "city_h": c.get("city_h"),
                    "layer": c.get("layer"),
                    "osm_h": c.get("osm_h"),
                    "lev": c.get("lev"),
                    "osm": [
                        {
                            "id": k,
                            "tags": osm[k]["tags"],
                            "osm_h": osm[k]["osm_h"],
                            "lev": osm[k]["lev"],
                            "lat": osm[k]["g"].centroid.y,
                            "lon": osm[k]["g"].centroid.x,
                            "area": round(osm[k]["m"].area),
                        }
                        for k in c.get("osm", [])
                    ],
                    **r,
                }
            )
            if n % 500 == 0:
                print(n, f"{time.time() - t0:.0f} s", flush=True)
    json.dump(out, open(f"{DATA}/measured.json", "w", encoding="utf8"))
    print(
        "done",
        len(out),
        "errors",
        sum("error" in o for o in out),
        f"{time.time() - t0:.0f} s",
    )


main()
