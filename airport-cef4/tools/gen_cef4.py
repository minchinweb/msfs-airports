"""Generate CEF4.xml: today's paved 12/30 on top of the wartime triangle in worn asphalt, its hangar,
the C1 beacon and an NDB approach.

    py -3.15 -I airport-cef4/tools/gen_cef4.py      (needs shapely)
CEF4.xml is rewritten from scratch, so change this file, not the XML.  Do not save the project from the Scenery Editor: it
drops the Waypoint and Approach elements (seen on H28).  Coordinates are metres east and north of the sim's CEF4 marker.
What is documented and what is invented is listed in docs/cef4/STATUS.md.
"""

import json
import math
from pathlib import Path
import sys
import uuid

from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_buildings as gb  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
XML = ROOT / "airport-cef4/PackageSources/Scenery/airport-cef4/CEF4.xml"
STOCK = json.loads(
    (ROOT / "docs/cef4/reference/stock-msfs24.json").read_text(encoding="utf-8")
)["airports"]["CEF4"]
LAT0, LON0, KY, KX = 51.263889, -113.934448, 111253.3, 69798.7
ALT = 1112.6  # metres; the sim's, 3650 ft
MAGVAR = 13.12  # degrees east (the sim's); the XML wants east negative
NM = 1852.0
GRASS = "{0E12195B-4A50-42D1-B8C8-177B270F3AAB}"  # stock runway grass, as on H28
# Stock Asphalt_Dark_Cracked (named in ADE's materialsLib.dat; the 2024 SDK's KALO sample uses it).  The lighter
# Asphalt_White_Cracked, {AD658994-EB66-49E1-9005-05B9997A0262}, is from 2020 and not confirmed in 2024.
WORN = "{AE14A34B-FB53-44E1-B70F-96F01E163686}"
PAVED = "{2E0DE83F-B79A-4435-905C-DCBBEAC55C59}"  # runway surface, as on CYXD
# Stock Groud_sand (sic), a plain tan: the best of eight compared in the sim (docs/cef4/STATUS.md)
YARD_SURFACE = "{A0C3B9DB-93F1-474A-B51F-9A61A41ACD40}"
TAXI = "{B008C78F-E00D-4776-9AFB-3842E7C0D02F}"  # stock Taxi_Asphalt: the sim has these taxiways as asphalt


def latlon(p):
    return LAT0 + p[1] / KY, LON0 + p[0] / KX


def local(lat, lon):
    return (lon - LON0) * KX, (lat - LAT0) * KY


def at(p, fmt=".8f"):
    la, lo = latlon(p)
    return f'lat="{la:{fmt}}" lon="{lo:{fmt}}"'


def bearing(a, b):
    return math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])) % 360


def mag(t):
    return (t - MAGVAR) % 360


def out(p, course, dist):
    a = math.radians(course)
    return p[0] + dist * math.sin(a), p[1] + dist * math.cos(a)


class Runway:
    def __init__(self, number, a, b, width, length=None):
        """a, b: the primary and secondary ends.  A given length is centred between them."""
        self.number, self.width, self.hdg = number, width, bearing(a, b)
        self.c = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        self.length = length or math.dist(a, b)

    def at(self, d, r=0.0):
        """d metres from the primary end, r metres right of the centreline."""
        return out(out(self.c, self.hdg, d - self.length / 2), self.hdg + 90, r)

    def along(self, p):
        a = math.radians(self.hdg)
        return (
            (p[0] - self.c[0]) * math.sin(a)
            + (p[1] - self.c[1]) * math.cos(a)
            + self.length / 2
        )

    def box(self, more=0.0, side=0.0):
        w = self.width / 2 + side
        d0, d1 = -more, self.length + more
        return [self.at(d0, -w), self.at(d1, -w), self.at(d1, w), self.at(d0, w)]


def meet(p, h1, q, h2):
    """Where the line through p on heading h1 crosses the line through q on heading h2."""
    ux, uy = math.sin(math.radians(h1)), math.cos(math.radians(h1))
    vx, vy = math.sin(math.radians(h2)), math.cos(math.radians(h2))
    t = ((q[0] - p[0]) * vy - (q[1] - p[1]) * vx) / (ux * vy - uy * vx)
    return p[0] + t * ux, p[1] + t * uy


# --- runways ------------------------------------------------------------------------------------------------------------
R = STOCK["runways"][0]
R12 = Runway(
    12,
    local(R["primary_laty"], R["primary_lonx"]),
    local(R["secondary_laty"], R["secondary_lonx"]),
    R["width"] * 0.3048,
    R["length"] * 0.3048,
)
# The old centrelines, measured on the aerial (docs/cef4/esri/field.png): a point and a true heading each.
L10 = (11.7, 220.9), 120.46
L04 = (47.0, -178.5), 60.73
L16 = (-412.5, 0.0), 180.0
NW, SW, EAST = meet(*L10, *L16), meet(*L04, *L16), meet(*L10, *L04)
OLD_LEN, OLD_WID = 2975 * 0.3048, 100 * 0.3048  # about 1942 (Pilot's Handbook)
R10 = Runway(10, NW, EAST, OLD_WID, OLD_LEN)
R04 = Runway(4, SW, EAST, OLD_WID, OLD_LEN)
R16 = Runway(16, NW, SW, OLD_WID, OLD_LEN)
OLD = (R04, R10, R16)

