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
from model_lights import add_flash  # noqa: E402

# CYED's gen_buildings has this file's name, so load it by path
_spec = importlib.util.spec_from_file_location(
    "cyed_buildings", ROOT / "airport-cyed/tools/gen_buildings.py"
)
gb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gb)
gp = c.gp
c.MODELLIB = ROOT / "airport-cef4/PackageSources/modelLib"
c.NS = uuid.UUID("0c4f0000-5a1d-4e0b-9d3e-3f990000cef4")
c.PALETTE_PNG = "cef4_palette.png"
_n = len(gp.PALETTE)
SHINGLE, SHINGLE2, TARROOF, LEANROOF, DOORWOOD, SIDING, HUTROOF, REDROOF, TANK = range(
    _n, _n + 9
)
gp.PALETTE.extend(
    [
        (104, 78, 60),  # cedar shingles, weathered brown
        (88, 65, 50),  # the same in shadow: tower and header
        (92, 92, 90),  # tar roof
        (176, 172, 164),  # pale roof of the lean-to
        (168, 164, 154),  # painted door leaves
        (222, 218, 208),  # hut siding
        (146, 122, 108),  # hut's wooden shingles
        (178, 42, 34),  # bomb sheds' bright red roofs
        (150, 154, 152),  # water tank
    ]
)
c.STYLES = {  # how each swatch has aged (tools/weathered.py)
    SHINGLE: "shingle",
    SHINGLE2: "shingle",
    TARROOF: "roof",
    LEANROOF: "roof",
    DOORWOOD: "door",
    SIDING: "siding",
    HUTROOF: "shingle",
    REDROOF: "roof",
    TANK: "panel",
}
HDG = 120.46
C1 = -244.0, 620.0  # the beacon, see gen_cef4.py
BOMBS = (
    382.0,
    234.0,
)  # the bomb blueprint's reference point, as marked on the survey map


def doors(s, w, d, h, side, at):
    m = s.m
    f = s.face(side, at)
    m.panel(f, -w + 0.02, w - 0.02, 6.5, h - 0.02, 0.1, SHINGLE2)
    door = 16.3
    m.panel(f, -door, door, 0.0, 6.3, 0.08, DOORWOOD)
    m.panel(f, -door, door, 6.3, 6.5, 0.3, gp.WHITE)
    leaf, g = 2 * door / 6, s.face(
        side, at + math.copysign(0.08, at)
    )  # glazing stands proud of the leaves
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
    m.box(
        x0 - 0.1,
        x1 + 0.1,
        top,
        top + 0.9,
        z0 - 0.1,
        z1 + 0.1,
        SHINGLE,
        top=False,
        bottom=True,
    )
    m.box(
        x0 - 0.2,
        x1 + 0.2,
        top + 0.9,
        top + 1.05,
        z0 - 0.2,
        z1 + 0.2,
        TARROOF,
        bottom=True,
    )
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


def wing(s, x0, x1, z0, z1, eave=3.0, rise=2.4, wall=SHINGLE, roof=TARROOF):
    """A gabled range with its ridge along z."""
    s.m.box(x0, x1, gb.SKIRT, eave, z0, z1, wall, top=False)
    s.m.gable_ns(x0 - 0.4, x1 + 0.4, eave, rise, z0 - 0.3, z1 + 0.3, roof, wall)


def h_hut(title, x, y, half):
    """Two ranges joined by a link with a stub to the south-west, 34 m over all (plan from the survey; heights assumed)."""
    s = gb.Site(title, x, y, HDG - 90)
    m = s.m
    for a, b, side, inner in ((-17.0, -9.7, "w", "e"), (9.7, 17.0, "e", "w")):
        wing(s, a, b, -half, half)
        out, inn = (a, b) if side == "w" else (b, a)
        s.strip(side, out, -half + 1, half - 1, 1.0, 2.4, 12)
        s.strip(inner, inn, 5.0, half - 1, 1.0, 2.4, 5)
        s.strip(inner, inn, -half + 1, -5.0, 1.0, 2.4, 5)
        for end, z in (("n", half), ("s", -half)):
            m.door(s.face(end, z), (a + b) / 2 - 0.5, (a + b) / 2 + 0.5, 2.1)
        for z in (-half / 2, half / 2):
            m.box(
                (a + b) / 2 - 0.4,
                (a + b) / 2 + 0.4,
                4.6,
                6.4,
                z - 0.4,
                z + 0.4,
                SHINGLE2,
            )
    # the link's roof ends inside the ranges' roofs and is a little lower, so no faces share a plane
    m.box(-10.0, 10.0, gb.SKIRT, 2.95, -3.6, 3.6, SHINGLE, top=False)
    m.gable(-13.0, 13.0, 2.95, 2.2, -4.0, 4.0, TARROOF, SHINGLE)
    s.strip("n", 3.6, -8.5, 8.5, 1.0, 2.4, 6)
    m.box(-3.5, 3.5, gb.SKIRT, 2.9, -15.0, -3.3, SHINGLE, top=False)
    m.gable_ns(-3.9, 3.9, 2.9, 2.0, -15.3, -0.5, TARROOF, SHINGLE)
    s.strip("w", -3.5, -14.0, -5.0, 1.0, 2.4, 3)
    s.strip("e", 3.5, -14.0, -5.0, 1.0, 2.4, 3)
    s.rects.append((-17.0, 17.0, -half, half))
    return s


