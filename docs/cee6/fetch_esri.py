"""Fetch the Esri World Imagery clips used for CEE6 into docs/cee6/esri/ (not committed: Esri's imagery, not ours).
    python -I docs/cee6/fetch_esri.py

The boxes are in the local frame of airport-cee6/tools/cee6.py (metres east and north of the sim's default runway centre).
They are requested in Web Mercator with square pixels.  Asking for a lat/lon box with a size of another aspect ratio makes
the service pad the box without saying so, and everything read off the image is then in the wrong place.
"""

from concurrent.futures import ThreadPoolExecutor
import math
from pathlib import Path
import urllib.request

OUT = Path(__file__).resolve().parent / "esri"
LAT0, LON0, KY, KX = 53.471172, -113.155632, 111295.0, 66405.0
SHOTS = {  # name: (west, south, east, north) in metres, metres per pixel
    "field": (-620, -360, 620, 340, 0.5),
    "houses-west": (-150, -260, 110, -80, 0.12),
    "houses-mid": (90, -290, 350, -90, 0.12),
    "houses-east": (320, -300, 560, 40, 0.15),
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
    with ThreadPoolExecutor(4) as ex:
        for n in ex.map(fetch, SHOTS.items()):
            print(n)