# --- the wartime buildings ---
# Paving over today's factory, which stands where the hangar doors opened: metres in the hangar's frame (gen_buildings.py)
# The present factory, storage and RV yard, east of the road (Esri clip `buildings`): most of the wartime camp stood here.
YARD = [(-44, 742), (195, 742), (195, 391), (-44, 391)]
# The sim's ground there has lumps up to 3 m high where trailers and piles stand.  Its own heights every 15 m from west to east,
# measured in the sim on a 15 m grid 2026-12-27: median of the 24 from north to south, so without the lumps
YARD_GROUND = (
    1111.7,
    1111.63,
    1111.53,
    1111.43,
    1111.43,
    1111.47,
    1111.47,
    1111.43,
    1111.5,
    1111.7,
    1111.97,
    1112.23,
    1112.4,
    1112.53,
    1112.5,
    1112.5,
)
DOOR_APRON = gb.gb.outline(gb.sites()[0][1], (-21.0, 34.0, 19.0, 76.0))

# --- beacon and approach ------------------------------------------------------------------------------------------------
# Scaled off the 1978 On Track chart (docs/cef4/reference), whose corners fall within 15 m of ours.  C1 is 17 m south of its
# symbol, off a modern road; the coordinates it had in airport-canada-historic-navaids were 500 m south-west of the symbol.
C1 = gb.C1
BEACON = -238.0, 568.0  # rotating beacon (the star)
SOCK = -109.0, -16.0  # windsock (the narrow tapered symbol)
THR30 = R12.at(R12.length)
JOIN = out(
    THR30, R12.hdg, 1.0 * NM
)  # the final course crosses 30's extended centreline here
FINAL = bearing(JOIN, C1)
FAF = out(C1, FINAL + 180, 5.0 * NM)
FAF_ALT, PT_ALT, MDA, MISSED = 5000, 5500, 4140, 5500
CIRCLE, RNAV_FAF, VOR_ALT = 4200, 5200, 6000
YYC, YYC_VAR = (
    local(51.115253, -113.882034),
    20.0,
)  # Calgary VORTAC, 116.7, and its declination, as in the sim (Little Navmap)
CIRCLING = ("A", L16[1]), ("B", L04[1] + 180)  # in line with the old runways 16 and 22


# --- taxi network -------------------------------------------------------------------------------------------------------
LANE_HDG, LANE_SHIFT, LANE_WID = 81.3, 4.0, 15.0


def on_grass(p):
    """The ten stands of the flying club's row, south of its lane."""
    return p["laty"] > 51.265


def network():
    """The sim's own taxiways and stands, plus undrawn runway and corner links so that the old runways are reachable."""
    pts, edges, stands = {}, [], []
    kind = {"N": "NORMAL", "HSND": "HOLD_SHORT_NO_DRAW"}

    def add(name, xy, k="NORMAL"):
        pts.setdefault(name, (xy, k))
        return name

    def key(lon, lat, t):
        return add(f"{lat:.6f},{lon:.6f}", local(lat, lon), kind[t])

    park = {
        (round(p["laty"], 5), round(p["lonx"], 5)): i
        for i, p in enumerate(STOCK["parking"])
    }
    for p in STOCK["parking"]:
        stands.append([p, None])
    for e in STOCK["taxi_paths"]:
        a = key(e["start_lonx"], e["start_laty"], e["start_type"])
        w = e["width"] * 0.3048
        if e["type"] == "P":
            stands[park[round(e["end_laty"], 5), round(e["end_lonx"], 5)]][1] = a, w
        else:
            edges.append(
                ("TAXI", a, key(e["end_lonx"], e["end_laty"], e["end_type"]), w, None)
            )
    assert all(s[1] for s in stands)
    # The flying club's row is on the lawn.  The sim's lane is 25 m wide and too close, which paves the row over; on the aerial
    # its edge passes about 8 m north of the parked aircraft, most of which face it.
    lane = set()
    for s in stands:
        s.append(on_grass(s[0]))
        if s[2]:
            lane.add(s[1][0])
            s[0] = {**s[0], "heading": (s[0]["heading"] + 180) % 360}
    for n in lane:
        pts[n] = out(pts[n][0], LANE_HDG - 90, LANE_SHIFT), pts[n][1]
    edges = [(t, a, b, LANE_WID if {a, b} & lane else w, x) for t, a, b, w, x in edges]
    ends = {}
    for rw in OLD:
        ends[rw] = add(f"r{rw.number:02d}", rw.at(12)), add(
            f"r{rw.number + 18}", rw.at(rw.length - 12)
        )
    x = add("x", meet(R12.c, R12.hdg, R04.c, R04.hdg))
    used = {n for e in edges for n in e[1:3]}
    joins = [n for n in used if off(R12, pts[n][0]) < 3]  # stock taxiways on 12/30
    spine = [add("r12", R12.at(12)), *joins, x, add("r30", R12.at(R12.length - 12))]
    chains = [
        (R12, spine),
        (R04, [ends[R04][0], x, ends[R04][1]]),
        (R10, list(ends[R10])),
        (R16, list(ends[R16])),
    ]
    for rw, names in chains:
        names.sort(key=lambda n: rw.along(pts[n][0]))
        for a, b in zip(names, names[1:]):
            edges.append(("RUNWAY", a, b, rw.width, rw.number))
    hold = min(
        (n for n in pts if pts[n][1] != "NORMAL"),
        key=lambda n: math.dist(pts[n][0], NW),
    )
    for a, b in (
        (ends[R10][0], hold),
        (ends[R16][0], hold),
        (ends[R16][1], ends[R04][0]),
        (ends[R10][1], ends[R04][1]),
    ):
        edges.append(("TAXI", a, b, 10.0, "link"))
    return pts, edges, stands