def range_hut(title, x, y, hdg, w, d, windows, eave=3.0, rise=2.4, doors=0):
    """A plain gabled hut, w and d half-sizes; `doors` garage doors along its right-hand side."""
    s = gb.Site(title, x, y, hdg)
    wing(s, -w, w, -d, d, eave, rise)
    s.strip("w", -w, -d + 1, d - 1, 1.0, 2.3, windows)
    if doors:
        garage_doors(s, "e", w, d, doors, eave)
    else:
        s.strip("e", w, -d + 1, d - 1, 1.0, 2.3, windows)
    s.m.door(s.face("n", d), -0.5, 0.5, 2.1)
    s.rects.append((-w, w, -d, d))
    return s


def garage_doors(s, side, at, d, n, eave):
    bay = 2 * d / n
    for k in range(n):
        s.m.garage_door(
            s.face(side, at),
            -d + (k + 0.5) * bay - 1.7,
            -d + (k + 0.5) * bay + 1.7,
            eave - 0.4,
            DOORWOOD,
        )


def garage():
    """The motor transport building: a gabled range and the lower lean-to of August 1942 (form from a 2023 photo)."""
    s = gb.Site("Wartime motor transport garage", 135.5, 686.0, HDG - 90)
    m, d = s.m, 14.0
    wing(s, -7.5, 0.0, -d, d, 3.8, 2.4)
    garage_doors(s, "w", -7.5, d, 5, 3.6)
    for z in (-8.0, 0.0, 8.0):
        m.box(-4.0, -3.5, 5.9, 6.9, z - 0.25, z + 0.25, c.BLACK)
    x1, hi, lo, z = 7.7, 3.35, 2.5, d - 0.4  # set in from the main range's ends
    m.poly_out(
        [(x1, gb.SKIRT, -z), (x1, gb.SKIRT, z), (x1, lo, z), (x1, lo, -z)],
        SHINGLE,
        (1, 0, 0),
    )
    for e in (-1, 1):
        m.poly_out(
            [
                (0, gb.SKIRT, e * z),
                (x1, gb.SKIRT, e * z),
                (x1, lo, e * z),
                (0, hi, e * z),
            ],
            SHINGLE,
            (0, 0, e),
        )
    m.poly_out(
        [
            (0, hi + 0.05, -z - 0.2),
            (0, hi + 0.05, z + 0.2),
            (x1 + 0.3, lo + 0.02, z + 0.2),
            (x1 + 0.3, lo + 0.02, -z - 0.2),
        ],
        TARROOF,
        (0, 1, 0),
    )
    s.strip("e", x1, -d + 1.5, d - 1.5, 0.9, 1.9, 8)
    s.rects.append((-7.5, x1, -d, d))
    return s


def tank():
    """The round fire tank of summer 1942, still standing (position and size from today's imagery, 6.2 m from OpenStreetMap)."""
    s = gb.Site("Fire water tank", 82.0, 589.0)
    r, h, n = 5.0, 6.2, 20
    p = [
        (math.sin(2 * math.pi * k / n), math.cos(2 * math.pi * k / n))
        for k in range(n + 1)
    ]
    for (ax, az), (bx, bz) in zip(p, p[1:]):
        o = (ax + bx, 0, az + bz)
        s.m.poly_out(
            [
                (r * ax, gb.SKIRT, r * az),
                (r * bx, gb.SKIRT, r * bz),
                (r * bx, h, r * bz),
                (r * ax, h, r * az),
            ],
            TANK,
            o,
        )
        q = r + 0.15
        s.m.poly_out(
            [(q * ax, h, q * az), (q * bx, h, q * bz), (0, h + 1.2, 0)],
            LEANROOF,
            (o[0], 5, o[2]),
        )
    s.rects.append((-r, r, -r, r))
    return s


def bomb_shed(n, dx, dy, w, d):
    """White with a bright red roof.  Plan and spacing from the 1940 blueprint; the group's place is good to 50 m or so."""
    s = gb.Site(f"Practice bomb building {n}", BOMBS[0] + dx, BOMBS[1] + dy, HDG)
    wing(s, -w, w, -d, d, 2.5, 1.1, gp.WHITE, REDROOF)
    s.m.door(s.face("e", w), -0.5, 0.5, 2.0, sw=c.OLDWALL, lite=False)
    s.rects.append((-w, w, -d, d))
    return s


