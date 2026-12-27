"""Generate Airdrie's wartime hangar with its control tower, the administration building and the C1 aerial as flat-colour glTF models.

    py -3.15 -I airport-cef4/tools/gen_buildings.py

Run gen_cef4.py afterwards; it writes the placements.  Outlines: Esri imagery (docs/cef4/fetch_esri.py), where both still
stand.  Look: the 1944, 1960s and 2004 photos in docs/cef4/building-photos.  Heights: 10.75 m for the hangar
(OpenStreetMap), the rest scaled from it on the photos.  Coordinates are gen_cef4.py's local frame.  The buildings face 120.46
true, along 10/28: "n" is the door side (south-east), "e" the south-west side.  The writer is CYED's.
"""

import importlib.util
import math
from pathlib import Path
import sys
import uuid

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "airport-cyed/tools"))
import cyed as c  # noqa: E402

# CYED's gen_buildings has this file's name, so load it by path
_spec = importlib.util.spec_from_file_location("cyed_buildings", ROOT / "airport-cyed/tools/gen_buildings.py")
gb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gb)
gp = c.gp
c.MODELLIB = ROOT / "airport-cef4/PackageSources/modelLib"
c.NS = uuid.UUID("0c4f0000-5a1d-4e0b-9d3e-3f990000cef4")
c.PALETTE_PNG = "cef4_palette.png"
_n = len(gp.PALETTE)
SHINGLE, SHINGLE2, TARROOF, LEANROOF, DOORWOOD, SIDING, HUTROOF = range(_n, _n + 7)
gp.PALETTE.extend(
    [
        (104, 78, 60),  # cedar shingles, weathered brown
        (88, 65, 50),  # the same in shadow: tower and header
        (92, 92, 90),  # tar roof
        (176, 172, 164),  # pale roof of the lean-to
        (168, 164, 154),  # painted door leaves
        (222, 218, 208),  # hut siding
        (146, 122, 108),  # hut's wooden shingles
    ]
)
HDG = 120.46
C1 = -244.0, 620.0  # the beacon, see gen_cef4.py


def doors(s, w, d, h, side, at):
    m = s.m
    f = s.face(side, at)
    m.panel(f, -w + 0.02, w - 0.02, 6.5, h - 0.02, 0.1, SHINGLE2)
    door = 16.3
    m.panel(f, -door, door, 0.0, 6.3, 0.08, DOORWOOD)
    m.panel(f, -door, door, 6.3, 6.5, 0.3, gp.WHITE)
    leaf, g = 2 * door / 6, s.face(side, at + math.copysign(0.08, at))  # glazing stands proud of the leaves
    for k in range(6):
        a = -door + k * leaf
        for j in range(4):  # the band of glazing, four sashes to a leaf
            b = a + 0.2 + j * (leaf - 0.4) / 4
            m.window(g, b + 0.08, b + (leaf - 0.4) / 4 - 0.08, 2.9, 5.6, gp.WHITE, 2)
        if k:
            m.panel(f, a - 0.07, a + 0.07, 0.05, 6.25, 0.16, c.BASE)


def hangar():
    s = gb.Site("Wartime hangar and control tower", -13.8, 538.6, HDG)
    m, w, d, h = s.m, 17.3, 19.9, 10.75
    s.block(-w, w, -d, d, h, SHINGLE, TARROOF)
    # both ends: a shingled header over a full-width opening closed by six sliding leaves
    doors(s, w, d, h, "n", d)
    doors(s, w, d, h, "s", -d)
    s.strip("e", w, -d + 0.8, 14.2, 6.3, 9.3, 6)
    s.strip("w", -w, -d + 0.8, d - 0.8, 6.3, 9.3, 6)
    # office lean-to along the south-west side, with a porch
    z0, z1, x1 = -d, 16.8, w + 11.7
    s.block(w, x1, z0, z1, 3.5, SHINGLE, LEANROOF)
    s.strip("e", x1, z0 + 0.6, 10.2, 1.2, 2.6, 13)
    s.strip("n", z1, 22.6, x1 - 0.4, 1.1, 2.7, 2)
    m.box(x1, x1 + 2.0, gb.SKIRT, 2.7, 11.4, 14.0, SHINGLE, top=False)
    m.box(x1, x1 + 2.2, 2.7, 2.9, 11.2, 14.2, TARROOF, bottom=True)
    m.door(s.face("e", x1 + 2.0), 12.1, 13.2, 2.1)
    tower(s, 16.7, 21.9, 14.8, 20.1)
    return s