def off(rw, p):
    """Metres from the centreline, or infinity beyond the ends."""
    d = rw.along(p)
    return math.dist(p, rw.at(d)) if 0 <= d <= rw.length else math.inf


def taxi_xml(pts, edges, stands):
    ids = {n: i for i, n in enumerate(pts)}
    o = [
        f'\t\t<TaxiwayPoint displayName="{n if n[0] in "rx" else "taxi " + str(i)}" parentGroupID="2" groupIndex="{i}" index="{i}" '
        f'type="{pts[n][1]}" orientation="FORWARD" {at(pts[n][0], ".14f")}/>\n'
        for n, i in ids.items()
    ]
    for i, (p, _, grass) in enumerate(stands):
        t = "FUEL" if p["type"] == "FUEL" else "RAMP_GA_SMALL"
        o.append(
            f'\t\t<TaxiwayParking parentGroupID="4" groupIndex="{i}" index="{len(ids) + i}" type="{t}" '
            f'lat="{p["laty"]:.14f}" lon="{p["lonx"]:.14f}" heading="{p["heading"]:.6f}" radius="{p["radius"] * 0.3048:.6f}" '
            f'name="PARKING" number="{i + 1}" suffix="NONE" numberMarking="FALSE" has3DMesh="TRUE" '
            f'drawDirt="{"FALSE" if grass else "TRUE"}" '
            'passengerAccessType="RAMP" numberBiasX="0.000000" numberBiasZ="0.000000" numberHeading="0.000000"/>\n'
        )
    o.append('\t\t<TaxiName index="0" name=""/>\n')
    paths = [(t, ids[a], ids[b], w, x) for t, a, b, w, x in edges]
    paths += [
        ("PARKING", ids[a], len(ids) + i, w, "link" if grass else None)
        for i, (_, (a, w), grass) in enumerate(stands)
    ]
    for g, (t, a, b, w, x) in enumerate(paths):
        surface = GRASS if x == "link" else WORN if t == "RUNWAY" and x != 12 else TAXI
        draw = "FALSE" if t == "RUNWAY" or x == "link" else "TRUE"
        what = f'number="{x:02d}" designator="NONE"' if t == "RUNWAY" else 'name="0"'
        o.append(
            f'\t\t<TaxiwayPath parentGroupID="3" groupIndex="{g}" type="{t}" surface="{surface}" '
            f'centerLine="FALSE" start="{a}" end="{b}" width="{w:.6f}" weightLimit="0" {what} drawSurface="{draw}" '
            f'drawDetail="{draw}" groundMerging="TRUE" excludeVegetationAround="TRUE" excludeVegetationInside="TRUE"/>\n'
        )
    return "".join(o)


CIRCUIT = (
    4200 - 3650
) * 0.3048  # On Track, 1978: circuit height 4,200 ft above sea level or below


def runway_xml(rw, group):
    """The old runways are transparent: every runway draws at the same priority, so their asphalt is aprons underneath."""
    main = rw is R12
    marks = (
        "edges threshold alternateThreshold fixedDistance alternateFixedDistance touchdown alternateTouchdown dashes "
        "ident leadingZeroIdent precision alternatePrecision edgePavement singleEnd primaryClosed secondaryClosed "
        "primaryStol secondaryStol noThresholdEndArrows"
    )
    on = {"dashes", "ident", "threshold"} if main else set()
    # right-hand circuits on 30 (Canada Flight Supplement) and on 22, 28 and 34 (On Track, 1978): all the secondary ends
    o = (
        f'\t\t<Runway parentGroupID="1" groupIndex="{group}" {at(rw.c, ".14f")} alt="{ALT:.6f}" heading="{rw.hdg:.6f}" '
        f'length="{rw.length:.6f}" width="{rw.width:.6f}" patternAltitude="{304.8 if main else CIRCUIT:.6f}" surface="{PAVED if main else WORN}" '
        f'transparent="{"FALSE" if main else "TRUE"}" number="{rw.number:02d}" designator="NONE" primaryLanding="TRUE" '
        'primaryTakeoff="TRUE" primaryPattern="LEFT" secondaryLanding="TRUE" secondaryTakeoff="TRUE" '
        'secondaryPattern="RIGHT" primaryMarkingBias="0.000000" secondaryMarkingBias="0.000000" '
        'groundMerging="TRUE" excludeVegetationAround="TRUE" excludeBuildingAround="TRUE">\n\t\t\t<Markings '
        + " ".join(f'{m}="{"TRUE" if m in on else "FALSE"}"' for m in marks.split())
        + f'/>\n\t\t\t<Lights center="NONE" edge="{"HIGH" if main else "LOW"}"/>\n'
    )
    # Green and red end bars and strobes on 12/30 only: at night three more sets crowd the field.  On Track (1978) lists
    # low-intensity runway lights, identifier strobes and VASIS on 10; the strobes are left out, the rest is here.
    ends = "TRUE" if main else "FALSE"
    for e in ("PRIMARY", "SECONDARY"):
        o += f'\t\t\t<ApproachLights end="{e}" system="NONE" strobes="0" endLights="{ends}" touchdown="FALSE" reil="{ends}"/>\n'
    if rw is R10:
        o += (
            f'\t\t\t<Vasi end="PRIMARY" side="LEFT" type="VASI21" biasX="{rw.width / 2 + 15:.6f}" '
            f'biasZ="{rw.length / 2 - 150:.6f}" spacing="75.000000" pitch="3.000000"/>\n'
        )
    for e, d, h in (("PRIMARY", 30, 0), ("SECONDARY", rw.length - 30, 180)):
        o += (
            f'\t\t\t<RunwayStart end="{e}" {at(rw.at(d), ".14f")} alt="{ALT:.6f}" '
            f'heading="{(rw.hdg + h) % 360:.6f}"/>\n'
        )
    return o + "\t\t</Runway>\n"