def tiedown():
    """Two wing blocks and a tail block for a light aircraft, each with a rope lying beside it; placed at every grass stand."""
    s = gb.Site("Grass tie-down", 0.0, 0.0)
    for x, z, e in ((-3.6, 0.2, 1), (3.6, 0.2, -1), (0.0, -5.0, 1)):
        s.m.box(x - 0.3, x + 0.3, -0.3, 0.2, z - 0.2, z + 0.2, gp.WHITE)
        rope = [
            (x, 0.21, z),
            (x + 0.36 * e, 0.19, z),
            (x + 0.42 * e, 0.03, z + 0.05),
            (x + 0.75 * e, 0.03, z + 0.35),
            (x + 0.6 * e, 0.03, z + 0.8),
            (x + 1.0 * e, 0.03, z + 1.1),
        ]
        for a, b in zip(rope, rope[1:]):
            s.m.strut(a, b, 0.018, SIDING)
    return s


BEACON_TOP = 12.0  # metres; the 1978 chart shows only the beacon's place


def beacon():
    """Lattice mast in red and white bands with a lamp house.  The light is ours: the sim's bare <Beacon> draws nothing."""
    s = gb.Site("Rotating beacon", 0.0, 0.0)
    n = 6
    corner = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for k in range(n):
        y0, y1 = BEACON_TOP * k / n, BEACON_TOP * (k + 1) / n
        r0, r1 = 1.2 - 0.12 * k, 1.2 - 0.12 * (k + 1)
        sw = REDROOF if k % 2 == 0 else gp.WHITE
        for (ax, az), (bx, bz) in zip(corner, corner[1:] + corner[:1]):
            s.m.strut((ax * r0, y0, az * r0), (ax * r1, y1, az * r1), 0.05, sw)
            s.m.strut((ax * r0, y0, az * r0), (bx * r1, y1, bz * r1), 0.025, sw)
            s.m.strut((ax * r1, y1, az * r1), (bx * r1, y1, bz * r1), 0.025, sw)
    s.m.box(-0.7, 0.7, BEACON_TOP, BEACON_TOP + 0.1, -0.7, 0.7, SIDING)
    s.m.box(-0.3, 0.3, BEACON_TOP + 0.1, BEACON_TOP + 0.9, -0.3, 0.3, gp.WHITE)
    return s


def sites():
    return [
        ("cef4_hangar_tower", hangar()),
        ("cef4_hut", hut()),
        ("cef4_ndb_c1", gb.ndb_site("C1 aerial and hut (form assumed)", *C1, True)),
        # placed from the survey map (docs/cef4/building-photos/simonsen-1942-survey-map.jpg), scaled on the hangar
        ("cef4_hhut_1940", h_hut("H-hut of 1940", 63.5, 651.4, 22.0)),
        ("cef4_hhut_1942", h_hut("H-hut of 1942", 27.6, 586.0, 20.0)),
        (
            "cef4_quarters",
            range_hut(
                "Airmen's quarters of 1942", 32.0, 675.0, HDG - 90, 5.5, 25.0, 14
            ),
        ),
        ("cef4_garage", garage()),
        (
            "cef4_vehicles",
            range_hut(
                "Vehicle building of 1942",
                171.0,
                692.0,
                HDG,
                5.5,
                14.0,
                6,
                3.6,
                doors=6,
            ),
        ),
        (
            "cef4_gate_hut",
            range_hut("Service hut by the gate", 101.0, 704.0, HDG - 90, 2.5, 9.5, 5),
        ),
        ("cef4_pump_house", range_hut("Pump house", 104.0, 603.0, HDG, 4.5, 9.5, 4)),
        ("cef4_tank", tank()),
        ("cef4_bomb_5", bomb_shed(5, -42.5, 24.7, 2.75, 3.15)),
        ("cef4_bomb_6", bomb_shed(6, 26.9, 23.3, 1.25, 1.8)),
        ("cef4_bomb_7", bomb_shed(7, -6.4, -34.2, 1.2, 2.3)),
    ]


if __name__ == "__main__":
    c.write_palette()
    for name, s in [*sites(), ("cef4_tiedown", tiedown()), ("cef4_beacon", beacon())]:
        n = len(s.m.pos)
        s.m.save(name)
        for f in (c.MODELLIB / name).glob("*.gltf"):
            f.write_text(
                f.read_text().replace("airport-cyed/tools", "airport-cef4/tools")
            )
        if name == "cef4_beacon":
            add_flash(c.MODELLIB / name, name, (0.0, BEACON_TOP + 1.1, 0.0))
        print(name, n, "vertices")
