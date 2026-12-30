"""Generate the corner cones and the whole of CEE6.xml: runway, taxi routes, parking, tree and building exclusions, building
placements and the two circling approaches.
    python -I airport-cee6/tools/gen_buildings.py   (first: palette and building models)
    python -I airport-cee6/tools/gen_cee6.py
CEE6.xml is rewritten from scratch, so change this file, not the XML.  Do not save the project from the Scenery Editor: it
drops the Waypoint and Approach elements (seen on H28).  Coordinates are the local frame of cee6.py.
"""

import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cee6 as c  # noqa: E402
import gen_buildings as gb  # noqa: E402

GRASS = "{0E12195B-4A50-42D1-B8C8-177B270F3AAB}"  # stock runway grass, as on H28
MOWN = "{322DE917-E25D-4AD8-BFBB-4D5F4D259413}"  # stock striped mown grass, as on H28
MAGVAR = 13.63  # degrees east (Little Navmap); the XML wants east negative
HALF, SIDE = c.RWY_LEN / 2, c.RWY_WID / 2
CONE_H, CONE_R, CONE_OUT, CONE_GAP = 1.2, 0.9, 1.5, 5.0
# Night light on each red cone, steady and lit at night only: a flare to be seen from the air, and a dim pool on the grass.
# (intensity in cd, cone angle, flare only), as gen_port.Mesh.lights.  Brightness is a guess: tune it here.
NIGHT_LIGHTS = [(10000.0, 360.0, True), (150.0, 165.0, False)]

# --- taxi network -----------------------------------------------------------------------------------------------------
# The mown lane from the strip to the airpark's lane, then the lane itself (y = -106.3) and each lot's driveway or track.
LANE_Y = -106.3
JOIN = 181.0  # metres from the runway midpoint towards 24 where the mown lane meets the centreline
POINTS = {
    "06": c.rwy(-HALF + 15),
    "24": c.rwy(HALF - 15),
    "join": c.rwy(JOIN),
    "hold": (207, 11),
    "t1": (245, -9),
    "t2": (277, -35),
    "t3": (290, -62),
    "lane": (292, LANE_Y),
}
SPINE = ["hold", "t1", "t2", "t3", "lane"]
# number: (building, where the branch leaves the lane (x) or a named point, points on the way, parking x, y, nose heading)
LOTS = [
    ("b160 garage", -121, [(-118, -128), (-110, -148)], (-107.5, -156), 345),
    ("b159 house", -57, [(-57, -132), (-42, -150)], (-39, -162), 350),
    ("b158 hangar", 7.5, [(7.5, -135), (7, -152)], (7.5, -164), 0),
    ("b157 lawn tie-down", 7.5, [(7.5, -135)], (28, -152.5), 270),
    ("b155 hangar", 75, [(75, -160), (84, -181)], (90.6, -201.5), 0),
    ("b061 garage", 139, [(141, -128), (144, -145)], (141.5, -158), 345),
    ("b153 garage", 205, [(206, -135), (212, -170)], (217.6, -189.5), 350),
    ("b148 hangar", 231, [(231, -200), (229, -222)], (224.8, -239.5), 0),
    ("b151 hangar", 231, [(231, -200), (229, -222), (207, -246)], (210.5, -266), 0),
    ("b149 hangar", 272, [(275, -132), (288, -165), (292, -195)], (291, -213.5), 0),
    (
        "b144 hangar",
        337,
        [(336, -138), (316.5, -160), (316.5, -210), (331, -222)],
        (341, -236),
        330,
    ),
    ("b141 garage", 404, [(405, -135)], (406, -170), 0),
    (
        "b143 hangar",
        404,
        [(405, -135), (422, -165), (422, -212)],
        (405, -238.4),
        90,
    ),
    (
        "b140 garage",
        452,
        [(460, -126), (476, -151), (480, -190), (475, -217)],
        (461, -229),
        80,
    ),
    ("b147 hangar", "t1", [(310, -12), (358, -20)], (384.5, -40.3), 240),
]
RADIUS = 6.5  # parking radius: a light single

