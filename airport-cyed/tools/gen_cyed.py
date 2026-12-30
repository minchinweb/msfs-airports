"""Generate the whole of CYED.xml: runways, taxiways, aprons, parking, ground cover over the army's compound, exclusions,
building placements, navaids and procedures.
    python -I airport-cyed/tools/gen_buildings.py   (first: palette and building models)
    py -3.15 -I airport-cyed/tools/gen_cyed.py      (needs shapely)
CYED.xml is rewritten from scratch, so change this file, not the XML.  Do not save the project from the Scenery Editor: it
drops the Waypoint and Approach elements (seen on H28).  Coordinates are the local frame of cyed.py.
What is documented and what is invented is listed in docs/cyed/STATUS.md.
"""

import math
from pathlib import Path
import re
import sys

from shapely.geometry import LineString, Polygon, box
from shapely.ops import split, unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cyed as c  # noqa: E402
import gen_buildings as gb  # noqa: E402

R12, R03 = c.R12, c.R03
MAGVAR = 13.66  # degrees east (Little Navmap); the XML wants east negative
TAXI_SURFACE = "{85D02B2B-08A1-452E-AB07-6D5AE7F52884}"  # as on CYXD
RUNWAY_SURFACE = "{2E0DE83F-B79A-4435-905C-DCBBEAC55C59}"  # as on CYXD
GRASS = "{322DE917-E25D-4AD8-BFBB-4D5F4D259413}"  # stock striped mown grass, as on H28; CYXD's looks olive here
NONE = "{00000000-0000-0000-0000-000000000000}"


def crossing():
    """Distance along 12/30 and along 03/21 where the runways meet."""
    (ax, ay), (ux, uy) = R12.at(0), R12.u
    (bx, by), (vx, vy) = R03.at(0), R03.u
    det = ux * -vy + uy * vx
    s = ((bx - ax) * -vy + (by - ay) * vx) / det
    return s, R03.where(R12.at(s))[0]


X12, X03 = crossing()
assert (
    abs(c.ground(R12, X12) - c.ground(R03, X03)) < 0.05
), "the runways must cross at one height"
PAR = 205.0  # the parallel taxiway's offset, south-west of 12/30


def se(px, py):
    """Point on docs/cyed/esri/se-end.png, pixels to the local frame."""
    return 1500 + px * 0.8, -500 - py * 0.798


def nw(px, py):
    return -700 + px * 0.8, 2100 - py * 0.798


def on_par(d):
    """South-east parallel, traced: it runs very slightly off parallel to the runway."""
    a, b = (1020.0, 75.0), (2360.0, -1298.0)
    d0, d1 = R12.where(a)[0], R12.where(b)[0]
    t = (d - d0) / (d1 - d0)
    return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])


# --- taxi network ---------------------------------------------------------------------------------------------------------
P0_03 = R03.where((1020.0, 75.0))[0]  # where the south-east parallel leaves 03/21
P = {
    "r12a": R12.at(20),
    "r12b": R12.at(430),
    "r12g": R12.at(795),
    "r12c": R12.at(1228),
    "x": R12.at(X12),
    "r12l": R12.at(2105),
    "r12q": R12.at(2854),
    "r12e": R12.at(3341),
    "r12n": R12.at(R12.length - 20),
    "r03j": R03.at(18),
    "r03k": R03.at(465),
    "r03p": R03.at(P0_03),
    "r03m": R03.at(R03.length - 16),
    # north-west: the parallel is the army compound's main street today
    "a1": R12.at(20, PAR),
    "b1": R12.at(430, PAR),
    "g1": (-53.0, 1120.0),
    "h1": (-53.0, 960.0),
    "h2": (-53.0, 650.0),
    "h3": (10.0, 574.0),
    # the ramp's edge taxiway
    "s0": (34.0, 545.0),
    "s9": (34.0, -148.0),
    "j1": (-60.0, -230.0),
    "j2": (-60.0, -697.0),
    # north-east loop to the 21 end
    "m1": R03.at(R03.length - 16, -190.0),
    # south-east parallel and the nose-dock ramp
    "q1": on_par(2854),
    "e1": on_par(3341),
    "f0": se(600, 490),
    "f1": se(445, 622),
    "f2": se(520, 705),
    "f9": se(975, 1105),
    "n0": (2360.0, -1298.0),
    "n1": se(1085, 1075),
    "n2": se(1180, 1010),
}
T12, T03 = 90.0, 75.0  # holds, metres from the runway centreline
# name, width, points; "|" before a point puts a hold short line on the segment that leads to it
ROUTES = [
    ("A", 23, "a1 |r12a"),
    ("A", 23, "a1 b1 g1"),
    ("B", 23, "b1 |r12b"),
    ("G", 23, "g1 |r12g"),
    ("C", 23, "h1 |r12c"),
    ("H", 23, "g1 h1 h2 h3 s0"),
    ("K", 23, "s9 |r03k"),
    ("J", 23, "s9 j1 j2 |r03j"),
    ("L", 23, "m1 |r12l"),
    ("M", 23, "m1 |r03m"),
    ("P", 27, "e1 q1 |r03p"),
    ("P", 27, "e1 f0 n0"),
    ("Q", 23, "q1 |r12q"),
    ("E", 23, "e1 |r12e"),
    ("F", 23, "f0 f1 f2"),
    ("N", 30, "n0 n1 n2 |r12n"),
]
SPINE_Y = [-150, -104, -56, -8, 40, 100, 148, 206, 262, 310, 370, 445, 520]

MAIN_RAMP = [
    (48, -137), (48, 548), (-42, 640), (-64, 640), (-64, 625), (-212, 625), (-212, 345), (-150, 345), (-150, 64), (-90, 64),
    (-90, -190), (-72, -190), (-72, -240), (-48, -240), (-18, -203),
]  # fmt: skip
SOUTH_RAMP = [se(585, 665), se(995, 1085), se(885, 1185), se(470, 745)]
# concrete to the nose dock's doors, and the strip of parked vehicles along the ramp's south-west edge
DOCK_APRON = [
    SOUTH_RAMP[3], SOUTH_RAMP[2], se(867.5, 1202.5), se(580, 900),
    se(482.5, 805), se(464, 841), se(424, 803), se(430, 787.5),
]  # fmt: skip
SE_PAD = [
    se(1060, 980), se(1110, 980), se(1200, 925), se(1212, 800), se(1290, 900), se(1250, 1040), se(1190, 1105), se(1080, 1110),
    se(985, 1200), se(935, 1155), se(1010, 1100), se(1075, 1045),
]  # fmt: skip
NW_PAD = [nw(215, 405), nw(330, 315), nw(450, 445), nw(290, 585), nw(215, 580)]
NW_RAMP = [R12.at(130, 95), R12.at(400, 95), R12.at(400, 200), R12.at(130, 200)]
APRONS = [
    ("main ramp", MAIN_RAMP),
    ("south (SAC) ramp", SOUTH_RAMP),
    ("nose dock apron", DOCK_APRON),
    ("30 end run-up pad", SE_PAD),
    ("12 end run-up pad", NW_PAD),
    ("north-west dispersal", NW_RAMP),
]


