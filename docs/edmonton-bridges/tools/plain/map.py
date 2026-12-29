"""Local map of roads and bridges over the LiDAR surface. map.py LAT LON HALF OUT"""

import json
import math
import os
import sys

from PIL import Image, ImageDraw

la, lo, h = map(float, sys.argv[1:4])
W = {}
for f in os.listdir("../osm"):
    for e in json.load(open("../osm/" + f))["elements"]:
        if e.get("geometry"):
            W[e["id"]] = e
kx = 111320 * math.cos(math.radians(la))
N = 1300
s = N / 2 / h
im = Image.new("RGB", (N, N), "white")
d = ImageDraw.Draw(im)
for e in W.values():
    p = [
        ((g["lon"] - lo) * kx * s + N / 2, N / 2 - (g["lat"] - la) * 111290 * s)
        for g in e["geometry"]
    ]
    if not any(0 < x < N and 0 < y < N for x, y in p):
        continue
    t = e["tags"]
    b = t.get("bridge") and t["bridge"] != "no"
    c = (
        "red"
        if b
        else {"motorway": "navy", "motorway_link": "teal"}.get(
            t.get("highway"),
            "blue" if t.get("waterway") else "black" if t.get("railway") else "silver",
        )
    )
    d.line(p, fill=c, width=5 if b else 2)
    if b or "motorway" in t.get("highway", ""):
        q = p[len(p) // 2]
        if 0 < q[0] < N and 0 < q[1] < N:
            d.text(
                q,
                "%d%s" % (e["id"], " L" + t["layer"] if "layer" in t else ""),
                fill="black",
            )
im.save(sys.argv[4])
