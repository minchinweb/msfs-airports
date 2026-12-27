"""Download Mapillary frames that face a structure into reference/<site>/street/ with a SOURCES.md.
Run: python fetch-aimed-photos.py [--far METRES] site-substring ...   (needs mapbox-vector-tile)
Companion to fetch-street-photos.py, which picks frames near any point of the geometry whatever way they face. This one takes cameras
20 m to --far (default 160) from the site centre with the centre within 25 degrees of the heading, so the piers, girders and faces
show. One frame per 45 degree side and capture sequence, newest and best first. Token as in fetch-street-photos.py; never commit it.
Mapillary images are CC BY-SA 4.0 (credit the creator).
"""

import glob
import json
import math
import os
import sys
import time
import urllib.request

import mapbox_vector_tile as mvt

HERE = os.path.dirname(os.path.abspath(__file__))
TOK = (
    os.environ.get("MAPILLARY_TOKEN")
    or open(os.environ["MAPILLARY_TOKEN_FILE"]).read().strip()
)
UA = {"User-Agent": "msfs-airports-reference/1.0"}
Z, N, PICKS = 14, 2**14, 5
TILES = {}


def get(url):
    return urllib.request.urlopen(
        urllib.request.Request(url, headers=UA), timeout=60
    ).read()


def tile(x, y):
    if (x, y) not in TILES:
        t = mvt.decode(
            get(
                f"https://tiles.mapillary.com/maps/vtp/mly1_public/2/{Z}/{x}/{y}?access_token={TOK}"
            )
        )
        out = []
        for f in t.get("image", {}).get("features", []):
            px, py = f["geometry"]["coordinates"]
            lat = math.degrees(
                math.atan(math.sinh(math.pi * (1 - 2 * (y + 1 - py / 4096) / N)))
            )
            out.append((lat, (x + px / 4096) / N * 360 - 180, f["properties"]))
        TILES[x, y] = out
    return TILES[x, y]


args, far = sys.argv[1:], 160.0
if args and args[0] == "--far":
    far, args = float(args[1]), args[2:]
assert args, "name at least one site"
for path in sorted(glob.glob(os.path.join(HERE, "reference", "*", "geometry.json"))):
    folder = os.path.dirname(path)
    name = os.path.basename(folder)
    if not any(a in name for a in args):
        continue
    la0, lo0 = json.load(open(path, encoding="utf-8"))["centre"]
    kx, ky = 111320 * math.cos(math.radians(la0)), 111320
    tx = lambda lo: int((lo + 180) / 360 * N)
    ty = lambda la: int((1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * N)
    cand = []
    for x in range(tx(lo0 - far / kx), tx(lo0 + far / kx) + 1):
        for y in range(ty(la0 + far / ky), ty(la0 - far / ky) + 1):
            for la, lo, pr in tile(x, y):
                e, n = (lo0 - lo) * kx, (la0 - la) * ky
                d, to = math.hypot(e, n), math.degrees(math.atan2(e, n)) % 360
                off = abs((pr.get("compass_angle", 999) - to + 180) % 360 - 180)
                if 20 < d < far and off < 25 and not pr.get("is_pano"):
                    year = time.gmtime(pr["captured_at"] / 1000).tm_year
                    score = (
                        pr.get("quality_score", 0)
                        + 0.04 * (year - 2015)
                        - off / 60
                        - abs(d / far - 0.45)
                    )
                    cand.append((score, d, to, pr))
    cand.sort(key=lambda c: -c[0])
    chosen = []
    for c in cand:
        same = [
            k
            for k in chosen
            if int(k[2] // 45) == int(c[2] // 45)
            or k[3]["sequence_id"] == c[3]["sequence_id"]
        ]
        if not same and len(chosen) < PICKS:
            chosen.append(c)
    rows = []
    for _s, d, to, pr in chosen:
        i = pr["id"]
        det = json.loads(
            get(
                f"https://graph.mapillary.com/{i}?fields=captured_at,compass_angle,thumb_2048_url,creator&access_token={TOK}"
            )
        )
        os.makedirs(os.path.join(folder, "street"), exist_ok=True)
        dest = os.path.join(folder, "street", f"mly-{i}.jpg")
        if not os.path.exists(dest):
            open(dest, "wb").write(get(det["thumb_2048_url"]))
        day = time.strftime("%Y-%m-%d", time.gmtime(det["captured_at"] / 1000))
        who = (det.get("creator") or {}).get("username", "?")
        rows.append(
            f"| `mly-{i}.jpg` | {day} | {who} | {det['compass_angle']:.0f} | {d:.0f} | https://www.mapillary.com/app/?pKey={i} |"
        )
    if rows:
        open(os.path.join(folder, "street", "SOURCES.md"), "w", encoding="utf-8").write(
            "# Street-level photos\n\nMapillary frames facing the structure (`fetch-aimed-photos.py`), licence CC BY-SA 4.0 (credit the creator). Heading is degrees true; distance is metres from the site centre.\n\n"
            "| File | Taken | Creator | Heading | Metres away | Page |\n| --- | --- | --- | --- | --- | --- |\n"
            + "\n".join(rows)
            + "\n"
        )
    print(name, len(cand), "candidates,", len(rows), "saved", flush=True)