def parking():
    """(comment, type, name, radius, position, nose heading, node it hangs on).  Nodes named s<y> are on the ramp's edge."""
    out = []
    for y in (-104, -56, -8, 40, 100, 148, 262, 310):
        out.append(
            ("transport stand", "RAMP_MIL_CARGO", "PARKING", 21, (-20, y), 90, f"s{y}")
        )
    for y in (370, 445, 520):
        out.append(("heavy stand", "RAMP_CARGO", "PARKING", 35, (-36, y), 90, f"s{y}"))
    for y in (-150, -175):
        out.append(
            ("helicopter pad", "HELICOPTER", "PARKING", 11, (-25, y), 90, "s-150")
        )
    out.append(
        ("fuel, between Hangars 2 and 3", "FUEL", "PARKING", 17, (-70, 206), 90, "s206")
    )
    for k in range(8):
        x = -190 + 18 * k
        out.append(
            (
                "light aircraft row",
                "RAMP_GA_MEDIUM",
                "PARKING",
                8.5,
                (x, 605),
                180,
                f"ga{k}",
            )
        )
    for k in range(6):
        out.append(
            (
                "SAC ramp stand",
                "RAMP_MIL_CARGO",
                "PARKING",
                27,
                south(55 + 72 * k, 74),
                45,
                f"sr{k}",
            )
        )
    for k, d in enumerate((175, 265, 355)):
        out.append(
            (
                "dispersal stand",
                "RAMP_MIL_COMBAT",
                "PARKING",
                20,
                R12.at(d, 140),
                R12.hdg + 90,
                f"nw{k}",
            )
        )
    return out


def south(along, across):
    """Point on the south ramp: metres from its north corner along the runway direction and away from the runway."""
    (ax, ay), (bx, by), (dx, dy) = SOUTH_RAMP[0], SOUTH_RAMP[1], SOUTH_RAMP[3]
    n, m = math.dist((ax, ay), (bx, by)), math.dist((ax, ay), (dx, dy))
    return (
        ax + along * (bx - ax) / n + across * (dx - ax) / m,
        ay + along * (by - ay) / n + across * (dy - ay) / m,
    )


def network():
    """Points {name: (xy, kind)}, edges (type, a, b, width, taxiway name) and the parking list."""
    pts = {k: (v, "NORMAL") for k, v in P.items()}
    edges, holds = [], []
    for name, width, way in ROUTES:
        prev = None
        for tok in way.split():
            hold, n = tok.startswith("|"), tok.lstrip("|")
            if hold:  # the hold goes where the line comes within T of the centreline
                rwy, t = (R12, T12) if n.startswith("r12") else (R03, T03)
                a, b = pts[prev][0], pts[n][0]
                ra, rb = rwy.where(a)[1], rwy.where(b)[1]
                f = (abs(ra) - t) / abs(ra - rb)
                assert 0 < f < 1, (name, prev, n)
                q = a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])
                pts["hold " + n] = (q, "HOLD_SHORT")
                holds.append(
                    (name, q, math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])), rwy)
                )
                edges += [
                    ("TAXI", prev, "hold " + n, width, name),
                    ("TAXI", "hold " + n, n, width, name),
                ]
            elif prev:
                edges.append(("TAXI", prev, n, width, name))
            prev = n

    def chain(names, width, name):
        for a, b in zip(names, names[1:]):
            edges.append(("TAXI", a, b, width, name))

    for y in SPINE_Y[1:]:
        pts[f"s{y}"] = ((34.0, float(y)), "NORMAL")
    pts["s-150"] = pts.pop("s9")
    edges[:] = [tuple("s-150" if v == "s9" else v for v in e) for e in edges]
    chain([f"s{y}" for y in SPINE_Y] + ["s0"], 23, "H")
    for k in range(8):
        pts[f"ga{k}"] = ((-190.0 + 18 * k, 578.0), "NORMAL")
    chain([f"ga{k}" for k in range(8)] + ["h3"], 14, "")
    for k in range(6):
        pts[f"sr{k}"] = (south(55 + 72 * k, 24), "NORMAL")
    chain(["f2"] + [f"sr{k}" for k in range(6)] + ["f9"], 23, "F")
    # smudged on the 1978 sketch; D is the only letter from A to Q left over (I and O are not used)
    chain(["f9", "n1"], 23, "D")
    # dispersal stands hang on the parallel, which is therefore split at them
    i = next(i for i, e in enumerate(edges) if e[1:3] == ("a1", "b1"))
    edges.pop(i)
    for k, d in enumerate((175, 265, 355)):
        pts[f"nw{k}"] = (R12.at(d, PAR), "NORMAL")
    chain(["a1", "nw0", "nw1", "nw2", "b1"], 23, "A")
    for rwy, tag, num in ((R12, "r12", 12), (R03, "r03", 3)):
        on = [n for n in pts if n.startswith(tag)] + ["x"]
        ends = [(f"{tag} start", 0.5), (f"{tag} finish", rwy.length - 0.5)]
        for n, d in ends:
            pts[n] = (rwy.at(d), "NORMAL")
            on.append(n)
        on.sort(key=lambda n: rwy.where(pts[n][0])[0])
        for a, b in zip(on, on[1:]):
            edges.append(("RUNWAY", a, b, rwy.width, num))
    return pts, edges, parking(), holds


# --- XML helpers ----------------------------------------------------------------------------------------------------------
def at(xy, fmt=".8f"):
    la, lo = c.latlon(*xy)
    return f'lat="{la:{fmt}}" lon="{lo:{fmt}}"'


def scenery(title, body, xy, hdg=0.0):
    return (
        f"\t<!-- {title} -->\n"
        f'\t<SceneryObject {at(xy)} alt="0.00000000000000" pitch="0.000000" bank="0.000000" heading="{hdg:.6f}" '
        'imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" snapToNormal="FALSE">\n'
        f"\t\t{body}\n\t</SceneryObject>\n"
    )


ATTR = {
    "ExcludeDetectedBuildings": ("{5C1A2387-1F07-47DF-A569-962CF6258E55}", "UINT8"),
    "ExcludeOSMBuildings": ("{F3C2635D-9F2F-458F-8663-90B3837BED09}", "UINT8"),
    "ExcludeMSBuildings": ("{F78A3074-8AD5-4B8B-92C4-C1C948BB7AA5}", "UINT8"),
    "ExcludeTIN": ("{18B58CBF-AE02-4A19-8AA9-3809E8E73400}", "UINT8"),
    "MaterialGUID": ("{CD28EFD0-D3F0-43B6-9F88-4E4707344A04}", "GUID"),
    "Layer": ("{9E2B4C3E-7D84-453F-9DCC-B6498FF46703}", "UINT32"),
    "ExclusionFlags": ("{4CACC252-E6DC-419A-B20C-16EC601DF70E}", "UINT32"),
    "VegetationScale": ("{6A043F59-E6F2-4117-A2E4-D510E7317C29}", "UINT32"),
    "VegetationDensity": ("{41EFF715-C392-4B31-A457-50A504353A90}", "UINT32"),
    "VegetationFalloff": ("{E82ABE17-FB4C-4F67-A28C-ED41969AEAD6}", "FLOAT32"),
}
BUILDINGS = {
    "ExcludeDetectedBuildings": 1,
    "ExcludeOSMBuildings": 1,
    "ExcludeMSBuildings": 1,
    "ExcludeTIN": 1,
}
NO_TREES = {
    "VegetationScale": 0,
    "VegetationDensity": 0,
    "VegetationFalloff": "5.000000",
}