# Ground under each runway: (metres from the primary end, height).  12/30 is NRCan's 2020 LiDAR (docs/cef4/fetch_lidar.py)
# smoothed; the old runways follow it without today's ditches, roads and mounds, and meet 12/30 at its height.
GROUND = {
    12: ((-60, 1113.45), (0, 1113.42), (300, 1113.27), (600, 1113.05), (900, 1112.68), (1200, 1112.31), (1517, 1111.93), (1577, 1111.85)),
    10: ((-40, 1113.1), (60, 1113.1), (180, 1112.7), (350, 1112.6), (780, 1112.6), (907, 1112.75), (947, 1112.8)),
    4: ((-40, 1112.2), (0, 1112.15), (200, 1112.0), (440, 1112.2), (570, 1112.6), (630, 1112.64), (780, 1112.72), (907, 1112.85), (947, 1112.95)),
    16: ((-40, 1113.2), (34, 1113.3), (100, 1113.05), (220, 1112.45), (450, 1112.3), (650, 1111.95), (907, 1112.1), (947, 1112.15)),
}  # fmt: skip


def ground_xml(rw):
    """Ground strip under a runway: the sim's own terrain rolls by up to 0.46 m over 150 m there."""
    knots = GROUND[rw.number]
    start, total = knots[0][0], knots[-1][0] - knots[0][0]
    (la1, lo1), (la2, lo2) = latlon(rw.at(start)), latlon(rw.at(knots[-1][0]))
    return (
        f'\t<Rectangle displayName="CEF4 {rw.number:02d} ground" groupIndex="2" width="{rw.width + 12:.6f}" '
        f'falloff="40.000000" priority="{12 if rw is R12 else 11}" surface="{{47D48287-3ADE-4FC5-8BEC-B6B36901E612}}" '
        f'forceElevation="TRUE" latitude="{la1:.8f}" longitude="{lo1:.8f}" altitude="{knots[0][1]:.3f}" '
        f'latitude2="{la2:.8f}" longitude2="{lo2:.8f}" altitude2="{knots[-1][1]:.3f}">\n'
        + "".join(
            f'\t\t<RunwayDeformation alt="{h:.3f}" altType="GEOID" ratio="{(d - start) / total:.6f}"/>\n'
            for d, h in knots
        )
        + "\t</Rectangle>\n"
    )


UNDER, SOFT = (
    2.5,
    1.5,
)  # m: overlap under the paving, fade at the edge of the old asphalt


def unlit_xml():
    """Boxes that remove the old runways' lights: where they cross 12/30 (inside its own edge lights), and at each old end.

    The sim draws the green and red bars at the ends of any runway with edge lights, even with endLights="FALSE".
    """
    boxes, strip = [], Polygon(R12.box())
    crossed = unary_union(
        [strip.intersection(Polygon(rw.box(more=3, side=3))) for rw in OLD]
    )
    for g in crossed.geoms:
        d = [R12.along(p) for p in g.exterior.coords]
        a, b = min(d) - 2, max(d) + 2
        boxes.append(("12/30", R12, (a + b) / 2, R12.width - 2, b - a))
    for rw in OLD:
        for n, d in ((rw.number, -3), (rw.number + 18, rw.length + 3)):
            boxes.append((f"the end of {n:02d}", rw, d, rw.width + 10, 10))
    o = ""
    for k, (name, rw, d, width, length) in enumerate(boxes):
        la, lo = latlon(rw.at(d))
        o += (
            f'\t\t<LightSupport displayName="No lights on {name} {k + 1}" parentGroupID="1" groupIndex="{20 + k}" latitude="{la:.14f}" '
            f'longitude="{lo:.14f}" altitude="{ALT:.6f}" altitude2="{ALT:.6f}" heading="{rw.hdg:.6f}" '
            f'width="{width:.6f}" length="{length:.6f}" excludeLights="TRUE" excludeLightObjects="FALSE"/>\n'
        )
    return o


def pavement(pts, edges, stands):
    """Drawn paving, inside its edge, so that the old asphalt and its soft edge run under it."""
    s = [Polygon(R12.box(side=-UNDER))]
    for t, a, b, w, x in edges:
        if t == "TAXI" and x is None:
            s.append(LineString([pts[a][0], pts[b][0]]).buffer(w / 2 - UNDER))
    return unary_union(s)


