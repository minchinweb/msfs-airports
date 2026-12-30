"""Merge measured.json into ranked lists and a map.   python -I build.py DATA_DIR

Writes tall-buildings.csv, tall-structures.csv and tall-buildings-map.png beside this file.
"""

import csv
import json
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from shapely.geometry import LineString, Point
from shapely.ops import polygonize, unary_union

import matplotlib

matplotlib.use("Agg")

DATA = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
MIN_H = 15.0  # metres; about 5 storeys
CANOPY = 9.0  # metres; stands in for "nothing tall nearby"
NEAR = 500.0  # metres; the neighbourhood a building has to stand out from
xy = Transformer.from_crs(4326, 3776, always_xy=True).transform

places = []
for e in json.load(open(f"{DATA}/places.json", encoding="utf8"))["elements"]:
    ws = e.get("members") or [e]
    ls = [
        LineString([(p["lon"], p["lat"]) for p in w["geometry"] if p])
        for w in ws
        if len(w.get("geometry") or []) > 1 and w.get("role") != "inner"
    ]
    ps = list(polygonize(unary_union(ls))) if ls else []
    if ps:
        places.append((unary_union(ps), e["tags"]["name"]))
places.sort(key=lambda p: p[0].area)
where = lambda la, lo: next((n for g, n in places if g.contains(Point(lo, la))), "")


def est(o):
    """Height from OSM: the tag, or the floors at 3.1 m each plus 2 m."""
    return o.get("osm_h") or (o["lev"] * 3.1 + 2 if o.get("lev") else None)


def label(tags):
    k = tags.get("name") or tags.get("addr:housename") or ""
    a = " ".join(filter(None, (tags.get("addr:housenumber"), tags.get("addr:street"))))
    t = tags.get("building", "")
    return k, a, "" if t == "yes" else t