def polygon(title, pts, attrs):
    out = [
        f'\t<Polygon version="0.5.0" displayName="{title}" groupIndex="2" altitude="{c.ALT:.4f}">\n',
        '\t\t<Attribute name="UniqueGUID" guid="{359C73E8-06BE-4FB2-ABCB-EC942F7761D0}" type="GUID" '
        f'value="{c.guid("poly " + title)}"/>\n',
    ]
    for k, v in attrs.items():
        g, t = ATTR[k]
        out.append(f'\t\t<Attribute name="{k}" guid="{g}" type="{t}" value="{v}"/>\n')
    out += [f"\t\t<Vertex {at(p)}/>\n" for p in pts]
    return "".join(out) + "\t</Polygon>\n"


def strip(rwy, d0, d1, r0, r1):
    return [rwy.at(d0, r0), rwy.at(d1, r0), rwy.at(d1, r1), rwy.at(d0, r1)]


def pavement(pts, edges):
    """Everything paved, as one shape."""
    shapes = [Polygon(p) for _t, p in APRONS]
    for rwy in (R12, R03):
        shapes.append(
            Polygon(strip(rwy, -3, rwy.length + 3, -rwy.width / 2, rwy.width / 2))
        )
    for kind, a, b, w, _n in edges:
        if kind == "TAXI":
            shapes.append(LineString([pts[a][0], pts[b][0]]).buffer(w / 2))
    return unary_union(shapes)


def solid(g):
    """Pieces of g without holes: a polygon element has only an outer ring, so cut through each hole."""
    todo, out = [p for p in getattr(g, "geoms", [g]) if p.area > 40], []
    while todo:
        p = todo.pop()
        if not p.interiors:
            out.append(p)
            continue
        cx, cy = Polygon(p.interiors[0]).representative_point().coords[0]
        todo += [
            q
            for q in split(p, LineString([(cx, cy - 9e3), (cx, cy + 9e3)])).geoms
            if q.area > 40
        ]
    return out


def compound(paved):
    """Grass over the army compound built on the north-west end, with the pavement cut out."""
    zone = Polygon(strip(R12, -25, 1190, -62, 262)).buffer(0)
    zone = zone.union(Polygon(strip(R12, 1180, 1420, -60, 150)))
    zone = zone.difference(
        box(-400, 0, 700, 940)
    )  # leave the base south of the C taxiway as it is
    return solid(zone.difference(paved.buffer(0.5)).simplify(0.4))


# --- airport XML ----------------------------------------------------------------------------------------------------------
def taxi_xml(pts, edges, spots):
    names = [""] + sorted({e[4] for e in edges if e[0] == "TAXI" and e[4]})
    ids = {n: i for i, n in enumerate(pts)}
    o = []
    for n, (xy, kind) in pts.items():
        o.append(
            f'\t\t<TaxiwayPoint displayName="{n}" parentGroupID="2" groupIndex="{ids[n]}" index="{ids[n]}" type="{kind}" '
            f'orientation="FORWARD" {at(xy, ".14f")}/>\n'
        )
    for k, (title, kind, name, rad, xy, hdg, _n) in enumerate(spots):
        o.append(
            f'\t\t<TaxiwayParking displayName="{title}" parentGroupID="4" groupIndex="{k}" index="{len(ids) + k}" '
            f'type="{kind}" {at(xy, ".14f")} heading="{hdg % 360:.6f}" radius="{rad:.6f}" name="{name}" number="{k + 1}" '
            'suffix="NONE" numberMarking="FALSE" has3DMesh="TRUE" drawDirt="TRUE" passengerAccessType="RAMP" '
            'numberBiasX="0.000000" numberBiasZ="0.000000" numberHeading="0.000000"/>\n'
        )
    o += [f'\t\t<TaxiName index="{i}" name="{n}"/>\n' for i, n in enumerate(names)]
    tail = 'drawDetail="TRUE" groundMerging="TRUE" excludeVegetationAround="TRUE" excludeVegetationInside="TRUE"/>\n'
    paths = [(t, ids[a], ids[b], w, n) for t, a, b, w, n in edges]
    paths += [("PARKING", ids[s[6]], len(ids) + k, 15, "") for k, s in enumerate(spots)]
    for g, (t, a, b, w, n) in enumerate(paths):
        what = (
            f'number="{n:02d}" designator="NONE" drawSurface="FALSE"'
            if t == "RUNWAY"
            else f'name="{names.index(n)}" drawSurface="TRUE"'
        )
        o.append(
            f'\t\t<TaxiwayPath parentGroupID="3" groupIndex="{g}" type="{t}" surface="{TAXI_SURFACE}" '
            f'centerLine="{"FALSE" if t == "RUNWAY" else "TRUE"}" start="{a}" end="{b}" width="{w:.6f}" weightLimit="0" {what} {tail}'
        )
    return "".join(o)


def ils_xml(end):
    """Fictional ILS.  Localizer 300 m past the far end; glide slope 300 m in from the threshold, 120 m north-east.

    The sim reads the heading as magnetic (docs/cyxd/STATUS.md, 2026-12-27).
    """
    ident, freq, loc, gs, hdg, name = {
        "PRIMARY": (
            "INM",
            108.7,
            (R12.length + 300, 0),
            (300, -120),
            R12.hdg,
            "ILS 12",
        ),
        "SECONDARY": (
            "IED",
            110.7,
            (-300, 0),
            (R12.length - 300, -120),
            R12.hdg + 180,
            "ILS 30",
        ),
    }[end]
    alt = c.ELEV["12" if end == "PRIMARY" else "30"]
    g = at(R12.at(*gs))
    return (
        f'\t\t\t<Ils {at(R12.at(*loc), ".14f")} alt="{alt:.4f}" end="{end}" ident="{ident}" magvar="{-MAGVAR:.6f}" '
        f'heading="{mag(hdg):.6f}" frequency="{freq:.3f}" range="27N" width="5.0" name="{name}" backCourse="FALSE">\n'
        f'\t\t\t\t<Dme {g} alt="{alt:.4f}"/>\n'
        f'\t\t\t\t<GlideSlope {g} alt="{alt:.4f}" pitch="3.000000" range="27N"/>\n'
        "\t\t\t</Ils>\n"
    )


