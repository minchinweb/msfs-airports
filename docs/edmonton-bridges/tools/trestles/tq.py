import json
import math
import urllib.parse
import urllib.request

L = [
    ("Fabyan", 52.8771, -111.0560),
    ("Mintlaw", 52.2061, -113.9082),
    ("Monarch", 49.8149, -113.2050),
    ("Beaver River", 54.3730, -110.2564),
    ("Carmangay", 50.1363, -113.1177),
    ("Wapiti", 55.0757, -118.6275),
    ("Manning Sub", 57.1565, -117.5840),
    ("Peace River", 56.2386, -117.3080),
    ("Grande Cache A", 54.5344, -118.3010),
    ("Grande Cache B", 54.7235, -118.5119),
    ("Red Deer R 3 Hills", 52.3054, -113.2466),
    ("Little Smoky", 54.2402, -116.9341),
    ("Maskuta", 53.3765, -117.6489),
    ("Taunton", 52.4594, -115.7599),
    ("Heart River", 56.2301, -117.2810),
    ("Lethbridge", 49.6982, -112.8535),
]
q = (
    "[out:json][timeout:50];("
    + "".join(
        f'way["railway"](around:900,{a},{b});way["bridge"]["highway"](around:300,{a},{b});way["man_made"="bridge"](around:500,{a},{b});'
        for _, a, b in L
    )
    + ");out tags geom;"
)
r = json.load(
    urllib.request.urlopen(
        urllib.request.Request(
            "https://overpass-api.de/api/interpreter",
            data=urllib.parse.urlencode({"data": q}).encode(),
            headers={"User-Agent": "scenery-tools/1.0"},
        ),
        timeout=60,
    )
)
json.dump(r, open("tq.json", "w"))


def ln(g):
    return sum(
        math.hypot(
            (q["lat"] - p["lat"]) * 111300,
            (q["lon"] - p["lon"]) * 111320 * math.cos(math.radians(p["lat"])),
        )
        for p, q in zip(g, g[1:])
    )


for n, a, b in L:
    print("#", n)
    for e in r["elements"]:
        g = e["geometry"]
        t = e["tags"]
        if "bridge" in t or t.get("man_made") == "bridge":
            d = min(
                math.hypot(
                    (p["lat"] - a) * 111300,
                    (p["lon"] - b) * 111320 * math.cos(math.radians(a)),
                )
                for p in g
            )
            if d < 900 and ln(g) > 100:
                print(
                    "  ",
                    e["id"],
                    round(ln(g)),
                    "m",
                    len(g),
                    "pts",
                    {
                        k: v
                        for k, v in t.items()
                        if k
                        in (
                            "railway",
                            "bridge",
                            "bridge:structure",
                            "name",
                            "highway",
                            "man_made",
                            "start_date",
                            "height",
                            "usage",
                        )
                    },
                )