rows, structs = [], []
for m in json.load(open(f"{DATA}/measured.json", encoding="utf8")):
    parts = m.get("parts", [])
    if m["kind"] == "structure":
        h = parts[0]["h"] if parts else None
        tag = m["osm_h"]
        best = max(h or 0, tag or 0)
        if best >= MIN_H:
            structs.append(
                {
                    "note": (
                        ""
                        if not tag or not h or abs(tag - h) < 15
                        else "OSM and LiDAR disagree (LiDAR can miss a thin mast)"
                    ),
                    "height_m": round(best, 1),
                    "lidar_m": h,
                    "osm_m": tag,
                    "kind": m["tags"]["man_made"],
                    "name": m["tags"].get("name", ""),
                    "place": where(m["lat"], m["lon"]),
                    "lat": round(m["lat"], 6),
                    "lon": round(m["lon"], 6),
                    "osm_id": m["id"],
                }
            )
        continue
    city = m["city_h"] is not None
    if not city and m["tags"].get("building") in ("planned", "proposed"):
        continue
    osms = (
        [
            o
            for o in m["osm"]
            if o["tags"].get("building") not in ("planned", "proposed")
        ]
        if city
        else [{k: m[k] for k in ("id", "tags", "osm_h", "lev", "lat", "lon", "area")}]
    )
    units = [dict(p, osm=[]) for p in parts] or [
        {
            "h": None,
            "lat": m["lat"],
            "lon": m["lon"],
            "n": m["area"],
            "share12": 0,
            "med": 0,
            "osm": [],
        }
    ]
    for o in osms:
        units[m.get("own", {}).get(o["id"], 0)]["osm"].append(o)
    for u in units:
        h, note = u["h"], []
        tagged = [o for o in u["osm"] if est(o)]
        big = max(tagged, key=est, default=None)
        named = max(
            u["osm"],
            key=lambda o: (bool(o["tags"].get("name")), est(o) or 0, o["area"]),
            default=None,
        )
        src = "LiDAR 2018"
        if h is None:
            h, src = m["city_h"] or 0, "City 2019"
        elif city and len(units) == 1 and m["city_h"] > h + 5:
            if h < 0.6 * m["city_h"] and u["med"] < 6:
                h, src = m["city_h"], "City 2019"
                note.append("built after the 2018 LiDAR, or a thin top")
            else:
                note.append(f"City says {m['city_h']:.0f} m")
        elif city and len(units) == 1 and h > m["city_h"] + 10 and u["med"] < 0.5 * h:
            note.append(
                f"LiDAR also shows something {h:.0f} m high here, perhaps a crane"
            )
            h, src = m["city_h"], "City 2019"
        both = big and big["osm_h"] and big["lev"]
        if big and not big["lev"] and u["med"] >= 5 and est(big) > 1.3 * h + 6:
            note.append(f"OSM says {est(big):.0f} m, which the LiDAR contradicts")
        elif big and (est(big) > 1.3 * h + 6 or both and est(big) > h + 25):
            seen = max(h, u["h"] or 0)
            note = [
                f"only {seen:.0f} m in the 2018-19 data; newer or unfinished then, or a wrong OSM tag"
            ]
            h, src = est(big), "OSM height" if big["osm_h"] else "OSM floors (estimate)"
            named = big if big["tags"].get("name") or not named else named
        elif not city and not big and u["share12"] < 0.4:
            continue  # trees over a low roof
        if h < MIN_H:
            continue
        if src == "LiDAR 2018" and u["med"] < 0.4 * h:
            note.append("only part of the roof is this high")
        if city and not u["osm"]:
            note.append("no OSM building here; may be demolished")
        if named and named["tags"].get("building") == "construction":
            note.append("OSM: under construction")
        nm, ad, ty = label(named["tags"]) if named else ("", "", "")
        if (
            u["n"] if parts else m["area"]
        ) < 60:  # a stack or a mast base, not a building
            structs.append(
                {
                    "note": "from a small building outline",
                    "height_m": round(h, 1),
                    "lidar_m": u["h"],
                    "osm_m": big["osm_h"] if big else None,
                    "kind": "small outline",
                    "name": label(named["tags"])[0] if named else "",
                    "place": where(u["lat"], u["lon"]),
                    "lat": round(u["lat"], 6),
                    "lon": round(u["lon"], 6),
                    "osm_id": named["id"] if named else "",
                }
            )
            continue
        rows.append(
            {
                "name": nm,
                "address": ad,
                "type": ty,
                "height_m": round(h, 1),
                "floors_osm": big["lev"] if big and big["lev"] else "",
                "height_source": src,
                "city_2019_m": m["city_h"] if city else "",
                "osm_m": round(big["osm_h"], 1) if big and big["osm_h"] else "",
                "footprint_m2": u["n"] if parts else m["area"],
                "lat": round(u["lat"], 6),
                "lon": round(u["lon"], 6),
                "place": where(u["lat"], u["lon"]),
                "note": "; ".join(note),
                "osm_id": named["id"] if named else "",
                "_city": city,
            }
        )

# One building, two outlines: keep the City one
P = np.array([xy(r["lon"], r["lat"]) for r in rows])
drop = set()
for i, j in cKDTree(P).query_pairs(20):
    a, b = (i, j) if rows[i]["_city"] or not rows[j]["_city"] else (j, i)
    if a in drop or b in drop:
        continue
    if rows[a]["_city"] != rows[b]["_city"] or np.hypot(*(P[a] - P[b])) < 6:
        if rows[b]["height_m"] > 1.3 * rows[a]["height_m"] + 6:
            a, b = b, a
        rows[a]["name"] = rows[a]["name"] or rows[b]["name"]
        drop.add(b)
rows = [r for i, r in enumerate(rows) if i not in drop]
print("merged duplicates:", len(drop))

P = np.array([xy(r["lon"], r["lat"]) for r in rows])
H = np.array([r["height_m"] for r in rows])
T = cKDTree(P)
for i, r in enumerate(rows):
    near = sorted(
        (H[j] for j in T.query_ball_point(P[i], NEAR) if j != i), reverse=True
    )[:5]
    r["stands_out_m"] = round(
        H[i] - float(np.mean(near + [CANOPY] * (5 - len(near)))), 1
    )
    d = np.hypot(*(P - P[i]).T)
    d[i] = np.inf
    d = d[H >= H[i]]
    dist = d.min() if len(d) else np.inf
    r["nearest_as_tall_km"] = round(dist / 1000, 2) if np.isfinite(dist) else ""
    # Half height, half stand-out: a lone mid-rise beats a mid-rise downtown, and a landmark tower still leads
    r["landmark_score"] = round((H[i] + r["stands_out_m"]) / 2, 1)