def runway_xml(rwy, group, right, main):
    """right = the end with right-hand circuits (1978: runways 20 and 29, now 21 and 30, the secondary ends)."""
    marks = dict.fromkeys(
        "edges threshold alternateThreshold fixedDistance alternateFixedDistance touchdown alternateTouchdown dashes ident "
        "leadingZeroIdent precision alternatePrecision edgePavement singleEnd primaryClosed secondaryClosed primaryStol "
        "secondaryStol noThresholdEndArrows".split(),
        "FALSE",
    )
    on = "threshold dashes ident leadingZeroIdent" + (
        " edges fixedDistance touchdown precision" if main else ""
    )
    marks.update(dict.fromkeys(on.split(), "TRUE"))
    profile = c.PROFILE[rwy.number]
    o = (
        f'\t\t<Runway parentGroupID="1" groupIndex="{group}" {at(rwy.c, ".14f")} alt="{c.ground(rwy, rwy.length / 2):.6f}" heading="{rwy.hdg:.6f}" '
        f'length="{rwy.length:.6f}" width="{rwy.width:.6f}" patternAltitude="304.800000" surface="{RUNWAY_SURFACE}" '
        f'transparent="FALSE" number="{rwy.number:02d}" designator="NONE" primaryLanding="TRUE" primaryTakeoff="TRUE" '
        f'primaryPattern="LEFT" secondaryLanding="TRUE" secondaryTakeoff="TRUE" secondaryPattern="{right}" '
        'primaryMarkingBias="0.000000" secondaryMarkingBias="0.000000" groundMerging="TRUE" excludeVegetationAround="TRUE" '
        'excludeBuildingAround="TRUE">\n'
        + "".join(
            f'\t\t\t<RunwayDeformation ratio="{k / (len(profile) - 1):.6f}" alt="{h:.3f}" altType="GEOID"/>\n'
            for k, h in enumerate(profile)
        )
        + "\t\t\t<Markings "
        + " ".join(f'{k}="{v}"' for k, v in marks.items())
        + "/>\n"
        f'\t\t\t<Lights center="{"HIGH" if main else "NONE"}" edge="HIGH"/>\n'
    )
    ends = ("PRIMARY", "SECONDARY")
    if main:
        for e in ends:
            o += (
                f'\t\t\t<ApproachLights end="{e}" system="ALSF1" strobes="15" endLights="TRUE" touchdown="TRUE" '
                'snapToGround="FALSE" reil="FALSE" offset="30.480000" spacing="30.480000" slope="0.000000"/>\n'
            )
    in_from = (
        380.0 if main else 300.0
    )  # the SDK measures biasZ from the runway's midpoint
    for e in ends:
        o += (
            f'\t\t\t<Vasi end="{e}" side="LEFT" type="PAPI4" biasX="{rwy.width / 2 + 15:.6f}" '
            f'biasZ="{rwy.length / 2 - in_from:.6f}" spacing="9.000000" pitch="3.000000"/>\n'
        )
    if main:
        o += ils_xml("PRIMARY") + ils_xml("SECONDARY")
    first = f"{rwy.number:02d}"
    for e, d, h, k in (
        (ends[0], 45, 0, first),
        (ends[1], rwy.length - 45, 180, f"{rwy.number + 18:02d}"),
    ):
        o += (
            f'\t\t\t<RunwayStart end="{e}" {at(rwy.at(d), ".14f")} alt="{c.ELEV[k]:.6f}" '
            f'heading="{(rwy.hdg + h) % 360:.6f}"/>\n'
        )
    return o + "\t\t</Runway>\n"


def ground_xml(rwy, reach=60.0):
    """Ground strip under a runway, on its profile and `reach` metres past each end.

    The sim leaves its own terrain waves (up to 1.7 m over 300 m) in a runway's <RunwayDeformation>; this levels them.
    """
    n = len(c.PROFILE[rwy.number]) - 1
    total = rwy.length + 2 * reach
    ds = [-reach] + [rwy.length * k / n for k in range(n + 1)] + [rwy.length + reach]
    hs = [c.ground(rwy, d) for d in ds]
    (la1, lo1), (la2, lo2) = c.latlon(*rwy.at(ds[0])), c.latlon(*rwy.at(ds[-1]))
    return (
        f'\t<Rectangle displayName="CYED {rwy.number:02d} ground" groupIndex="2" width="{rwy.width + 30:.6f}" '
        # the "flatten" ground class of the SDK's LFPG sample: without it a rectangle leaves the ground alone
        'falloff="60.000000" priority="11" surface="{47D48287-3ADE-4FC5-8BEC-B6B36901E612}" forceElevation="TRUE" '
        f'latitude="{la1:.8f}" longitude="{lo1:.8f}" altitude="{hs[0]:.3f}" '
        f'latitude2="{la2:.8f}" longitude2="{lo2:.8f}" altitude2="{hs[-1]:.3f}">\n'
        + "".join(
            f'\t\t<RunwayDeformation alt="{h:.3f}" altType="GEOID" ratio="{(d + reach) / total:.6f}"/>\n'
            for d, h in zip(ds, hs)
        )
        + "\t</Rectangle>\n"
    )


def lot(x, y):
    """Point traced on a crop of docs/cyed/esri/main.png around the main hangar's car park (6 pixels to the metre)."""
    return -230 + x / 6, 85 - y / 6


LOT_SURFACE = (
    "{85D02B2B-08A1-452E-AB07-6D5AE7F52884}"  # asphalt, as under CYXD's car parks
)
LOTS = [
    ("main hangar car park", [
        (272, 674), (570, 674), (580, 748), (635, 792), (635, 935), (672, 952), (672, 1440), (640, 1462), (600, 1492), (545, 1455),
        (507, 1385), (467, 1300), (412, 1210), (372, 1135), (322, 1075), (262, 985), (205, 905), (150, 752),
    ]),
    ("car park by the road", [(90, 88), (228, 88), (228, 62), (264, 62), (264, 535), (185, 545), (92, 540)]),
]  # fmt: skip
CAR_ROWS = [  # rows of parked cars; the sim lines them up with the longest edge
    [(275, 680), (560, 680), (560, 712), (275, 712)],
    [(172, 797), (200, 783), (411, 1112), (383, 1127)],
    [(383, 1127), (411, 1112), (568, 1424), (540, 1438)],
    [(297, 765), (360, 765), (360, 920), (297, 920)],
    [(410, 760), (478, 760), (478, 1080), (410, 1080)],
    [(524, 770), (592, 770), (592, 1270), (524, 1270)],
    [(636, 995), (668, 995), (668, 1360), (636, 1360)],
    [(229, 75), (261, 75), (261, 530), (229, 530)],
    [(100, 285), (132, 285), (132, 535), (100, 535)],
    [(156, 285), (188, 285), (188, 535), (156, 535)],
]  # fmt: skip


def car_parks():
    o = []
    for k, row in enumerate(CAR_ROWS):
        pts = [lot(*p) for p in row]
        mid = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        body = (
            "<CarParking>\n"
            + "".join(f"\t\t\t<Vertex {at(p)}/>\n" for p in pts)
            + "\t\t</CarParking>"
        )
        o.append(scenery(f"parked cars, main hangar, row {k + 1}", body, mid))
    return "".join(o)


def apron_xml():
    o = ["\t\t<Aprons>\n"]
    lots = [(t, [lot(*p) for p in pts], LOT_SURFACE) for t, pts in LOTS]
    for k, (title, pts, surface) in enumerate(
        [(t, p, TAXI_SURFACE) for t, p in APRONS] + lots
    ):
        o.append(
            f'\t\t\t<!-- {title} -->\n\t\t\t<Apron parentGroupID="5" groupIndex="{k}" surface="{surface}" drawSurface="TRUE" '
            'drawDetail="TRUE" localUV="TRUE" stretchUV="TRUE" flipUV="FALSE" priority="1" tiling="25.000000" heading="0.000000" '
            'falloff="0.100000" opacity="255" groundMerging="TRUE" excludeVegetationAround="TRUE" '
            'excludeVegetationInside="TRUE" isRectangle="FALSE">\n'
        )
        o += [f"\t\t\t\t<Vertex {at(p)}/>\n" for p in pts] + ["\t\t\t</Apron>\n"]
    return "".join(o) + "\t\t</Aprons>\n"


