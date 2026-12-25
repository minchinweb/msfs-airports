"""Shared geometry for the CEE6 generators: the local frame, the runway, and the model writer.

Local frame: metres east (x) and north (y) of the sim's default runway centre.  OSM's footprints and the Esri imagery
(docs/cee6/fetch_esri.py, requested with square pixels) agree in it to about a metre.
The model writer is H28's (airport-h28/tools/gen_port.py) with a movable frame, more palette swatches and our own texture.
"""

import math
from pathlib import Path
import sys
import uuid

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "airport-h28/tools"))
sys.path.insert(0, str(ROOT / "tools"))
import gen_port as gp  # noqa: E402
import model_lods  # noqa: E402

MODELLIB = ROOT / "airport-cee6/PackageSources/modelLib"
XML = ROOT / "airport-cee6/PackageSources/Scenery/airport-cee6/CEE6.xml"
NS = uuid.UUID("5d0c6c7e-0c1d-4a53-9b6e-0c7d0000cee6")

LAT0, LON0, KY, KX = 53.471172, -113.155632, 111295.0, 66405.0
ALT = 735.8  # m: the ground at the runway centre (2018 LiDAR); the sim's default runway is at 735.7

# Runway: OSM's centreline, which runs down the middle of the mown strip on the imagery, at the published 2,900 x 100 ft.
RWY_C = (13.5, 6.0)
RWY_HDG = 77.07  # true
RWY_LEN, RWY_WID = 884.0, 30.5
U = (math.sin(math.radians(RWY_HDG)), math.cos(math.radians(RWY_HDG)))  # 06 to 24
R = (U[1], -U[0])  # right of it (south)


def latlon(x, y):
    return LAT0 + y / KY, LON0 + x / KX


def rwy(s, r=0.0):
    """Local x, y of a point s metres from the runway midpoint towards 24 and r metres right (south) of the centreline."""
    return RWY_C[0] + s * U[0] + r * R[0], RWY_C[1] + s * U[1] + r * R[1]


def guid(name):
    return "{" + str(uuid.uuid5(NS, name)).upper() + "}"


# More swatches after H28's 25.  gen_port computes the texture coordinates from len(PALETTE), so extend it in place.
_first = len(gp.PALETTE)
(
    NAVYSIDE,
    BRICK,
    BROWNROOF,
    WHITEMETAL,
    LTMETAL,
    RUST,
    TEAL,
    BEIGE,
    TIMBER,
    BLACK,
    CONTAINER,
    CONCRETE,
    TANSIDE,
    DKSHINGLE,
) = range(_first, _first + 14)
gp.PALETTE.extend(
    [
        (46, 52, 66),
        (126, 68, 54),
        (108, 92, 78),
        (232, 235, 236),
        (186, 194, 198),
        (142, 72, 44),
        (146, 158, 156),
        (198, 190, 168),
        (78, 62, 52),
        (24, 26, 28),
        (156, 84, 72),
        (188, 184, 174),
        (206, 190, 160),
        (82, 86, 92),
    ]
)
PALETTE_PNG = "cee6_palette.png"


class Mesh(gp.Mesh):
    """gen_port.Mesh whose geometry is drawn in a movable frame: origin (ox, oz), +z pointing to heading `hdg`."""

    def __init__(self):
        super().__init__()
        self.frame()

    def frame(self, ox=0.0, oz=0.0, hdg=0.0):
        a = math.radians(hdg)
        self._f = ox, oz, math.cos(a), math.sin(a)

    def poly(self, pts, sw, glow=False):
        ox, oz, c, s = self._f
        super().poly(
            [(ox + x * c + z * s, y, oz - x * s + z * c) for x, y, z in pts], sw, glow
        )

    def save(self, name):
        folder = MODELLIB / name
        n, budgets = len(self.pos), model_lods.LOD_BUDGETS
        if 1000 < n and not any(b < 0.6 * n for b in budgets):
            # add_lods writes no LOD that saves under 40 %, but every model needs one under 1,000 vertices
            model_lods.LOD_BUDGETS = (int(0.59 * n),)
        super().save(folder, name)
        model_lods.LOD_BUDGETS = budgets
        for f in folder.glob("*.gltf"):  # the full model and its LODs
            t = f.read_text()
            t = t.replace("h28_port_palette.png", PALETTE_PNG)
            t = t.replace("airport-h28/tools/gen_port.py", "airport-cee6/tools")
            f.write_text(t.replace('"h28_', '"cee6_'))
        x = folder / f"{name}.xml"
        old = "{" + str(uuid.uuid5(gp.NS, name)).upper() + "}"
        x.write_text(x.read_text().replace(old, guid(name)))


def write_palette():
    gp.write_palette(MODELLIB / "texture" / PALETTE_PNG)