# --- approaches -------------------------------------------------------------------------------------------------------
# Lowest circling altitude: terrain within 1.7 NM reaches 2,531 ft (NRCan 1 m DTM) + 82 ft of trees + 300 ft = 2,913 ft.
FIELD_FT = 2414
MDA, FAF_ALT, IF_ALT, MISSED = 3000, 3800, 4000, 4000


def pt(xy, tag="Vertex"):
    la, lo = c.latlon(*xy)
    return f'<{tag} lat="{la:.8f}" lon="{lo:.8f}"/>'


def cone(m, x, z, red=False):
    """White cone with a black top, or an all-red one, as H28's, run 0.5 m into the ground."""
    n, top = 12, 0.28

    def ring(y, r):
        a = [2 * math.pi * i / n for i in range(n)]
        return [(x + r * math.cos(t), y, z + r * math.sin(t)) for t in a]

    def rad(y):
        return CONE_R + (0.14 - CONE_R) * y / CONE_H

    levels = [(-0.5, CONE_R), (0, CONE_R), (CONE_H - top, rad(CONE_H - top))]
    levels.append((CONE_H, 0.14))
    colours = (c.gp.RED,) * 3 if red else (c.gp.WHITE, c.gp.WHITE, c.BLACK)
    for (y0, r0), (y1, r1), sw in zip(levels, levels[1:], colours):
        a, b = ring(y0, r0), ring(y1, r1)
        for i in range(n):
            j = (i + 1) % n
            t = 2 * math.pi * (i + 0.5) / n
            m.poly_out([a[i], a[j], b[j], b[i]], sw, (math.cos(t), 0.01, math.sin(t)))
    m.poly_out(ring(CONE_H, 0.14), colours[-1], (0, 1, 0))


def night_light(m, x, z):
    """Small lamp on top of a cone: a lens that glows at night, and the lights just above it."""
    r, y0, y1 = 0.09, CONE_H + 0.01, CONE_H + 0.2
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = (x + r * (dx - dz), z + r * (dz + dx)), (
            x + r * (dx + dz),
            z + r * (dz - dx),
        )
        side = [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])]
        m.poly_out(side, c.gp.GLOW, (dx, 0, dz), True)
    top = [
        (x - r, y1, z - r),
        (x + r, y1, z - r),
        (x + r, y1, z + r),
        (x - r, y1, z + r),
    ]
    m.poly_out(top, c.gp.GLOW, (0, 1, 0), True)
    for light in NIGHT_LIGHTS:
        m.lights.append((x, y1 + 0.1, z, *light))


def cones():
    """One runway end: three cones in an L at each corner (corner, along the edge, outboard).  The corner one is red with a
    night light on top.  One model, because the sim stops drawing a lone cone a few hundred metres out (H28).  Origin on the
    threshold, +z up the runway.
    """
    m = c.Mesh()
    for k in (-1, 1):
        e = k * (SIDE + CONE_OUT)
        for x, z in ((e, 0), (e, CONE_GAP), (e + k * CONE_GAP, 0)):
            cone(m, x, z, red=(x, z) == (e, 0))
        night_light(m, e, 0)
    m.save("cee6_cones")


def scenery(title, name, xy, hdg=0.0):
    la, lo = c.latlon(*xy)
    return (
        f"\t<!-- {title} -->\n"
        f'\t<SceneryObject lat="{la:.8f}" lon="{lo:.8f}" alt="0.00000000000000" pitch="0.000000" bank="0.000000" '
        f'heading="{hdg:.6f}" imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" snapToNormal="FALSE">\n'
        f'\t\t<LibraryObject name="{c.guid(name)}" scale="1.000000"/>\n\t</SceneryObject>\n'
    )