def bearing_deg(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def arrow(course, to):
    """The sign character for turning from one course to another, and the turn itself (negative = left)."""
    t = (to - course + 180) % 360 - 180
    for limit, ch in (
        (-112, "/"),
        (-67, "<"),
        (-20, "`"),
        (20, "^"),
        (67, "'"),
        (112, ">"),
    ):
        if t < limit:
            return ch, t
    return "\\", t


def arrows(ways):
    """Direction panels, left turns first with the arrow outside the letter: `ways` is a list of (turn, arrow, name)."""
    left = "".join(f"d[{ch}{n}]" for t, ch, n in sorted(ways) if t < -20)
    right = "".join(f"d[{n}{ch}]" for t, ch, n in sorted(ways) if t >= -20)
    return left, right


def signs(pts, edges, holds, paved, spots):
    """Every taxiway sign as (label, position, heading of the traffic that reads it).

    1. Runway holds: runway and taxiway, left of the taxiway.  At a runway's end only the runway that starts there.
    2. Junctions: where we are and where each other taxiway goes, left of each way in (right if the left is paved).
    3. Runway exits: the taxiway's letter, on its own side of the runway, for traffic that still has runway behind it.
    """
    from shapely.geometry import Point

    wider = (
        20,
        26,
        34,
        44,
        56,
        70,
    )  # metres from the centreline: the run-up pads are wide
    keep_off = paved.buffer(3)
    stands = unary_union([Point(s[4]).buffer(s[3] + 5) for s in spots])
    out, skipped = [], []

    def place(label, spot_list, h):
        for q in spot_list:
            p = Point(q)
            if (
                not keep_off.contains(p)
                and not stands.contains(p)
                and all(math.dist(q, o[1]) > 12 for o in out)
            ):
                out.append((label, q, h % 360))
                return
        skipped.append(label)

    def beside(p, h, back, side):
        a, s = math.radians(h), math.radians(h + 90)
        return (
            p[0] - back * math.sin(a) + side * math.sin(s),
            p[1] - back * math.cos(a) + side * math.cos(s),
        )

    for name, q, h, rwy in holds:
        d = rwy.where(q)[0]  # along the runway
        ends = f"{rwy.number:02d}", f"{rwy.number + 18:02d}"
        shown = (
            ends[0] if d < 150 else ends[1] if d > rwy.length - 150 else "-".join(ends)
        )
        place(
            f"r{shown}l[{name}]",
            [beside(q, h, 0, s * k) for k in wider for s in (-1, 1)],
            h,
        )

    near = {}
    for kind, a, b, _w, name in edges:
        if kind == "TAXI" and name:
            near.setdefault(a, []).append((b, name))
            near.setdefault(b, []).append((a, name))
    for n, ways in near.items():
        if n[:3] in ("r12", "r03") or len({w for _m, w in ways}) < 2 or len(ways) < 3:
            continue
        p = pts[n][0]
        for m, here in ways:
            h, room = bearing_deg(pts[m][0], p), math.dist(pts[m][0], p)
            turns = []
            for k, name in ways:
                if k != m:
                    ch, t = arrow(h, bearing_deg(p, pts[k][0]))
                    if (
                        name != here or abs(t) > 67
                    ):  # straight on along the same taxiway needs no panel
                        turns.append((t, ch, name))
            left, right = arrows(turns)
            tries = [
                beside(p, h, back, side)
                for k in wider
                for side in (-k, k)
                for back in (32, 40, 50, 62, 75)
                if back < room - 5
            ]
            place(f"{left}l[{here}]{right}", tries, h)

    for name, q, h, rwy in holds:
        n = next(e[2] for e in edges if e[1] == "hold " + near_hold(pts, q))
        d, _r = rwy.where(pts[n][0])
        side = math.copysign(rwy.width / 2 + 18, rwy.where(q)[1])
        for way, course, left_over in (
            (1, rwy.hdg, d),
            (-1, rwy.hdg + 180, rwy.length - d),
        ):
            if left_over < 600:
                continue  # nobody has slowed down that soon after touching down
            ch, _t = arrow(course, h + 180)
            label = f"d[{ch}{name}]" if ch in "</`" else f"d[{name}{ch}]"
            tries = [rwy.at(d - way * back, side) for back in (60, 75, 90, 110, 130)]
            place(label, tries, course)
    return out, skipped


def near_hold(pts, q):
    """Name of the runway node whose hold point is q."""
    return next(
        n[5:] for n, (xy, _k) in pts.items() if n.startswith("hold ") and xy == q
    )


def signs_xml(items):
    """A LEFT sign is read by traffic heading 90 degrees less than the sign's own heading (as CYXD's stock signs)."""
    o = ""
    for k, (label, q, h) in enumerate(items):
        text = label.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        o += (
            f'\t\t<TaxiwaySign parentGroupID="6" groupIndex="{k}" {at(q, ".14f")} heading="{(h + 90) % 360:.6f}" '
            f'label="{text}" justification="LEFT" size="SIZE3"/>\n'
        )
    return o


# --- procedures -----------------------------------------------------------------------------------------------------------
EB = (
    53.668335,
    -113.460281,
)  # Namao NDB, 256 kHz: still in the 2025 navigation data, on the field
XD = (
    "53.6436004638671900",
    "-113.5130004882812500",
)  # Edmonton NDB, 266 kHz, as in airport-cyxd: keep the two the same
BQ_XY = None  # set below
NM = 1852.0
MISSED, IF_ALT, FAF_ALT = 4000, 4000, 3900


def local(la, lo):
    return (lo - c.LON0) * c.KX, (la - c.LAT0) * c.KY


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def mag(t):
    return (t - MAGVAR) % 360


def true(magnetic):
    """For an <Approach> heading, which the sim reads as true (measured 2026-12-27); an <Ils> heading is magnetic."""
    return (magnetic + MAGVAR) % 360


def bq():
    """BQ NDB: the 1978 guide gives 287 magnetic (310 true at 23 E), 6.8 NM, from the beacon to runway 29's (30's) end."""
    e = R12.at(R12.length)
    a = math.radians(130.0)
    return e[0] + 6.8 * NM * math.sin(a), e[1] + 6.8 * NM * math.cos(a)


BQ_XY = bq()
ENDS = {  # number: (threshold, true course, elevation m)
    "12": (R12.at(0), R12.hdg, c.ELEV["12"]),
    "30": (R12.at(R12.length), R12.hdg + 180, c.ELEV["30"]),
    "03": (R03.at(0), R03.hdg, c.ELEV["03"]),
    "21": (R03.at(R03.length), R03.hdg + 180, c.ELEV["21"]),
}


def back(rw, nm):
    """Point nm miles out on the extended centreline."""
    (x, y), h, _e = ENDS[rw]
    a = math.radians(h)
    return x - nm * NM * math.sin(a), y - nm * NM * math.cos(a)


def faf_nm(rw):
    """Where a 3 degree path crossing the threshold at 50 ft passes FAF_ALT."""
    return (FAF_ALT - ENDS[rw][2] / 0.3048 - 50) / (
        math.tan(math.radians(3)) * NM / 0.3048
    )


def leg(kind, fix=None, rest=""):
    f = ""
    if fix:
        t = {"RW": "RUNWAY", "EB": "NDB", "BQ": "NDB", "XD": "NDB"}.get(
            fix[:2], "TERMINAL_WAYPOINT"
        )
        f = f'fixType="{t}" fixRegion="CY" fixIdent="{fix}" '
    return f'\t\t\t\t<Leg type="{kind}" {f}{rest}/>\n'


def missed(course, turn):
    m = f'altitudeDescriptor="+" altitude1="{MISSED}.0F"'
    return (
        "\t\t\t<MissedApproachLegs>\n"
        + leg("CA", None, f'turnDirection="{turn}" magneticCourse="{course:.1f}" {m}')
        + leg("DF", "EB", f'flyOver="FALSE" turnDirection="{turn}" {m}')
        + leg(
            "HM",
            "EB",
            'turnDirection="R" recommendedType="NDB" recommendedRegion="CY" recommendedIdent="EB" '
            f'magneticCourse="{mag(R12.hdg + 180):.1f}" time="1" {m}',
        )
        + "\t\t\t</MissedApproachLegs>\n"
    )


def straight_in(kind, rw, suffix, low, extra, rec=""):
    """ILS or RNAV: IF 5 NM before the FAF, FAF on a 3 degree path, runway."""
    crs, f = mag(ENDS[rw][1]), faf_nm(rw)
    i, fx = f"YED{rw}I"[1:], f"YED{rw}F"[1:]
    th = round(ENDS[rw][2] / 0.3048) + 50
    turn = "R" if rw in ("30", "21") else "L"
    tf = f'magneticCourse="{crs:.1f}"'
    return (
        f"\t\t<!-- Fictional {kind} runway {rw}: {i} {f + 5:.1f} NM ({IF_ALT} ft), {fx} {f:.1f} NM ({FAF_ALT} ft), "
        f"3 degree path; suggested minimum {low} ft.  Missed: {MISSED} ft, then EB and hold. -->\n"
        f'\t\t<Approach type="{kind}" runway="{rw}" designator="NONE" suffix="{suffix}" gpsOverlay="FALSE" {extra}'
        f'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{fx}" altitude="{FAF_ALT}.0F" heading="{true(crs):.1f}" '
        f'missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        + leg(
            "IF",
            i,
            f'altitudeDescriptor="+" altitude1="{IF_ALT}.0F" isIAF="TRUE" isIF="TRUE"',
        )
        + leg(
            "TF",
            fx,
            f'{tf} distance="5.0N" altitudeDescriptor="+" altitude1="{FAF_ALT}.0F" isFAF="TRUE"',
        )
        + leg(
            "CF" if rec else "TF",
            f"RW{rw}",
            f'flyOver="FALSE" {rec}{tf} distance="{f:.1f}N" altitudeDescriptor="A" altitude1="{th}.0F" isMAP="TRUE"',
        )
        + "\t\t\t</ApproachLegs>\n"
        + missed(crs, turn)
        + "\t\t</Approach>\n"
    )