rows.sort(key=lambda r: -r["landmark_score"])
for i, r in enumerate(rows, 1):
    r["rank"] = i
    r.pop("_city")
structs.sort(key=lambda r: -r["height_m"])
keep = []
for s in structs:  # one mast, several OSM nodes
    q = xy(s["lon"], s["lat"])
    twin = next(
        (k for k in keep if np.hypot(*np.subtract(q, xy(k["lon"], k["lat"]))) < 15),
        None,
    )
    if twin:
        twin["name"] = "; ".join(dict.fromkeys(filter(None, (twin["name"], s["name"]))))
    else:
        keep.append(s)
structs = keep


def save(name, data, first):
    keys = first + [k for k in data[0] if k not in first]
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, keys)
        w.writeheader()
        w.writerows(data)


save(
    "tall-buildings.csv",
    rows,
    [
        "rank",
        "name",
        "address",
        "type",
        "place",
        "height_m",
        "landmark_score",
        "stands_out_m",
        "nearest_as_tall_km",
    ],
)
save("tall-structures.csv", structs, ["name", "kind", "place", "height_m"])

fig, axs = plt.subplots(
    1, 3, figsize=(25, 13), gridspec_kw={"width_ratios": [1.15, 1.15, 0.5]}
)
lon, lat, h = (np.array([r[k] for r in rows]) for k in ("lon", "lat", "height_m"))
CORE = (-113.535, -113.47, 53.515, 53.562)
inside = lambda r, b: b[0] < r["lon"] < b[1] and b[2] < r["lat"] < b[3]
KEY = 60
for ax, box, core in (
    (axs[0], (-113.73, -113.22, 53.385, 53.67), 0),
    (axs[1], CORE, 1),
):
    for g, n in places:
        for q in getattr(g, "geoms", [g]):
            ax.plot(*q.exterior.xy, color="#999", lw=0.8, zorder=1)
    s = ax.scatter(
        lon,
        lat,
        s=(h / 6) ** 1.6 * (3 if core else 1) + 4,
        c=h,
        cmap="viridis_r",
        vmin=15,
        vmax=120,
        ec="k",
        lw=0.3,
        zorder=3,
    )
    for r in rows[:KEY]:
        if inside(r, box) and (core or not inside(r, CORE)):
            ax.annotate(
                r["rank"],
                (r["lon"], r["lat"]),
                xytext=(6, 5),
                textcoords="offset points",
                fontsize=9,
                weight="bold",
                color="#b00020",
                zorder=4,
                bbox=dict(fc="w", ec="none", alpha=0.75, pad=0.6),
            )
    ax.set(
        xlim=box[:2],
        ylim=box[2:],
        aspect=1 / np.cos(np.radians(53.54)),
        title=(
            "Downtown, Strathcona and the University"
            if core
            else f"All {len(rows)} buildings 15 m and up (box: next panel)"
        ),
    )
axs[0].plot(
    [CORE[k] for k in (0, 1, 1, 0, 0)], [CORE[k] for k in (2, 2, 3, 3, 2)], "k--", lw=1
)
axs[2].axis("off")
axs[2].set_title(f"Top {KEY} landmarks")
axs[2].text(
    0,
    1,
    "\n".join(
        f"{r['rank']:>2}  {r['height_m']:>4.0f} m  {(r['name'] or r['address'] or '(no name in OSM)')[:32]}"
        for r in rows[:KEY]
    ),
    va="top",
    family="monospace",
    fontsize=9.5,
    transform=axs[2].transAxes,
)
fig.colorbar(s, ax=axs[:2], shrink=0.6, label="Height (m)", location="bottom", pad=0.05)
fig.savefig(os.path.join(HERE, "tall-buildings-map.png"), dpi=110, bbox_inches="tight")
print(len(rows), "buildings,", len(structs), "structures")
for r in rows[:30]:
    print(
        r["rank"],
        r["name"] or r["address"] or "?",
        r["type"],
        r["height_m"],
        r["stands_out_m"],
        r["nearest_as_tall_km"],
        r["place"],
        r["height_source"],
        "|",
        r["note"],
    )