ATTR = {
    "ExcludeDetectedBuildings": ("{5C1A2387-1F07-47DF-A569-962CF6258E55}", "UINT8"),
    "ExcludeOSMBuildings": ("{F3C2635D-9F2F-458F-8663-90B3837BED09}", "UINT8"),
    "ExcludeMSBuildings": ("{F78A3074-8AD5-4B8B-92C4-C1C948BB7AA5}", "UINT8"),
    "ExcludeTIN": ("{18B58CBF-AE02-4A19-8AA9-3809E8E73400}", "UINT8"),
    "ExclusionFlags": ("{4CACC252-E6DC-419A-B20C-16EC601DF70E}", "UINT32"),
    "VegetationScale": ("{6A043F59-E6F2-4117-A2E4-D510E7317C29}", "UINT32"),
    "VegetationDensity": ("{41EFF715-C392-4B31-A457-50A504353A90}", "UINT32"),
    "VegetationFalloff": ("{E82ABE17-FB4C-4F67-A28C-ED41969AEAD6}", "FLOAT32"),
}
BUILDINGS = {
    "ExcludeDetectedBuildings": 1,
    "ExcludeOSMBuildings": 1,
    "ExcludeMSBuildings": 1,
}


def trees(falloff):
    return {
        "VegetationScale": 0,
        "VegetationDensity": 0,
        "VegetationFalloff": f"{falloff:.6f}",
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
    out += [f"\t\t{pt(p)}\n" for p in pts]
    return "".join(out) + "\t</Polygon>\n"


def ribbon(pts, half):
    """Outline of a path, half metres each side, with mitred corners and half a width added at each end."""
    left, right = [], []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        d0 = _unit(a, p) if i else _unit(p, b)
        d1 = _unit(p, b) if i < len(pts) - 1 else d0
        nx, ny = d0[1] + d1[1], -(d0[0] + d1[0])
        k = half * 2 / max(nx * nx + ny * ny, 1.0)
        e = -half if i == 0 else half if i == len(pts) - 1 else 0
        q = p[0] + e * d1[0], p[1] + e * d1[1]
        right.append((q[0] + nx * k, q[1] + ny * k))
        left.append((q[0] - nx * k, q[1] - ny * k))
    return right + left[::-1]


def _unit(a, b):
    n = math.dist(a, b)
    return (b[0] - a[0]) / n, (b[1] - a[1]) / n


def clear_zone():
    """No trees 45 m either side of the runway, widening to 75 m at 500 m beyond each end.  The real trees there are up to
    24 m tall (LiDAR), and the climb-out is over them 50 m past the 24 end."""
    e = HALF + 500
    s = [(-e, 75), (-HALF, 45), (HALF, 45), (e, 75)]
    return [c.rwy(a, b) for a, b in s] + [c.rwy(a, -b) for a, b in s[::-1]]


def network():
    """Named points, edges (type, from, to) and parking spots."""
    points, edges, spots = dict(POINTS), [], []
    edges += [("RUNWAY", "06", "join"), ("RUNWAY", "join", "24")]
    edges.append(("TAXI", "join", "hold"))
    edges += [("TAXI", a, b) for a, b in zip(SPINE, SPINE[1:])]
    exits = {x for _t, x, *_ in LOTS if not isinstance(x, str)}
    along = sorted([*exits, POINTS["lane"][0]])
    name = {x: "lane" if x == POINTS["lane"][0] else f"lane {x}" for x in along}
    for x in sorted(exits):
        points[name[x]] = (x, LANE_Y)
    edges += [("TAXI", name[a], name[b]) for a, b in zip(along, along[1:])]
    seen, routes = {}, []
    for title, x, way, spot, hdg in LOTS:
        at = x if isinstance(x, str) else name[x]
        start = at
        for w in way:  # lots that share a track share its points
            if w not in seen:
                seen[w] = f"p{len(seen)}"
                points[seen[w]] = w
            if ("TAXI", at, seen[w]) not in edges:
                edges.append(("TAXI", at, seen[w]))
            at = seen[w]
        spots.append((title, spot, hdg, at))
        routes.append((title, [points[start], *way, spot]))
    return points, edges, spots, routes, [name[x] for x in along]


def taxi_xml(points, edges, spots):
    ids = {n: i for i, n in enumerate(points)}
    o = []
    for g, (n, xy) in enumerate(points.items()):
        la, lo = c.latlon(*xy)
        kind = "HOLD_SHORT" if n == "hold" else "NORMAL"
        o.append(
            f'\t\t<TaxiwayPoint displayName="{n}" parentGroupID="2" groupIndex="{g}" index="{ids[n]}" type="{kind}" '
            f'orientation="FORWARD" lat="{la:.14f}" lon="{lo:.14f}"/>\n'
        )
    for k, (title, xy, hdg, _at) in enumerate(spots):
        la, lo = c.latlon(*xy)
        o.append(
            f'\t\t<TaxiwayParking displayName="{title}" parentGroupID="4" groupIndex="{k}" index="{len(ids) + k}" '
            f'type="RAMP_GA_SMALL" lat="{la:.14f}" lon="{lo:.14f}" heading="{hdg:.6f}" radius="{RADIUS:.6f}" name="PARKING" '
            f'number="{k + 1}" suffix="NONE" numberMarking="FALSE" has3DMesh="FALSE" drawDirt="FALSE" '
            'passengerAccessType="RAMP" numberBiasX="0.000000" numberBiasZ="0.000000" numberHeading="0.000000"/>\n'
        )
    o.append('\t\t<TaxiName index="0" name=""/>\n')
    tail = (
        'drawSurface="FALSE" drawDetail="FALSE" groundMerging="TRUE" excludeVegetationAround="TRUE" '
        'excludeVegetationInside="TRUE"/>\n'
    )
    paths = [(t, ids[a], ids[b]) for t, a, b in edges]
    paths += [("PARKING", ids[s[3]], len(ids) + k) for k, s in enumerate(spots)]
    for g, (t, a, b) in enumerate(paths):
        extra = (
            f'width="{c.RWY_WID:.6f}" weightLimit="0" number="06" designator="NONE"'
            if t == "RUNWAY"
            else 'width="8.000000" weightLimit="0" name="0"'
        )
        o.append(
            f'\t\t<TaxiwayPath parentGroupID="3" groupIndex="{g}" type="{t}" surface="{GRASS}" centerLine="FALSE" '
            f'start="{a}" end="{b}" {extra} {tail}'
        )
    return "".join(o)


def runway_xml():
    la, lo = c.latlon(*c.RWY_C)
    ends = [(c.rwy(-HALF + 25), c.RWY_HDG), (c.rwy(HALF - 25), c.RWY_HDG + 180)]
    starts = ""
    for (xy, h), e in zip(ends, ("PRIMARY", "SECONDARY")):
        sla, slo = c.latlon(*xy)
        starts += f'\t\t\t<RunwayStart end="{e}" lat="{sla:.14f}" lon="{slo:.14f}" alt="{c.ALT:.6f}" heading="{h:.6f}"/>\n'
    marks = (
        "edges threshold alternateThreshold fixedDistance alternateFixedDistance touchdown alternateTouchdown dashes "
        "ident leadingZeroIdent precision alternatePrecision edgePavement singleEnd primaryClosed secondaryClosed "
        "primaryStol secondaryStol noThresholdEndArrows"
    )
    return (
        f'\t\t<Runway parentGroupID="1" groupIndex="3" lat="{la:.14f}" lon="{lo:.14f}" alt="{c.ALT:.6f}" '
        f'heading="{c.RWY_HDG:.6f}" length="{c.RWY_LEN:.6f}" width="{c.RWY_WID:.6f}" patternAltitude="304.800000" '
        f'surface="{GRASS}" transparent="FALSE" number="06" designator="NONE" primaryLanding="TRUE" primaryTakeoff="TRUE" '
        'primaryPattern="LEFT" secondaryLanding="TRUE" secondaryTakeoff="TRUE" secondaryPattern="LEFT" '
        'primaryMarkingBias="0.000000" secondaryMarkingBias="0.000000" groundMerging="TRUE" '
        'excludeVegetationAround="TRUE" excludeBuildingAround="TRUE">\n'
        "\t\t\t<Markings "
        + " ".join(f'{m}="FALSE"' for m in marks.split())
        + '/>\n\t\t\t<Lights center="NONE" edge="NONE"/>\n'
        + starts
        + "".join(  # the same layers as H28's runway
            f'\t\t\t<Material guid="{g}" type="Base tiled" tilingU="1.000000" tilingV="1.000000" width="1.000000" '
            'falloff="0.000000" opacity="255"/>\n'
            for g in (GRASS, MOWN, "{00000000-0000-0000-0000-000000000000}")
        )
        + "\t\t</Runway>\n"
    )


def approach(suffix, side, along):
    """Circling approach along the runway line.  along = +1 flies towards 24's end (from the west), -1 from the east."""
    fix = {}
    for tag, nm in (("I", 10.0), ("F", 5.0), ("M", 0.0)):
        fix[tag] = c.rwy(-along * nm * 1852.0)
    course = (c.RWY_HDG + (0 if along > 0 else 180) - MAGVAR) % 360
    back = (course + 180) % 360
    ids = {k: f"TW{suffix}{k}{side}" for k in fix}
    o = [
        f"\t\t<!-- Fictional RNAV (GPS)-{suffix}, circling to either runway; final course {course:.0f} magnetic from the "
        f"{'west' if side == 'W' else 'east'}.\n"
        f"\t\t     IF {ids['I']} 10 NM ({IF_ALT}), FAF {ids['F']} 5 NM ({FAF_ALT}), MAP {ids['M']} over the field, "
        f"circling MDA {MDA} ({MDA - FIELD_FT} ft above the runway).\n"
        f"\t\t     Missed: climb on course to {MISSED}, then direct {ids['I']} and hold. -->\n"
    ]
    for k, xy in fix.items():
        la, lo = c.latlon(*xy)
        o.append(
            f'\t\t<Waypoint lat="{la:.6f}" lon="{lo:.6f}" waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" '
            f'waypointIdent="{ids[k]}" waypointRegion="CY"/>\n'
        )

    def leg(kind, k, rest):
        f = f'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{ids[k]}" '
        return f'\t\t\t\t<Leg type="{kind}" {f if k else ""}{rest}/>\n'

    tf = f'magneticCourse="{course:.1f}" distance="5.0N" '
    # "+" is at or above; the MDA has "A", as on H28
    ids[None] = ""
    o += [
        f'\t\t<Approach type="RNAV" designator="NONE" suffix="{suffix}" gpsOverlay="FALSE" lnav="TRUE" '
        f'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{ids["F"]}" altitude="{FAF_ALT}.0F" heading="{(course + MAGVAR) % 360:.1f}" '
        f'missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n',
        leg(
            "IF",
            "I",
            f'altitudeDescriptor="+" altitude1="{IF_ALT}.0F" isIAF="TRUE" isIF="TRUE"',
        ),
        leg(
            "TF",
            "F",
            tf + f'altitudeDescriptor="+" altitude1="{FAF_ALT}.0F" isFAF="TRUE"',
        ),
        leg(
            "TF",
            "M",
            'flyOver="TRUE" '
            + tf
            + f'altitudeDescriptor="A" altitude1="{MDA}.0F" isMAP="TRUE"',
        ),
        "\t\t\t</ApproachLegs>\n\t\t\t<MissedApproachLegs>\n",
        leg(
            "CA",
            None,
            f'turnDirection="{"L" if along > 0 else "R"}" magneticCourse="{course:.1f}" altitudeDescriptor="+" '
            f'altitude1="{MISSED}.0F"',
        ),
        leg(
            "DF",
            "I",
            f'flyOver="FALSE" altitudeDescriptor="+" altitude1="{MISSED}.0F"',
        ),
        leg(
            "HM",
            "I",
            f'turnDirection="R" magneticCourse="{back:.1f}" time="1" altitudeDescriptor="+" altitude1="{MISSED}.0F"',
        ),
        "\t\t\t</MissedApproachLegs>\n\t\t</Approach>\n",
    ]
    return "".join(o)


BQ = (
    53.587666,
    -113.294432,
)  # Namao's outer beacon, 242 kHz, as in airport-cyed: keep the two the same


def ndb_c():
    """Circling NDB approach from BQ, with a procedure turn there."""
    east, north = (c.LON0 - BQ[1]) * c.KX, (c.LAT0 - BQ[0]) * c.KY
    x, y = c.RWY_C
    true = math.degrees(math.atan2(east + x, north + y)) % 360
    nm = math.hypot(east + x, north + y) / 1852.0
    crs, back = (true - MAGVAR) % 360, (true + 180 - MAGVAR) % 360
    la, lo = c.latlon(x, y)
    bq = 'fixType="NDB" fixRegion="CY" fixIdent="BQ"'
    rec = 'recommendedType="NDB" recommendedRegion="CY" recommendedIdent="BQ"'
    alt = 'altitudeDescriptor="{}" altitude1="{}.0F"'.format
    return (
        f"\t\t<!-- Fictional NDB-C, circling to either runway, from Namao's BQ: BQ at {MISSED}, procedure turn left within 10 NM, inbound\n"
        f"\t\t     {crs:.0f} magnetic, BQ again at 3500, {nm:.1f} NM to the field, circling MDA {MDA}.  Missed: climb to {MISSED}, left turn to BQ,\n"
        "\t\t     and hold.  Approach heading is true, as in the SDK's sample. -->\n"
        f'\t\t<Waypoint lat="{la:.6f}" lon="{lo:.6f}" waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" waypointIdent="TWCMN" waypointRegion="CY"/>\n'
        f'\t\t<Approach type="NDB" designator="NONE" suffix="C" gpsOverlay="FALSE" {bq} altitude="3500.0F" heading="{true:.1f}" '
        f'missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        f'\t\t\t\t<Leg type="IF" {bq} {alt("+", 3500)} isIF="TRUE" isFAF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="CF" fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="TWCMN" flyOver="TRUE" {rec} theta="{crs:.1f}" '
        f'rho="{nm:.1f}N" magneticCourse="{crs:.1f}" distance="{nm:.1f}N" {alt("A", MDA)} isMAP="TRUE"/>\n'
        "\t\t\t</ApproachLegs>\n\t\t\t<MissedApproachLegs>\n"
        f'\t\t\t\t<Leg type="CA" turnDirection="L" magneticCourse="{crs:.1f}" {alt("+", MISSED)}/>\n'
        f'\t\t\t\t<Leg type="DF" {bq} flyOver="FALSE" turnDirection="L" {alt("+", MISSED)}/>\n'
        f'\t\t\t\t<Leg type="HM" {bq} turnDirection="L" {rec} magneticCourse="{crs:.1f}" time="1" {alt("+", MISSED)}/>\n'
        "\t\t\t</MissedApproachLegs>\n"
        f'\t\t\t<Transition transitionType="FULL" {bq} altitude="{MISSED}.0F" name="BQ">\n\t\t\t\t<TransitionLegs>\n'
        f'\t\t\t\t\t<Leg type="PI" {bq} turnDirection="L" {rec} theta="{back:.1f}" rho="0.1N" magneticCourse="{(back + 45) % 360:.1f}" '
        f'distance="10.0N" {alt("+", MISSED)}/>\n'
        f'\t\t\t\t\t<Leg type="CF" {bq} flyOver="FALSE" {rec} theta="{back:.1f}" rho="0.1N" magneticCourse="{crs:.1f}" '
        f'distance="3.0N" {alt("+", 3500)}/>\n'
        "\t\t\t\t</TransitionLegs>\n\t\t\t</Transition>\n\t\t</Approach>\n"
    )


DELETE = (
    'ApronLights="TRUE" Aprons="TRUE" Frequencies="TRUE" Helipads="TRUE" Runways="TRUE" Starts="TRUE" Taxiways="TRUE" '
    'VectorPlacement="TRUE" BoundaryFences="TRUE" Jetways="TRUE" ControlTowers="TRUE" Departures="TRUE" Arrivals="TRUE" '
    'PaintedElements="TRUE" LightSupports="TRUE" TaxiwaySigns="TRUE" ILSs="TRUE" TerminalWaypoints="TRUE" '
    'TerminalNDBs="TRUE" ProjectedMeshes="FALSE" GLSs="FALSE"'
)


def main():
    cones()
    points, edges, spots, routes, lane = network()
    out = [
        '<?xml version="1.0"?>\n<FSData version="9.0">\n',
        "\t<!-- Generated by airport-cee6/tools/gen_cee6.py: edit that, not this file. -->\n",
        polygon(
            "CEE6 runway and climb-outs: no trees, buildings or power lines",
            clear_zone(),
            {**BUILDINGS, "ExclusionFlags": 6, **trees(5)},
        ),
    ]
    out.append(
        polygon("CEE6 taxi lane", ribbon([points[n] for n in SPINE], 8), trees(2))
    )
    out.append(
        polygon(
            "CEE6 airpark lane",
            ribbon([points[lane[0]], points[lane[-1]]], 8),
            trees(2),
        )
    )
    for title, way in routes:
        out.append(polygon(f"CEE6 taxi route, {title}", ribbon(way, 7), trees(2)))
    out.append(scenery("corner cones, 06 end", "cee6_cones", c.rwy(-HALF), c.RWY_HDG))
    out.append(
        scenery("corner cones, 24 end", "cee6_cones", c.rwy(HALF), c.RWY_HDG + 180)
    )
    for key, title, s in gb.sites():
        out.append(scenery(f"{key}: {title}", f"cee6_{key}", (s.x, s.y)))
        for k, r in enumerate(s.rects):
            out.append(
                polygon(
                    f"CEE6 {key} block {k + 1}",
                    gb.outline(r, 2.0),
                    {**BUILDINGS, "ExcludeTIN": 1, **trees(1)},
                )
            )
    la, lo = c.latlon(*c.rwy(150, 38))
    out.append(
        "\t<!-- windsock, south side by the taxi lane (position assumed) -->\n"
        f'\t<SceneryObject lat="{la:.8f}" lon="{lo:.8f}" alt="0.00000000000000" pitch="0.000000" bank="0.000000" '
        'heading="0.000000" imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" snapToNormal="FALSE">\n'
        '\t\t<Windsock poleHeight="4.572000" sockLength="2.743200" lighted="FALSE" containerTitle="Windsock"/>\n'
        "\t</SceneryObject>\n"
    )
    la, lo = c.latlon(*c.RWY_C)
    out.append(
        '\t<Airport displayName="Airport (CEE6)" groupIndex="1" groupID="1" groupGenerated="FALSE" region="North America" '
        'country="Canada" state="Alberta" city="Sherwood Park" name="Twin Island Airpark" ident="CEE6" '
        f'lat="{la:.14f}" lon="{lo:.14f}" alt="{c.ALT:.6f}" magvar="{-MAGVAR:.6f}" trafficScalar="1.000000" '
        'airportTestRadius="2000.000000" applyFlatten="FALSE" isOnTIN="FALSE" tinColorCorrection="TRUE">\n'
        "\t\t<AirportArchetype/>\n"
        '\t\t<Group displayName="Taxi Pts" parentGroupID="1" groupIndex="2" groupID="2" groupGenerated="FALSE"/>\n'
        '\t\t<Group displayName="Taxi Paths" parentGroupID="1" groupIndex="1" groupID="3" groupGenerated="FALSE"/>\n'
        '\t\t<Group displayName="Parking" parentGroupID="1" groupID="4" groupGenerated="FALSE"/>\n'
    )
    out.append(taxi_xml(points, edges, spots) + runway_xml())
    out.append(
        "\t\t<Aprons/>\n\t\t<PaintedElements/>\n\t\t<ApronEdgeLights/>\n"
        '\t\t<Com frequency="123.350000" type="CTAF" name="TWIN ISLAND"/>\n'
    )
    out.append(approach("A", "W", 1) + approach("B", "E", -1) + ndb_c())
    gone = " ".join("deleteAll" + a for a in DELETE.split())
    out.append(
        f'\t\t<DeleteAirport deleteAllApproaches="TRUE" {gone}/>\n\t</Airport>\n'
        "\t<!-- BQ, for NDB-C: also in airport-cyed, but the sim takes an airport from one package only, so this one has to have both. -->\n"
        f'\t<Ndb lat="{BQ[0]}" lon="{BQ[1]}" alt="2150F" type="MH" frequency="242.0" range="25N" magvar="-13.660000" region="CY" ident="BQ" '
        'name="NAMAO OUTER"/>\n</FSData>\n'
    )
    c.XML.parent.mkdir(parents=True, exist_ok=True)
    c.XML.write_text("".join(out), encoding="utf-8", newline="\n")
    print(len(points), "taxi points,", len(edges), "paths,", len(spots), "parking")


if __name__ == "__main__":
    main()