def ndb30():
    """BQ to runway 30: the one approach track the 1978 guide documents.  Procedure turn at BQ."""
    e = ENDS["30"][0]
    t = bearing(BQ_XY, e)
    crs, d = mag(t), math.dist(BQ_XY, e) / NM
    rec = 'recommendedType="NDB" recommendedRegion="CY" recommendedIdent="BQ" '
    out = (crs + 180) % 360
    return (
        f"\t\t<!-- NDB runway 30 from BQ, {d:.1f} NM, {crs:.0f} magnetic: beacon, distance and track from the 1978 guide; altitudes "
        "are ours.  Suggested minimum 2720 ft.  Procedure turn left within 10 NM of BQ. -->\n"
        f'\t\t<Approach type="NDB" runway="30" designator="NONE" suffix="Z" gpsOverlay="TRUE" fixType="NDB" fixRegion="CY" '
        f'fixIdent="BQ" altitude="3500.0F" heading="{true(crs):.1f}" missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        + leg(
            "IF",
            "BQ",
            'altitudeDescriptor="+" altitude1="3500.0F" isIF="TRUE" isFAF="TRUE"',
        )
        + leg(
            "CF",
            "RW30",
            f'flyOver="FALSE" {rec}theta="{crs:.1f}" rho="{d:.1f}N" magneticCourse="{crs:.1f}" distance="{d:.1f}N" '
            'altitudeDescriptor="+" altitude1="2720.0F" isMAP="TRUE"',
        )
        + "\t\t\t</ApproachLegs>\n"
        + missed(crs, "R")
        + '\t\t\t<Transition transitionType="FULL" fixType="NDB" fixRegion="CY" fixIdent="BQ" altitude="4000.0F" name="BQ">\n'
        "\t\t\t\t<TransitionLegs>\n"
        + "\t"
        + leg(
            "PI",
            "BQ",
            f'turnDirection="L" {rec}theta="{out:.1f}" rho="0.1N" magneticCourse="{(out + 45) % 360:.1f}" distance="10.0N" '
            'altitudeDescriptor="+" altitude1="4000.0F"',
        )
        + "\t"
        + leg(
            "CF",
            "BQ",
            f'flyOver="FALSE" {rec}theta="{out:.1f}" rho="0.1N" magneticCourse="{crs:.1f}" distance="3.0N" '
            'altitudeDescriptor="+" altitude1="3500.0F"',
        )
        + "\t\t\t\t</TransitionLegs>\n\t\t\t</Transition>\n\t\t</Approach>\n"
    )


def ndb03():
    """XD to runway 03: XD is 1.8 NM out and 0.4 degrees off the runway's line.  Procedure turn west of XD, away from downtown."""
    e, x = ENDS["03"][0], local(*map(float, XD))
    t = bearing(x, e)
    crs, d = mag(t), math.dist(x, e) / NM
    step = back("03", faf_nm("03"))  # ED03F, the RNAV's FAF
    s = math.dist(step, x) / NM
    rec = 'recommendedType="NDB" recommendedRegion="CY" recommendedIdent="XD" '
    out = (crs + 180) % 360
    return (
        f"\t\t<!-- Fictional NDB runway 03 from XD, {d:.1f} NM, {crs:.0f} magnetic.  Procedure turn left within 10 NM of XD (4000), "
        f"3500 to ED03F ({s:.1f} NM before XD; a 118 m tower is under the track further out), XD at 2900; suggested minimum 2720 ft. -->\n"
        f'\t\t<Approach type="NDB" runway="03" designator="NONE" suffix="Z" gpsOverlay="TRUE" fixType="NDB" fixRegion="CY" '
        f'fixIdent="XD" altitude="2900.0F" heading="{true(crs):.1f}" missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        + leg(
            "IF",
            "XD",
            'altitudeDescriptor="+" altitude1="2900.0F" isIF="TRUE" isFAF="TRUE"',
        )
        + leg(
            "CF",
            "RW03",
            f'flyOver="FALSE" {rec}theta="{crs:.1f}" rho="{d:.1f}N" magneticCourse="{crs:.1f}" distance="{d:.1f}N" '
            'altitudeDescriptor="+" altitude1="2720.0F" isMAP="TRUE"',
        )
        + "\t\t\t</ApproachLegs>\n"
        + missed(crs, "L")
        + '\t\t\t<Transition transitionType="FULL" fixType="NDB" fixRegion="CY" fixIdent="XD" altitude="4000.0F" name="XD">\n'
        "\t\t\t\t<TransitionLegs>\n"
        + "\t"
        + leg(
            "PI",
            "XD",
            f'turnDirection="L" {rec}theta="{out:.1f}" rho="0.1N" magneticCourse="{(out + 45) % 360:.1f}" distance="10.0N" '
            'altitudeDescriptor="+" altitude1="4000.0F"',
        )
        + "\t"
        + leg(
            "CF",
            "ED03F",
            f'flyOver="FALSE" {rec}theta="{out:.1f}" rho="{s:.1f}N" magneticCourse="{crs:.1f}" distance="3.0N" '
            'altitudeDescriptor="+" altitude1="3500.0F"',
        )
        + "\t"
        + leg(
            "CF",
            "XD",
            f'flyOver="FALSE" {rec}theta="{out:.1f}" rho="0.1N" magneticCourse="{crs:.1f}" distance="{s:.1f}N" '
            'altitudeDescriptor="+" altitude1="2900.0F"',
        )
        + "\t\t\t\t</TransitionLegs>\n\t\t\t</Transition>\n\t\t</Approach>\n"
    )


