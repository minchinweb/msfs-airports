"""Shared geometry for the CYED (Namao) generators: the local frame, both runways and the model writer.

Local frame: metres east (x) and north (y) of the sim's own CYED marker.  Runways were measured on the straightened Esri
imagery (docs/cyed/fetch_esri.py); the pavement still shows both ends of 03/21 and all of 12/30.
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

MODELLIB = ROOT / "airport-cyed/PackageSources/modelLib"
XML = ROOT / "airport-cyed/PackageSources/Scenery/airport-cyed/CYED.xml"
NS = uuid.UUID("5d0c6c7e-0c1d-4a53-9b6e-0c7d0000c7ed")

LAT0, LON0, KY, KX = 53.672634, -113.478729, 111299.0, 66092.0
# The sim's helipads sit within 0.2 m of the 2018 LiDAR, so LiDAR heights are used as they are.
ALT = 687.9  # m, highest runway end (03): 2,257 ft, as published


class Runway:
    """Centre, true heading, length, width; `at` gives a point by distance from the primary end and right offset."""

    def __init__(self, number, centre, hdg, length, width):
        self.number, self.c, self.hdg = number, centre, hdg
        self.length, self.width = length, width
        a = math.radians(hdg)
        self.u = math.sin(a), math.cos(a)
        self.r = self.u[1], -self.u[0]

    def at(self, d, r=0.0):
        s = d - self.length / 2
        return tuple(self.c[i] + s * self.u[i] + r * self.r[i] for i in (0, 1))

    def where(self, p):
        v = p[0] - self.c[0], p[1] - self.c[1]
        return (
            v[0] * self.u[0] + v[1] * self.u[1] + self.length / 2,
            v[0] * self.r[0] + v[1] * self.r[1],
        )


# 1978 On Track guide: 14,000 x 200 ft and 6,800 x 150 ft (it calls them 11-29 and 02-20, at 23 E variation).
R12 = Runway(12, (1038.0, 317.9), 135.19, 4267.2, 61.0)
R03 = Runway(3, (825.2, -119.4), 45.12, 2072.6, 45.7)
# end elevations, metres (LiDAR)
ELEV = {"12": 685.0, "30": 676.7, "03": 687.9, "21": 681.3}


def latlon(x, y):
    return LAT0 + y / KY, LON0 + x / KX


def guid(name):
    return "{" + str(uuid.uuid5(NS, name)).upper() + "}"


# More swatches after H28's 25.  gen_port computes the texture coordinates from len(PALETTE), so extend it in place.
_first = len(gp.PALETTE)
DOORBLUE, PALEWALL, BASE, ROOFGREY, WHITEMETAL, CONCRETE, OLDWALL, BLACK = range(
    _first, _first + 8
)
gp.PALETTE.extend(
    [
        (84, 98, 132),  # hangar doors and the entrance canopy
        (198, 194, 200),  # airside walls
        (92, 88, 92),  # dark masonry base course
        (138, 146, 144),  # flat roofs
        (226, 229, 231),  # landside metal cladding
        (186, 180, 168),
        (188, 182, 164),  # 1940s hangars (assumed)
        (24, 26, 28),
    ]
)
PALETTE_PNG = "cyed_palette.png"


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
            t = t.replace("airport-h28/tools/gen_port.py", "airport-cyed/tools")
            f.write_text(t.replace('"h28_', '"cyed_'))
        x = folder / f"{name}.xml"
        old = "{" + str(uuid.uuid5(gp.NS, name)).upper() + "}"
        x.write_text(x.read_text().replace(old, guid(name)))


def write_palette():
    gp.write_palette(MODELLIB / "texture" / PALETTE_PNG)