def worn(paved):
    """The triangle in one, less what the paving covers, so that no two pieces overlap; and the ground at the hangar doors."""
    ring = unary_union([Polygon(rw.box()) for rw in OLD]).difference(paved)
    pieces = [
        ("old runways", p.simplify(0.05))
        for p in getattr(ring, "geoms", [ring])
        if p.area > 5
    ]
    pieces.append(("hangar apron", Polygon(DOOR_APRON).difference(paved)))
    assert all(p.geom_type == "Polygon" and not p.interiors for _, p in pieces)
    return pieces


def apron_xml(pieces):
    o = ["\t\t<Aprons>\n"]
    for k, (title, p) in enumerate(pieces):
        o.append(
            f'\t\t\t<!-- {title} -->\n\t\t\t<Apron parentGroupID="5" groupIndex="{k}" '
            f'surface="{WORN}" drawSurface="TRUE" drawDetail="TRUE" localUV="FALSE" stretchUV="FALSE" flipUV="FALSE" priority="1" '
            f'tiling="25.000000" heading="0.000000" falloff="{SOFT:.6f}" opacity="255" groundMerging="TRUE" '
            'excludeVegetationAround="TRUE" excludeVegetationInside="TRUE" isRectangle="FALSE">\n'
        )
        o += [f"\t\t\t\t<Vertex {at(q)}/>\n" for q in list(p.exterior.coords)[:-1]]
        o.append("\t\t\t</Apron>\n")
    return "".join(o) + "\t\t</Aprons>\n"


def strip_xml(rw):
    """No trees or buildings on an old runway, or within 200 m of its ends."""
    return clear_xml(
        f"CEF4 {rw.number:02d}/{rw.number + 18} clear", rw.box(more=200, side=10)
    )


def clear_xml(title, pts, surface=None):
    """No trees or generated buildings inside `pts`; with `surface`, that ground material over the aerial picture too."""
    guid = "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, title)).upper() + "}"
    a = (
        ("UniqueGUID", "359C73E8-06BE-4FB2-ABCB-EC942F7761D0", "GUID", guid),
        (
            "ExcludeDetectedBuildings",
            "5C1A2387-1F07-47DF-A569-962CF6258E55",
            "UINT8",
            1,
        ),
        ("ExcludeOSMBuildings", "F3C2635D-9F2F-458F-8663-90B3837BED09", "UINT8", 1),
        ("ExcludeMSBuildings", "F78A3074-8AD5-4B8B-92C4-C1C948BB7AA5", "UINT8", 1),
        ("VegetationScale", "6A043F59-E6F2-4117-A2E4-D510E7317C29", "UINT32", 0),
        ("VegetationDensity", "41EFF715-C392-4B31-A457-50A504353A90", "UINT32", 0),
        (
            "VegetationFalloff",
            "E82ABE17-FB4C-4F67-A28C-ED41969AEAD6",
            "FLOAT32",
            "5.000000",
        ),
    )
    if surface:
        a += (
            (
                "ExcludeSecondaryHeightmap",
                "10AC14E9-4656-4480-AA8C-3563EE6D127F",
                "UINT8",
                1,
            ),
            ("MaterialGUID", "CD28EFD0-D3F0-43B6-9F88-4E4707344A04", "GUID", surface),
            (
                "MaterialTiling",
                "58D2D4FF-1657-4AB0-BDB2-09B2D8A77688",
                "FLOAT32",
                "12.000000",
            ),
            (
                "MaterialFalloff",
                "C17EBBDE-627D-4585-94F0-7C329CD69C4E",
                "FLOAT32",
                "4.000000",
            ),
            ("MaterialOpacity", "591218A9-7B17-40CC-B38C-57A201A20C1D", "UINT8", 255),
        )
    return (
        f'\t<Polygon version="0.5.0" displayName="{title}" groupIndex="2" altitude="{ALT:.4f}">\n'
        + "".join(
            f'\t\t<Attribute name="{n}" guid="{{{g}}}" type="{t}" value="{v}"/>\n'
            for n, g, t, v in a
        )
        + "".join(f"\t\t<Vertex {at(p)}/>\n" for p in pts)
        + "\t</Polygon>\n"
    )


def yard_ground_xml():
    """The yard's ground levelled from north to south, on a west-to-east height profile."""
    es, ns = [e for e, _ in YARD], [n for _, n in YARD]
    mid, last = (min(ns) + max(ns)) / 2, len(YARD_GROUND) - 1
    (la1, lo1), (la2, lo2) = (LAT0 + mid / KY, LON0 + min(es) / KX), (
        LAT0 + mid / KY,
        LON0 + max(es) / KX,
    )
    return (
        f'\t<Rectangle displayName="CEF4 yard ground" groupIndex="2" width="{max(ns) - min(ns):.6f}" falloff="15.000000" priority="-1" '
        # the "flatten" ground class of the SDK's LFPG sample: without it a rectangle leaves the ground alone
        'surface="{47D48287-3ADE-4FC5-8BEC-B6B36901E612}" forceElevation="TRUE" '
        f'latitude="{la1:.8f}" longitude="{lo1:.8f}" altitude="{YARD_GROUND[0]:.3f}" '
        f'latitude2="{la2:.8f}" longitude2="{lo2:.8f}" altitude2="{YARD_GROUND[-1]:.3f}">\n'
        + "".join(
            f'\t\t<RunwayDeformation alt="{h:.3f}" altType="GEOID" ratio="{k / last:.6f}"/>\n'
            for k, h in enumerate(YARD_GROUND)
        )
        + "\t</Rectangle>\n"
    )