def ndb_a(points):
    """Circling approach to EB, on the field, from the north-west along runway 12's direction."""
    e = local(*EB)
    a = math.radians(R12.hdg)
    for tag, nm in (("I", 10), ("F", 5)):
        points[f"EDNA{tag}"] = e[0] - nm * NM * math.sin(a), e[1] - nm * NM * math.cos(
            a
        )
    crs = mag(R12.hdg)
    tf = f'magneticCourse="{crs:.1f}" distance="5.0N"'
    return (
        "\t\t<!-- Fictional NDB-A, circling, on EB (on the field): EDNAI 10 NM (4000), EDNAF 5 NM (3500), EB; minimum 2900 ft. -->\n"
        '\t\t<Approach type="NDB" designator="NONE" suffix="A" gpsOverlay="FALSE" fixType="TERMINAL_WAYPOINT" fixRegion="CY" '
        f'fixIdent="EDNAF" altitude="3500.0F" heading="{true(crs):.1f}" missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        + leg(
            "IF",
            "EDNAI",
            'altitudeDescriptor="+" altitude1="4000.0F" isIAF="TRUE" isIF="TRUE"',
        )
        + leg(
            "TF",
            "EDNAF",
            f'{tf} altitudeDescriptor="+" altitude1="3500.0F" isFAF="TRUE"',
        )
        + leg(
            "TF",
            "EB",
            f'flyOver="TRUE" {tf} altitudeDescriptor="A" altitude1="2900.0F" isMAP="TRUE"',
        )
        + "\t\t\t</ApproachLegs>\n"
        + missed(crs, "L")
        + "\t\t</Approach>\n"
    )


def procedures():
    """Waypoints, departure and approaches, in the order the compiler wants."""
    points = {}
    for rw in ENDS:
        points[f"ED{rw}I"], points[f"ED{rw}F"] = back(rw, faf_nm(rw) + 5), back(
            rw, faf_nm(rw)
        )
    circling = ndb_a(points)
    o = "".join(
        f'\t\t<Waypoint {at(xy, ".6f")} waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" waypointIdent="{n}" waypointRegion="CY"/>\n'
        for n, xy in points.items()
    )
    o += "\t\t<!-- Fictional departure: runway heading to 3200 ft, then vectors.  AROUK and ABENY are real fixes. -->\n"
    o += '\t\t<Departure name="NAMAO1">\n\t\t\t<RunwayTransitions>\n'
    for rw in ("03", "12", "21", "30"):
        crs = mag(ENDS[rw][1])
        o += (
            f'\t\t\t\t<RunwayTransitionLegs number="{rw}" designator="NONE">\n'
            f'\t\t\t\t\t<Leg type="VA" magneticCourse="{crs:.1f}" altitudeDescriptor="+" altitude1="3200.0F"/>\n'
            f'\t\t\t\t\t<Leg type="VM" magneticCourse="{crs:.1f}"/>\n\t\t\t\t</RunwayTransitionLegs>\n'
        )
    o += "\t\t\t</RunwayTransitions>\n\t\t\t<CommonRouteLegs/>\n\t\t\t<EnrouteTransitions>\n"
    for f in ("AROUK", "ABENY"):
        o += (
            f'\t\t\t\t<EnrouteTransitionLegs name="{f}">\n\t\t\t\t\t<Leg type="IF" fixType="WAYPOINT" fixRegion="CY" fixIdent="{f}" '
            'altitudeDescriptor="-" altitude1="7000.0F"/>\n\t\t\t\t</EnrouteTransitionLegs>\n'
        )
    o += "\t\t\t</EnrouteTransitions>\n\t\t</Departure>\n"
    for rw, ident, low in (("12", "INM", 2450), ("30", "IED", 2420)):
        rec = (
            f'recommendedType="LOCALIZER" recommendedRegion="CY" recommendedIdent="{ident}" '
            f'theta="{(mag(ENDS[rw][1]) + 180) % 360:.1f}" rho="2.5N" '
        )
        o += straight_in("ILS", rw, "X", low, "", rec)
    o += ndb30() + ndb03() + circling
    for rw, low in (("12", 2500), ("30", 2480), ("03", 2720), ("21", 2700)):
        o += straight_in(
            "RNAV",
            rw,
            "Y",
            low,
            'lnav="TRUE" ' + ('lpv="TRUE" ' if rw in ("12", "30") else ""),
        )
    return o, points


DELETE = (
    'ApronLights="TRUE" Aprons="TRUE" Frequencies="TRUE" Helipads="TRUE" Runways="TRUE" Starts="TRUE" Taxiways="TRUE" '
    'VectorPlacement="TRUE" BoundaryFences="TRUE" Jetways="TRUE" ControlTowers="TRUE" Departures="TRUE" Arrivals="TRUE" '
    'PaintedElements="TRUE" LightSupports="TRUE" TaxiwaySigns="TRUE" ILSs="TRUE" TerminalWaypoints="TRUE" '
    'TerminalNDBs="FALSE" ProjectedMeshes="FALSE" GLSs="FALSE"'
)


def check(pts, spots):
    """No stand may touch a building, another stand or a taxi route it does not hang on."""
    bad = []
    walls = [
        (s.title, Polygon(gb.outline(s, r))) for _n, s in gb.sites() for r in s.rects
    ]
    rings = [(f"{k + 1} {s[0]}", s) for k, s in enumerate(spots)]
    from shapely.geometry import Point

    for i, (n, s) in enumerate(rings):
        disc = Point(s[4]).buffer(s[3])
        bad += [(n, t) for t, w in walls if w.intersects(disc)]
        for m, q in rings[i + 1 :]:
            if math.dist(s[4], q[4]) < s[3] + q[3]:
                bad.append((n, m))
    return bad