def tower(s, x0, x1, z0, z1):
    """Three storeys of shingle on the hangar's corner, a railed gallery and a square glazed cab."""
    m, floor = s.m, 11.3
    s.block(x0, x1, z0, z1, floor - 0.35, SHINGLE2, SHINGLE2)
    for y in (1.2, 4.6, 8.0):
        m.window(s.face("n", z1), 18.7, 19.9, y, y + 1.7, gp.WHITE, 2)
    m.window(s.face("e", x1), 16.8, 18.0, 5.6, 7.3, gp.WHITE, 2)
    g = 1.3
    X0, X1, Z0, Z1 = x0 - g, x1 + g, z0 - g, z1 + g
    m.box(X0, X1, floor, floor + 0.25, Z0, Z1, c.OLDWALL, bottom=True)
    deck = floor + 0.25
    corners = [(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)]
    for (ax, az), (bx, bz) in zip(corners, corners[1:] + corners[:1]):
        for y in (0.35, 0.7, 1.05):
            m.strut((ax, deck + y, az), (bx, deck + y, bz), 0.05, gp.WHITE)
        for k in range(4):
            px, pz = ax + (bx - ax) * k / 4, az + (bz - az) * k / 4
            m.strut((px, deck, pz), (px, deck + 1.1, pz), 0.06, gp.WHITE)
    m.box(x0, x1, deck, deck + 0.9, z0, z1, SHINGLE, top=False)
    i = 0.12
    m.box(x0 + i, x1 - i, deck + 0.9, deck + 2.5, z0 + i, z1 - i, gp.GLASS, top=False)
    for px in (x0 + 0.1, (x0 + x1) / 2, x1 - 0.1):
        for pz in (z0 + 0.1, (z0 + z1) / 2, z1 - 0.1):
            if (px, pz) != ((x0 + x1) / 2, (z0 + z1) / 2):
                m.strut((px, deck + 0.9, pz), (px, deck + 2.5, pz), 0.1, gp.WHITE)
    top = deck + 2.5
    m.box(x0 - 0.1, x1 + 0.1, top, top + 0.9, z0 - 0.1, z1 + 0.1, SHINGLE, top=False, bottom=True)
    m.box(x0 - 0.2, x1 + 0.2, top + 0.9, top + 1.05, z0 - 0.2, z1 + 0.2, TARROOF, bottom=True)
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    m.strut((cx, top + 1.0, cz), (cx, top + 5.0, cz), 0.06, c.BLACK)


def hut():
    """The administration building of 1942 (48 x 7.1 m), beside the door apron."""
    s = gb.Site("Wartime administration building", 42.8, 535.1, HDG)
    m, w, d, eave = s.m, 3.5, 24.0, 3.0
    m.box(-w, w, gb.SKIRT, eave, -d, d, SIDING, top=False)
    m.gable_ns(-w - 0.4, w + 0.4, eave, 2.6, -d - 0.3, d + 0.3, HUTROOF, SIDING)
    s.rects.append((-w, w, -d, d))
    for side, x in (("e", w), ("w", -w)):
        s.strip(side, x, -d + 1, -2.5, 1.0, 2.3, 6)
        s.strip(side, x, 2.5, d - 1, 1.0, 2.3, 6)
        m.door(s.face(side, x), -0.6, 0.6, 2.1)
    m.door(s.face("n", d), -0.7, 0.7, 2.1)
    for z in (-14, -4, 6, 16):  # roof ventilators
        m.box(-0.25, 0.25, eave + 2.3, eave + 3.2, z - 0.25, z + 0.25, c.BLACK)
    return s


def sites():
    return [("cef4_hangar_tower", hangar()), ("cef4_hut", hut()), ("cef4_ndb_c1", gb.ndb_site("C1 aerial and hut (form assumed)", *C1, True))]


if __name__ == "__main__":
    c.write_palette()
    for name, s in sites():
        n = len(s.m.pos)
        s.m.save(name)
        for f in (c.MODELLIB / name).glob("*.gltf"):
            f.write_text(f.read_text().replace("airport-cyed/tools", "airport-cef4/tools"))
        print(name, n, "vertices")