def buildings_xml():
    """The hangar with its tower, and the hut; the sim's own versions, and the later factory at the doors, are cleared."""
    o = clear_xml("CEF4 hangar ground clear", DOOR_APRON)
    # sand over the present yard, whose trailers, lumber and roofs show in the aerial picture
    o += clear_xml("CEF4 yard sand", YARD, YARD_SURFACE)
    o += yard_ground_xml()
    # the sim grows a tree through the beacon mast
    e, n = BEACON
    o += clear_xml(
        "CEF4 beacon clear",
        [(e - 15, n - 15), (e + 15, n - 15), (e + 15, n + 15), (e - 15, n + 15)],
    )
    for name, b in gb.sites():
        for k, r in enumerate(b.rects):
            o += clear_xml(f"CEF4 {name} block {k + 1}", gb.gb.outline(b, r, 3.0))
        o += (
            f'\t<!-- {b.title} -->\n\t<SceneryObject {at((b.x, b.y), ".14f")} alt="0.00000000000000" pitch="0.000000" '
            f'bank="0.000000" heading="{b.hdg:.6f}" imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" '
            f'snapToNormal="FALSE">\n\t\t<LibraryObject name="{gb.c.guid(name)}" scale="1.000000"/>\n\t</SceneryObject>\n'
        )
    return o


def tiedowns_xml(stands):
    o = ""
    for p, _, grass in stands:
        if grass:
            o += (
                f'\t<!-- tie-down -->\n\t<SceneryObject {at(local(p["laty"], p["lonx"]), ".14f")} alt="0.00000000000000" pitch="0.000000" '
                f'bank="0.000000" heading="{p["heading"]:.6f}" imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" '
                f'snapToNormal="TRUE">\n\t\t<LibraryObject name="{gb.c.guid("cef4_tiedown")}" scale="1.000000"/>\n\t</SceneryObject>\n'
            )
    return o


def field_xml():
    """The windsock and rotating beacon of the 1978 chart."""
    o = ""
    for title, xy, body in (
        (
            "windsock (1978 chart)",
            SOCK,
            '<Windsock poleHeight="6.000000" sockLength="3.600000" lighted="TRUE" containerTitle="Windsock"/>',
        ),
        (
            "rotating beacon (1978 chart)",
            BEACON,
            f'<LibraryObject name="{gb.c.guid("cef4_beacon")}" scale="1.000000"/>',
        ),
    ):
        o += (
            f'\t<!-- {title} -->\n\t<SceneryObject {at(xy, ".14f")} alt="0.00000000000000" pitch="0.000000" bank="0.000000" '
            'heading="0.000000" imageComplexity="VERY_SPARSE" altitudeIsAgl="TRUE" snapToGround="TRUE" snapToNormal="FALSE">\n'
            f"\t\t{body}\n\t</SceneryObject>\n"
        )
    return o


def c1_legs(true, faf, faf_at, mda, runway="", suffix="Z", overlay=True):
    """An NDB approach on C1, which stands on the field: out from the beacon, procedure turn, back to it."""
    crs = mag(true)
    back = (crs + 180) % 360
    c1 = 'fixType="NDB" fixRegion="CY" fixIdent="C1"'
    fix = f'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{faf}"'
    rec = 'recommendedType="NDB" recommendedRegion="CY" recommendedIdent="C1"'
    alt = 'altitudeDescriptor="+" altitude1="{}.0F"'.format
    return (
        f'\t\t<Waypoint {at(faf_at, ".6f")} waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" waypointIdent="{faf}" waypointRegion="CY"/>\n'
        f'\t\t<Approach type="NDB" {runway}designator="NONE" suffix="{suffix}" gpsOverlay="{"TRUE" if overlay else "FALSE"}" {fix} '
        f'altitude="{FAF_ALT}.0F" heading="{true % 360:.1f}" missedAltitude="{MISSED}.0F">\n'
        "\t\t\t<ApproachLegs>\n"
        f'\t\t\t\t<Leg type="IF" {fix} {alt(FAF_ALT)} isIF="TRUE" isFAF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="CF" {c1} flyOver="TRUE" {rec} theta="{back:.1f}" rho="0.1N" magneticCourse="{crs:.1f}" distance="5.0N" '
        f'{alt(mda)} isMAP="TRUE"/>\n'
        "\t\t\t</ApproachLegs>\n"
        + missed_xml(crs)
        + f'\t\t\t<Transition transitionType="FULL" {c1} altitude="{PT_ALT}.0F" name="C1">\n\t\t\t\t<TransitionLegs>\n'
        f'\t\t\t\t\t<Leg type="PI" {c1} turnDirection="R" {rec} theta="{back:.1f}" rho="0.1N" '
        f'magneticCourse="{(back - 45) % 360:.1f}" distance="10.0N" {alt(PT_ALT)}/>\n'
        f'\t\t\t\t\t<Leg type="CF" {fix} flyOver="FALSE" {rec} theta="{back:.1f}" rho="5.0N" magneticCourse="{crs:.1f}" '
        f'distance="3.0N" {alt(FAF_ALT)}/>\n'
        "\t\t\t\t</TransitionLegs>\n\t\t\t</Transition>\n\t\t</Approach>\n"
    )


