"""Fetch the Esri World Imagery clips used for CEF4 into docs/cef4/esri/ (not committed: Esri's imagery, not ours).
    python -I docs/cef4/fetch_esri.py [name ...]

The boxes are in the local frame of airport-cef4/tools/gen_cef4.py (metres east and north of the sim's CEF4 marker), requested
in Web Mercator with square pixels.
"""

from concurrent.futures import ThreadPoolExecutor
import math
from pathlib import Path
import sys
import urllib.request

OUT = Path(__file__).resolve().parent / "esri"
LAT0, LON0, KY, KX = 51.263889, -113.934448, 111253.3, 69798.7
SHOTS = {  # name: (west, south, east, north) in metres, metres per pixel
    "wide": (-2000, -2000, 2000, 2000, 2.0),
    "field": (-800, -800, 1000, 750, 1.0),
    "buildings": (-360, 300, 240, 750, 0.3),
    "old-hangars": (-60, 440, 100, 600, 0.12),
    "west": (-650, -720, -150, 330, 0.5),
    "north": (-600, -300, 500, 300, 0.6),
    "south": (-550, -720, 500, -150, 0.6),
}


def merc(x, y):
    lat, lon = LAT0 + y / KY, LON0 + x / KX
    r = 6378137.0
    return r * math.radians(lon), r * math.log(
        math.tan(math.pi / 4 + math.radians(lat) / 2)
    )


def fetch(item):
    name, (w, s, e, n, res) = item
    (x0, y0), (x1, y1) = merc(w, s), merc(e, n)
    px = round((e - w) / res)
    py = round(px * (y1 - y0) / (x1 - x0))
    url = (
        "https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export"
        f"?bbox={x0:.3f},{y0:.3f},{x1:.3f},{y1:.3f}&bboxSR=3857&imageSR=3857&size={px},{py}&format=png&f=image"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "airport-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        (OUT / f"{name}.png").write_bytes(r.read())
    return f"{name} {px}x{py}"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    want = sys.argv[1:] or list(SHOTS)
    with ThreadPoolExecutor(4) as ex:
        for n in ex.map(fetch, [(k, SHOTS[k]) for k in want]):
            print(n)
