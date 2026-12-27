"""Fetch the Esri World Imagery clips used for CYED into docs/cyed/esri/ (not committed: Esri's imagery, not ours).
    python -I docs/cyed/fetch_esri.py [name ...]

The boxes are in the local frame of airport-cyed/tools/cyed.py (metres east and north of the sim's CYED marker), requested
in Web Mercator with square pixels.
"""

from concurrent.futures import ThreadPoolExecutor
import math
from pathlib import Path
import sys
import urllib.request

OUT = Path(__file__).resolve().parent / "esri"
LAT0, LON0, KY, KX = 53.672634, -113.478729, 111299.0, 66092.0
SHOTS = {  # name: (west, south, east, north) in metres, metres per pixel
    "wide": (-3500, -3000, 3500, 3000, 3.5),
    "field": (-2600, -1800, 2600, 1800, 2.0),
    "main": (-1250, -1500, 2750, 2250, 1.0),
    "hangars": (-330, -400, 330, 1000, 0.7),
    "nw-end": (-700, 900, 700, 2100, 0.8),
    "se-end": (1500, -1500, 2800, -500, 0.8),
    "crossing": (500, -500, 1700, 900, 0.8),
    "sw-end": (-200, -1000, 700, 0, 0.6),
    "03-overrun": (-300, -1250, 300, -650, 0.5),
    "21-overrun": (1350, 400, 1950, 1000, 0.5),
    "eb": (1090, -470, 1220, -340, 0.15),
    "bq": (12090, -9390, 12290, -9190, 0.2),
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