def missed_xml(crs):
    """Climb to 4500, right turn to C1 and hold there on NDB 30's final course: the same for every approach."""
    c1 = 'fixType="NDB" fixRegion="CY" fixIdent="C1"'
    rec = 'recommendedType="NDB" recommendedRegion="CY" recommendedIdent="C1"'
    alt = 'altitudeDescriptor="+" altitude1="{}.0F"'.format
    return (
        "\t\t\t<MissedApproachLegs>\n"
        f'\t\t\t\t<Leg type="CA" turnDirection="R" magneticCourse="{crs:.1f}" {alt(4500)}/>\n'
        f'\t\t\t\t<Leg type="DF" {c1} flyOver="FALSE" turnDirection="R" {alt(MISSED)}/>\n'
        f'\t\t\t\t<Leg type="HM" {c1} turnDirection="R" {rec} magneticCourse="{mag(FINAL):.1f}" time="1" {alt(MISSED)}/>\n'
        "\t\t\t</MissedApproachLegs>\n"
    )


def rnav_xml(rw_end, thr, true):
    """RNAV (GNSS) straight in on a 3 degree path: 10 NM fix, final fix where the path is at RNAV_FAF, runway."""
    crs, f1, f2 = mag(true), f"AR{rw_end}J", f"AR{rw_end}G"
    d = (RNAV_FAF - 50 - ALT / 0.3048) * 0.3048 / math.tan(math.radians(3.0)) / NM
    wp = 'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{}"'.format
    alt = 'altitudeDescriptor="{}" altitude1="{}.0F"'.format
    return (
        "".join(
            f'\t\t<Waypoint {at(out(thr, true + 180, n * NM), ".6f")} waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" '
            f'waypointIdent="{i}" waypointRegion="CY"/>\n'
            for i, n in ((f1, 10.0), (f2, d))
        )
        + f'\t\t<Approach type="RNAV" runway="{rw_end}" designator="NONE" gpsOverlay="FALSE" lnav="TRUE" lpv="TRUE" {wp(f2)} '
        f'altitude="{RNAV_FAF}.0F" heading="{true % 360:.1f}" missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        f'\t\t\t\t<Leg type="IF" {wp(f1)} {alt("+", PT_ALT)} isIAF="TRUE" isIF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="TF" {wp(f2)} magneticCourse="{crs:.1f}" distance="{10 - d:.1f}N" {alt("+", RNAV_FAF)} isFAF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="TF" fixType="RUNWAY" fixRegion="CY" fixIdent="RW{rw_end}" flyOver="FALSE" magneticCourse="{crs:.1f}" '
        f'distance="{d:.1f}N" {alt("A", round(ALT / 0.3048) + 50)} isMAP="TRUE"/>\n'
        "\t\t\t</ApproachLegs>\n" + missed_xml(crs) + "\t\t</Approach>\n"
    )


def vor_xml():
    """VOR/DME-C, circling: the radial from Calgary's VORTAC to the field, with the final fix at 4 DME."""
    true, d = bearing(YYC, (0, 0)), math.dist(YYC, (0, 0)) / NM
    radial = (true - YYC_VAR) % 360
    wp = 'fixType="TERMINAL_WAYPOINT" fixRegion="CY" fixIdent="{}"'.format
    rec = 'recommendedType="VOR" recommendedRegion="CY" recommendedIdent="YYC" theta="{:.1f}" rho="{:.1f}N"'.format
    alt = 'altitudeDescriptor="+" altitude1="{}.0F"'.format
    return (
        f"\t\t<!-- VOR/DME-C, circling, minimum {CIRCLE} ft: YYC (116.7) at {VOR_ALT} ft, radial {radial:.0f} outbound, ARCVF at 4 DME "
        f"({FAF_ALT} ft), ARCVM over the field at {d:.1f} DME. -->\n"
        + "".join(
            f'\t\t<Waypoint {at(out(YYC, true, n * NM), ".6f")} waypointType="UNNAMED" magvar="{-MAGVAR:.6f}" waypointIdent="{i}" '
            'waypointRegion="CY"/>\n'
            for i, n in (("ARCVF", 4.0), ("ARCVM", d))
        )
        + f'\t\t<Approach type="VORDME" designator="NONE" suffix="C" gpsOverlay="FALSE" {wp("ARCVF")} altitude="{FAF_ALT}.0F" '
        f'heading="{true:.1f}" missedAltitude="{MISSED}.0F">\n\t\t\t<ApproachLegs>\n'
        f'\t\t\t\t<Leg type="IF" fixType="VOR" fixRegion="CY" fixIdent="YYC" {alt(VOR_ALT)} isIAF="TRUE" isIF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="TF" {wp("ARCVF")} {rec(radial, 4.0)} magneticCourse="{radial:.1f}" distance="4.0N" {alt(FAF_ALT)} isFAF="TRUE"/>\n'
        f'\t\t\t\t<Leg type="TF" {wp("ARCVM")} flyOver="TRUE" {rec(radial, d)} magneticCourse="{radial:.1f}" distance="{d - 4:.1f}N" '
        f'{alt(CIRCLE)} isMAP="TRUE"/>\n'
        "\t\t\t</ApproachLegs>\n" + missed_xml(mag(true)) + "\t\t</Approach>\n"
    )