def main():
    pts, edges, spots, holds = network()
    paved = pavement(pts, edges)
    boards, unplaced = signs(pts, edges, holds, paved, spots)
    assert all(len(re.sub("[a-z]", "", s[0])) <= 17 for s in boards), "sign too long"
    clashes = check(pts, spots)
    assert not clashes, clashes
    out = [
        '<?xml version="1.0"?>\n<FSData version="9.0">\n',
        "\t<!-- Generated by airport-cyed/tools/gen_cyed.py: edit that, not this file. -->\n",
    ]
    clear = {**BUILDINGS, "ExclusionFlags": 6, **NO_TREES}
    out += [
        polygon(
            "CYED 12/30 strip", strip(R12, -900, R12.length + 900, -120, 120), clear
        ),
        polygon("CYED 12/30 army compound", strip(R12, -260, 1190, 100, 262), clear),
        polygon("CYED 03/21 strip", strip(R03, -700, R03.length + 700, -90, 90), clear),
    ]
    for k, g in enumerate(solid(paved.buffer(12).simplify(1.0))):
        out.append(
            polygon(f"CYED pavement clear {k + 1}", list(g.exterior.coords)[:-1], clear)
        )
    for k, g in enumerate(compound(paved)):
        attrs = {**BUILDINGS, "MaterialGUID": GRASS, "Layer": -50, "ExclusionFlags": 3}
        out.append(
            polygon(
                f"CYED grass over compound {k + 1}", list(g.exterior.coords)[:-1], attrs
            )
        )
    for name, s in gb.sites():
        body = f'<LibraryObject name="{c.guid(name)}" scale="1.000000"/>'
        out.append(scenery(s.title, body, (s.x, s.y), s.hdg))
        for k, r in enumerate(s.rects):
            out.append(
                polygon(
                    f"{name} block {k + 1}",
                    gb.outline(s, r, 3.0),
                    {**BUILDINGS, **NO_TREES},
                )
            )
    for title, shape in LOTS:  # clears what the sim itself puts on the lot
        out.append(polygon(f"CYED {title}", [lot(*p) for p in shape], clear))
    out.append(car_parks())
    for title, xy in (
        ("30", R12.at(R12.length - 420, 95)),
        ("12", R12.at(520, -95)),
        ("03", R03.at(330, 80)),
    ):
        sock = '<Windsock poleHeight="6.000000" sockLength="3.600000" lighted="TRUE" containerTitle="Windsock"/>'
        out.append(scenery(f"windsock, {title} end (position assumed)", sock, xy))
    out.append(
        scenery(
            "rotating beacon by the midfield tower (position assumed)",
            # a bare <Beacon> draws nothing: it needs a mast to hang on (the sim's RotatingBeacon_Tower, as in the SDK docs)
            '<LibraryObject name="{A04B772A-6BBF-4103-B263-D479BCCE71F5}" scale="1.000000"/>\n'
            '\t\t<AttachedObject attachpointName="attachpt_beacon" instanceId="{6E0B6B5E-6C55-4E0C-9C39-6C7E3F0ACED1}" pitch="0.000000" '
            'bank="0.000000" heading="0.000000">\n\t\t\t<RandomAttach randomness="ALWAYS_DISPLAY" probability="1.0"/>\n'
            '\t\t\t<Beacon type="MILITARY" baseType="AIRPORT"/>\n\t\t</AttachedObject>',
            (1150, -330),
        )
    )
    mid = R12.at(R12.length / 2)
    out.append(ground_xml(R12) + ground_xml(R03))
    out.append(
        '\t<Airport displayName="Airport (CYED)" groupIndex="1" groupID="1" groupGenerated="FALSE" region="North America" '
        f'country="Canada" state="Alberta" city="Edmonton" name="Edmonton (CFB Namao)" ident="CYED" {at(mid, ".14f")} alt="{c.ALT:.6f}" '
        f'magvar="{-MAGVAR:.6f}" trafficScalar="1.000000" airportTestRadius="5000.000000" applyFlatten="FALSE" isOnTIN="FALSE" '
        'tinColorCorrection="TRUE">\n\t\t<AirportArchetype/>\n'
    )
    for title, k in (
        ("Taxi Pts", 2),
        ("Taxi Paths", 3),
        ("Parking", 4),
        ("Aprons", 5),
        ("Signs", 6),
    ):
        out.append(
            f'\t\t<Group displayName="{title}" parentGroupID="1" groupIndex="{k}" groupID="{k}" groupGenerated="FALSE"/>\n'
        )
    out.append(
        '\t\t<Services>\n\t\t\t<Fuel type="100" availability="YES"/>\n\t\t\t<Fuel type="JETA1" availability="YES"/>\n\t\t</Services>\n'
        f'\t\t<Tower {at((-46.5, -90.0))} alt="{691.5 + 19.5:.3f}"/>\n'
    )
    out.append(taxi_xml(pts, edges, spots))
    out.append(runway_xml(R12, 1, "RIGHT", True) + runway_xml(R03, 2, "RIGHT", False))
    out.append(
        apron_xml()
        + "\t\t<PaintedElements/>\n\t\t<ApronEdgeLights/>\n"
        + signs_xml(boards)
    )
    for f, t, n in (
        (118.0, "TOWER", "NAMAO TOWER"),
        (121.7, "GROUND", "NAMAO GROUND"),
        (128.35, "ATIS", "NAMAO ATIS"),
        (119.5, "APPROACH", "EDMONTON TERMINAL"),
        (119.5, "DEPARTURE", "EDMONTON TERMINAL"),
    ):
        out.append(f'\t\t<Com frequency="{f:.6f}" type="{t}" name="{n}"/>\n')
    proc, _pts = procedures()
    out.append(proc)
    gone = " ".join("deleteAll" + a for a in DELETE.split())
    out.append(
        f'\t\t<DeleteAirport deleteAllApproaches="TRUE" {gone}/>\n\t</Airport>\n'
    )
    mv = f'magvar="{-MAGVAR:.6f}" region="CY"'
    out.append(
        "\t<!-- EB is still in the sim (2026); same ident, region, frequency and position, so ours stands in if the sim drops it. -->\n"
        f'\t<Ndb lat="{EB[0]:.6f}" lon="{EB[1]:.6f}" alt="2257F" type="MH" frequency="256.0" range="37N" {mv} ident="EB" name="NAMAO"/>\n'
        "\t<!-- BQ: 242 kHz, 6.8 NM on 310 true from runway 30's end (1978 guide); closed since. -->\n"
        f'\t<Ndb {at(BQ_XY, ".6f")} alt="2150F" type="MH" frequency="242.0" range="25N" {mv} ident="BQ" name="NAMAO OUTER"/>\n'
        "\t<!-- XD: 266 kHz, closed since.  An exact copy of airport-cyxd's, so the sim keeps one when both are installed. -->\n"
        f'\t<Ndb lat="{XD[0]}" lon="{XD[1]}" alt="2200F" type="MH" frequency="266.0" magvar="343.782990" region="CY" ident="XD" name="EDMONTON"/>\n'
        "\t<!-- Namao's TACAN, UED channel 87X (114.0), at 53 40 43 N 113 27 39 W; closed by 2008 (Canada Flight Supplement). -->\n"
    )
    t = 'lat="53.678611" lon="-113.460833"'
    out.append(
        f'\t<Vor {t} alt="2255F" type="HIGH" frequency="114.000" range="130N" {mv} ident="UED" name="NAMAO" nav="TRUE" '
        f'dmeOnly="TRUE" dme="TRUE" tacan="TRUE">\n\t\t<Dme {t} alt="2255F"/>\n\t</Vor>\n</FSData>\n'
    )
    c.XML.parent.mkdir(parents=True, exist_ok=True)
    c.XML.write_text("".join(out), encoding="utf-8", newline="\n")
    print(
        len(pts),
        "taxi points,",
        len(edges),
        "paths,",
        len(spots),
        "stands,",
        len(holds),
        "holds,",
        len(boards),
        "signs; no room for",
        unplaced,
    )


if __name__ == "__main__":
    main()