def approach_xml():
    o = (
        "\t\t<!-- All approaches here are fictional, not for navigation.  Missed, all: climb to 4500, right turn to C1, "
        f"{MISSED} ft, hold. -->\n"
        f"\t\t<!-- NDB runway 30: C1 at {PT_ALT} ft, outbound, procedure turn within 10 NM, AR30F (5 NM from C1) at {FAF_ALT}, minimum "
        f"{MDA} ft to C1.\n\t\t     The final course meets the extended centreline 1 NM out, {abs(R12.hdg + 180 - FINAL):.1f} degrees off it. -->\n"
        + c1_legs(FINAL, "AR30F", FAF, MDA, 'runway="30" ')
        + f"\t\t<!-- NDB-A and NDB-B, circling, minimum {CIRCLE} ft (the 1978 circuit height): from the north, and from the east. -->\n"
    )
    for suffix, true in CIRCLING:
        o += c1_legs(
            true,
            f"AR{suffix}NF",
            out(C1, true + 180, 5.0 * NM),
            CIRCLE,
            suffix=suffix,
            overlay=False,
        )
    o += vor_xml()
    o += "\t\t<!-- RNAV (GNSS) 12 and 30, LNAV and LPV. -->\n"
    return o + rnav_xml("12", R12.at(0), R12.hdg) + rnav_xml("30", THR30, R12.hdg + 180)


GONE = "Approaches Runways Starts Taxiways".split()
KEPT = (
    "ApronLights Aprons Frequencies Helipads VectorPlacement BoundaryFences Jetways ControlTowers Departures Arrivals "
    "PaintedElements LightSupports TaxiwaySigns ILSs TerminalWaypoints TerminalNDBs ProjectedMeshes GLSs"
).split()


def main():
    pts, edges, stands = network()
    pieces = worn(pavement(pts, edges, stands))
    groups = "".join(
        f'\t\t<Group displayName="{t}" parentGroupID="1" groupIndex="{k}" groupID="{k}" groupGenerated="FALSE"/>\n'
        for t, k in (
            ("Taxi Pts", 2),
            ("Taxi Paths", 3),
            ("Parking", 4),
            ("Worn asphalt", 5),
        )
    )
    kills = " ".join(
        [f'deleteAll{n}="TRUE"' for n in GONE] + [f'deleteAll{n}="FALSE"' for n in KEPT]
    )
    a = STOCK["airport"]
    text = (
        '<?xml version="1.0"?>\n<FSData version="9.0">\n'
        "\t<!-- Generated by airport-cef4/tools/gen_cef4.py: edit that, not this file. -->\n"
        + "".join(map(ground_xml, (R12, *OLD)))
        + "".join(map(strip_xml, OLD))
        + buildings_xml()
        + field_xml()
        + tiedowns_xml(stands)
        + '\t<Airport displayName="Airport (CEF4)" groupIndex="1" groupID="1" groupGenerated="FALSE" region="North America" '
        f'country="Canada" state="Alberta" city="Airdrie" name="Airdrie" ident="CEF4" lat="{a["laty"]:.14f}" lon="{a["lonx"]:.14f}" '
        f'alt="{ALT:.6f}" magvar="{-MAGVAR:.6f}" trafficScalar="1.000000" airportTestRadius="3000.000000" applyFlatten="FALSE" '
        'isOnTIN="FALSE" tinColorCorrection="TRUE">\n\t\t<AirportArchetype/>\n'
        + groups
        + '\t\t<Services>\n\t\t\t<Fuel type="100" availability="YES"/>\n\t\t\t<Fuel type="JETA1" availability="YES"/>\n\t\t</Services>\n'
        + taxi_xml(pts, edges, stands)
        + "".join(
            runway_xml(r, 6 + i)
            for i, r in enumerate(sorted((R12, *OLD), key=lambda r: r.number))
        )
        + apron_xml(pieces)
        + unlit_xml()
        + approach_xml()
        + f"\t\t<DeleteAirport {kills}/>\n\t</Airport>\n"
        "\t<!-- C1 Airdrie, 399 kHz: closed.  Moved here from airport-canada-historic-navaids. -->\n"
        f'\t<Ndb {at(C1, ".6f")} alt="3648F" type="HH" frequency="399.0" range="75N" magvar="{-MAGVAR:.6f}" region="CY" ident="C1" '
        'name="AIRDRIE"/>\n</FSData>\n'
    )
    XML.parent.mkdir(parents=True, exist_ok=True)
    XML.write_text(text, encoding="utf-8", newline="\n")
    for n, p, q in (("10/28", NW, EAST), ("04/22", SW, EAST), ("16/34", NW, SW)):
        print(
            f"{n}: corner to corner {math.dist(p, q):.0f} m, {bearing(p, q):.2f} true"
        )
    print(
        f"final {FINAL:.1f} true, {mag(FINAL):.1f} magnetic; {len(pts)} points, {len(edges)} paths, "
        f"{len(stands)} stands, {len(pieces)} pieces of old asphalt"
    )


if __name__ == "__main__":
    main()
