"""Draw two charts for each airport in this repo, from the same XML the sim builds: a "glance" thumbnail and an aerodrome sheet.

Run from the repo root:  python -I tools/draw_charts.py [CYXD ...] [--no-png]
Writes docs/<airport>/rendered/<IDENT>-glance.svg and <IDENT>-aerodrome.svg, and a PNG of each if Inkscape is on the PATH.

Runways, taxiways, stands, radios and approaches come from the airport's XML.  Buildings are the plan view of the repo's own
models; stock library objects are left out, because their size isn't in the XML.  Where a package leaves something to the
sim's default airport (CEF4's radio, all of CEV7), it is read from Little Navmap's database (tools/sim_airport.py) and the
sheet says so.  North (true) is up.  Not for real-world navigation.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
import math
from pathlib import Path
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sim_airport  # noqa: E402

FT = 0.3048
SURFACES = {
    "8862C0D8": "Turf",
    "0E12195B": "Turf",
    "322DE917": "Turf",
    "AE14A34B": "Worn asphalt",
    "2E0DE83F": "Asphalt",
    "85D02B2B": "Asphalt",
    "B008C78F": "Asphalt",
    "00000000": "Water",
}
SIM_SURFACES = {"A": "Asphalt", "C": "Concrete", "G": "Turf", "W": "Water"}
COM_NAMES = {
    "CLEARANCE": "CLNC DEL",
    "GROUND": "GND",
    "TOWER": "TWR",
    "APPROACH": "APP",
    "DEPARTURE": "DEP",
    "UC": "UNICOM",
}
COM_ORDER = "ATIS AWOS CLEARANCE GROUND TOWER CTAF UC APPROACH DEPARTURE".split()
APPROACH_NAMES = {
    "LOCALIZER": "LOC",
    "LOCALIZER_BACKCOURSE": "LOC (BC)",
    "VORDME": "VOR/DME",
}
MIN_HEIGHT, MIN_AREA = 2.5, 40.0  # m and m2: smaller models are signs, cones, fences
INK, PAVED, GRASS, WATER = "#111", "#c9c9c9", "#dfe8d2", "#cfe3f2"


# ---------------------------------------------------------------- reading


def num(text, default=0.0):
    """An SDK number in metres; a trailing F means feet."""
    if text is None:
        return default
    return float(text[:-1]) * FT if text.endswith("F") else float(text)


def signed(deg):
    return (deg + 180) % 360 - 180


def surface_name(guid):
    return SURFACES.get((guid or "")[1:9], "Other")


class Frame:
    """Metres east and north of a reference point."""

    def __init__(self, lat, lon):
        self.lat, self.lon = lat, lon
        self.ky = 111132.95 - 559.85 * math.cos(2 * math.radians(lat))
        self.kx = 111412.88 * math.cos(math.radians(lat)) - 93.5 * math.cos(
            3 * math.radians(lat)
        )

    def xy(self, lat, lon):
        return ((float(lon) - self.lon) * self.kx, (float(lat) - self.lat) * self.ky)

    def at(self, el):
        return self.xy(el.get("lat"), el.get("lon"))


def model_index(folder):
    """GUID -> the glTF of the model's last (simplest) LOD."""
    found = {}
    for info in folder.glob("PackageSources/modelLib/*/*.xml"):
        text = info.read_text(encoding="utf-8")
        guid = re.search(r'<ModelInfo[^>]*guid="([^"]+)"', text)
        files = re.findall(r'ModelFile="([^"]+)"', text)
        if guid and files:
            found[guid[1].upper()] = info.parent / files[-1]
    return found


def plan_view(path):
    """(triangles seen from above, in metres right and forward; height above ground) of one glTF."""
    g = json.loads(path.read_text(encoding="utf-8"))
    buffers = [(path.parent / b["uri"]).read_bytes() for b in g["buffers"]]

    def read(i):
        a = g["accessors"][i]
        v = g["bufferViews"][a["bufferView"]]
        fmt = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}[a["componentType"]]
        fmt = "<" + str({"SCALAR": 1, "VEC3": 3}[a["type"]]) + fmt
        start = v.get("byteOffset", 0) + a.get("byteOffset", 0)
        step = v.get("byteStride", struct.calcsize(fmt))
        return [
            struct.unpack_from(fmt, buffers[v["buffer"]], start + k * step)
            for k in range(a["count"])
        ]

    tris, top = [], 0.0
    for node in g["nodes"]:
        if "mesh" not in node:
            continue
        tx, ty, tz = node.get("translation", (0, 0, 0))
        for prim in g["meshes"][node["mesh"]]["primitives"]:
            pos = read(prim["attributes"]["POSITION"])
            top = max([top] + [p[1] + ty for p in pos])
            # glTF: +Z is forward and +X is to the left
            flat = [(-(p[0] + tx), p[2] + tz) for p in pos]
            idx = [i[0] for i in read(prim["indices"])]
            for a, b, c in zip(idx[::3], idx[1::3], idx[2::3]):
                t = (flat[a], flat[b], flat[c])
                if area(t) > 0.05:
                    # one winding for all, or a roof and the floor under it cancel out when filled
                    tris.append(t if cross(t) > 0 else t[::-1])
    return tris, top


def cross(t):
    (ax, ay), (bx, by), (cx, cy) = t
    return (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)


def area(t):
    return abs(cross(t)) / 2


def turned(p, origin, heading, scale=1.0):
    """A point (right, forward) of an object at origin, facing heading, as (east, north)."""
    s, c = math.sin(math.radians(heading)), math.cos(math.radians(heading))
    return (
        origin[0] + scale * (p[0] * c + p[1] * s),
        origin[1] + scale * (p[1] * c - p[0] * s),
    )


def read_buildings(root, folder, frame):
    models, cache, out = model_index(folder), {}, []
    for obj in root.iter("SceneryObject"):
        lib = obj.find("LibraryObject")
        path = models.get(lib.get("name").upper()) if lib is not None else None
        if path is None:
            continue
        if path not in cache:
            tris, top = plan_view(path)
            # a model has a roof and a floor, so half the total is its plan area
            big = top >= MIN_HEIGHT and sum(map(area, tris)) / 2 >= MIN_AREA
            cache[path] = tris if big else []
        origin, heading = frame.at(obj), num(obj.get("heading"))
        scale = float(lib.get("scale", 1))
        tris = [[turned(p, origin, heading, scale) for p in tri] for tri in cache[path]]
        if tris:
            out.append(tris)
    return out


def runway_end(number, designator, rwy, heading, thr, magvar):
    suffix = {"LEFT": "L", "RIGHT": "R", "CENTER": "C"}.get(designator, "")
    return {
        "name": f"{number:02d}{suffix}",
        "true": heading % 360,
        "mag": round((heading + magvar) % 360) or 360,
        "end": thr,
        "displaced": 0.0,
        "alt": None,
        "aids": [],
        "pattern": "LEFT",
        "takeoff": True,
        "landing": True,
    }


def read_runway(r, frame, magvar):
    heading, length = num(r.get("heading")), num(r.get("length"))
    centre, designator = frame.at(r), r.get("designator")
    lights = r.find("Lights")
    ends = {}
    for k, (tag, turn) in enumerate((("PRIMARY", 0), ("SECONDARY", 180))):
        thr = turned((0, -length / 2), centre, heading + turn)
        number = (int(r.get("number")) + 18 * k - 1) % 36 + 1
        e = runway_end(number, designator, r, heading + turn, thr, magvar)
        low = tag.lower()
        e["pattern"] = r.get(low + "Pattern", "LEFT")
        e["takeoff"] = r.get(low + "Takeoff") != "FALSE"
        e["landing"] = r.get(low + "Landing") != "FALSE"
        ends[tag] = e
    for c in r:
        e = ends.get(c.get("end"))
        if c.tag == "OffsetThreshold":
            e["displaced"] = num(c.get("length"))
        elif c.tag == "RunwayStart":
            e["alt"] = num(c.get("alt"))
        elif c.tag == "Vasi":
            slope = float(c.get("pitch"))
            kind = re.sub(r"\d+$", "", c.get("type"))
            e["aids"].append(f"{kind} {slope:.1f}°")
        elif c.tag == "ApproachLights" and c.get("system") != "NONE":
            e["aids"].append(c.get("system"))
    edge = lights.get("edge") if lights is not None else "NONE"
    water = designator == "WATER"
    return {
        "centre": centre,
        "heading": heading,
        "length": length,
        "width": num(r.get("width")),
        "surface": "Water" if water else surface_name(r.get("surface")),
        "edge": {"NONE": "None", None: "None"}.get(
            edge, f"Edge, {(edge or '').lower()}"
        ),
        "circuit": num(r.get("patternAltitude")),
        "ends": [ends["PRIMARY"], ends["SECONDARY"]],
    }


def read_com(c):
    """(type, frequency, name); CEE7 calls its traffic frequency a tower."""
    kind, name = c.get("type"), c.get("name") or ""
    if kind == "TOWER" and "TRAFFIC" in name.upper():
        kind = "CTAF"
    return kind, f"{float(c.get('frequency')):.3f}", name


def read_xml(path, folder):
    root = ET.parse(path).getroot()
    a = root.find("Airport")
    frame = Frame(float(a.get("lat")), float(a.get("lon")))
    magvar = signed(float(a.get("magvar", 0)))
    names = {t.get("index"): t.get("name") for t in a.iter("TaxiName")}
    points = {p.get("index"): frame.at(p) for p in a.iter("TaxiwayPoint")}
    stands = {p.get("index"): frame.at(p) for p in a.iter("TaxiwayParking")}
    # Points and stands are numbered separately, and both can start at 0: only the end of a PARKING path is a stand

    paths = [
        {
            "a": points[p.get("start")],
            "b": (stands if p.get("type") == "PARKING" else points)[p.get("end")],
            "width": num(p.get("width")),
            "name": names.get(p.get("name"), ""),
            "drawn": p.get("drawSurface") == "TRUE",
            "stand": p.get("type") == "PARKING",
            "surface": surface_name(p.get("surface")),
        }
        for p in a.iter("TaxiwayPath")
        if p.get("type") != "RUNWAY"
    ]
    navaids = []
    for r in a.findall("Runway"):
        for ils in r.iter("Ils"):
            course = round(num(ils.get("heading")) % 360) or 360
            k = 0 if ils.get("end") == "PRIMARY" else 1
            # the letter N or S of a pair of ends is only in the runway number
            rwy = (int(r.get("number")) + 18 * k - 1) % 36 + 1
            kind = "ILS" if ils.find("GlideSlope") is not None else "LOC"
            navaids.append(
                (kind, ils.get("ident"), f"{float(ils.get('frequency')):.2f}",
                 f"Rwy {rwy:02d}, {course:03d}°", None)
            )  # fmt: skip
            dme = ils.find("Dme")
            if dme is not None:
                navaids.append(
                    ("DME", ils.get("ident"), navaids[-1][2], "On field", frame.at(dme))
                )
    for tag in ("Ndb", "Vor"):
        for n in root.iter(tag):
            kind = tag.upper()
            if n.get("tacan") == "TRUE":
                kind = "TACAN"
            freq = float(n.get("frequency"))
            x, y = frame.at(n)
            dist = math.hypot(x, y) / 1852
            brg = round((math.degrees(math.atan2(x, y)) + magvar) % 360) or 360
            where = (
                "On field" if dist < 1.2 else f"{dist:.1f} NM, {brg:03d}° from field"
            )
            text = f"{freq:.0f} kHz" if tag == "Ndb" else f"{freq:.2f}"
            navaids.append((kind, n.get("ident"), text, where, (x, y)))
    approaches = []
    for p in a.iter("Approach"):
        kind = APPROACH_NAMES.get(p.get("type"), p.get("type"))
        rwy, suffix = p.get("runway"), p.get("suffix")
        name = f"{kind} {suffix or ''}".strip()
        approaches.append(f"{name} Rwy {rwy}" if rwy else f"{kind}-{suffix}")
    windsocks = []
    for obj in root.iter("SceneryObject"):
        if obj.find("Windsock") is not None:
            windsocks.append(frame.at(obj))
    return {
        "ident": a.get("ident"),
        "name": a.get("name"),
        "place": ", ".join(filter(None, (a.get("city"), a.get("state")))),
        "frame": frame,
        "elev": num(a.get("alt")),
        "magvar": magvar,
        "runways": [read_runway(r, frame, magvar) for r in a.findall("Runway")],
        "paths": paths,
        "aprons": [
            (surface_name(p.get("surface")), [frame.at(v) for v in p.iter("Vertex")])
            for p in a.iter("Apron")
        ],
        "stands": [
            {
                "at": frame.at(p),
                "number": p.get("number"),
                "type": p.get("type"),
                "radius": num(p.get("radius")),
            }
            for p in a.iter("TaxiwayParking")
        ],
        "coms": [read_com(c) for c in a.iter("Com")],
        "fuel": sorted({f.get("type") for f in a.iter("Fuel")}),
        "navaids": navaids,
        "approaches": approaches,
        "windsocks": windsocks,
        "towers": [frame.at(t) for t in a.iter("Tower")],
        "buildings": read_buildings(root, folder, frame),
        "notes": [],
    }


def sim_data(ident):
    """The sim's default airport from Little Navmap, or None without its database."""
    path = sim_airport.DB_DIR / sim_airport.DB_NAMES["msfs24"]
    if not path.exists():
        return None
    db = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    try:
        return sim_airport.airport(db, ident)
    finally:
        db.close()


def sim_coms(sim):
    return [(c["type"], f"{c['frequency'] / 1e6:.3f}", c["name"]) for c in sim["com"]]


def fill_from_sim(ap):
    """Take what the package leaves to the sim's default airport from the sim."""
    if ap["runways"] and ap["coms"]:
        return
    sim = sim_data(ap["ident"])
    if sim is None:
        return
    if not ap["coms"] and sim["com"]:
        ap["coms"] = sim_coms(sim)
        ap["notes"].append("Radio frequency is the sim's own; the package sets none.")
    if ap["runways"]:
        return
    ap["notes"].append(
        "All data is the sim's default airport: this package has no runway yet."
    )
    a = sim["airport"]
    frame = ap["frame"] = Frame(a["laty"], a["lonx"])
    ap["magvar"], ap["elev"] = -a["mag_var"], a["altitude"] * FT
    ap["place"] = ap["place"] or ", ".join(filter(None, (a["city"], a["state"])))
    for r in sim["runways"]:
        ends = []
        for e in (r["primary_end"], r["secondary_end"]):
            thr = frame.xy(e["laty"], e["lonx"])
            end = runway_end(int(e["name"][:2]), "", r, e["heading"], thr, ap["magvar"])
            end["displaced"], end["alt"] = (
                e["offset_threshold"] * FT,
                r["altitude"] * FT,
            )
            end["pattern"] = {"L": "LEFT", "R": "RIGHT"}.get(e["is_pattern"], "-")
            ends.append(end)
        ends.sort(key=lambda e: e["name"])
        ap["runways"].append(
            {
                "centre": frame.xy(r["laty"], r["lonx"]),
                "heading": ends[0]["true"],
                "length": r["length"] * FT,
                "width": r["width"] * FT,
                "surface": SIM_SURFACES.get(r["surface"], r["surface"]),
                "edge": {"L": "Edge, low", "M": "Edge, medium", "H": "Edge, high"}.get(
                    r["edge_light"], "None"
                ),
                "circuit": r["pattern_altitude"] * FT,
                "ends": ends,
            }
        )
    for t in sim["taxi_paths"]:
        ap["paths"].append(
            {
                "a": frame.xy(t["start_laty"], t["start_lonx"]),
                "b": frame.xy(t["end_laty"], t["end_lonx"]),
                "width": t["width"] * FT,
                "name": t["name"],
                "drawn": bool(t["is_draw_surface"]),
                "stand": t["type"] == "P",
                "surface": SIM_SURFACES.get(t["surface"], "Other"),
            }
        )
    for p in sim["parking"]:
        ap["stands"].append(
            {
                "at": frame.xy(p["laty"], p["lonx"]),
                "number": str(p["number"]),
                "type": "FUEL" if p["type"] == "FUEL" else p["type"],
                "radius": p["radius"] * FT,
            }
        )


# ---------------------------------------------------------------- drawing


def feet(m):
    return round(m / FT)


class Svg:
    def __init__(self, width, height):
        self.w, self.h, self.out, self.clips = width, height, [], 0

    def add(self, text):
        self.out.append(text)

    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=1.2):
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
        )

    def line(self, a, b, sw=1.0, stroke=INK, extra=""):
        self.add(
            f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{stroke}" stroke-width="{sw:.2f}" {extra}/>'
        )

    def poly(self, pts, fill, stroke="none", sw=0.0):
        text = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(
            f'<polygon points="{text}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        )

    def text(
        self, x, y, s, size=11, bold=False, anchor="start", rot=0, halo=False, fill=INK
    ):
        turn = f' transform="rotate({rot:.1f} {x:.1f} {y:.1f})"' if rot else ""
        weight = ' font-weight="bold"' if bold else ""
        attrs = f'x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{weight}{turn}'
        if halo:  # drawn twice: Inkscape has no paint-order in older versions
            self.add(
                f'<text {attrs} fill="#fff" stroke="#fff" stroke-width="{size * 0.32:.1f}" stroke-linejoin="round">{escape(s)}</text>'
            )
        self.add(f'<text {attrs} fill="{fill}">{escape(s)}</text>')

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.out)
        path.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" font-family="Arial, Helvetica, sans-serif">\n'
            f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>\n{body}\n</svg>\n',
            encoding="utf-8",
            newline="\n",
        )


def text_width(s, size):
    return 0.6 * size * len(s)


class Plan:
    """The airfield in a box of the page, with labels kept off runways, buildings and each other."""

    def __init__(self, svg, ap, box, bounds, min_runway=0.0):
        self.svg, self.ap, self.box = svg, ap, box
        x, y, w, h = box
        x0, y0, x1, y1 = bounds
        self.scale = min(w / max(x1 - x0, 1), h / max(y1 - y0, 1))
        self.mid = ((x0 + x1) / 2, (y0 + y1) / 2)
        self.centre = (x + w / 2, y + h / 2)
        self.min_runway = min_runway
        self.blocked = []  # (x, y, radius, weight)
        self.under = []  # for each runway, its own entries in blocked
        self.numbers = []  # the entries of the runway numbers
        for r in ap["runways"]:
            half = self.runway_px(r) / 2
            a, b = (self.px(e["end"]) for e in r["ends"])
            n = max(2, int(math.dist(a, b) / 5))
            own = [
                (*(a[k] + (b[k] - a[k]) * i / n for k in (0, 1)), half, 6)
                for i in range(n + 1)
            ]
            self.blocked += own
            self.under.append(frozenset(own))
        for tris in ap["buildings"]:
            for t in tris:
                c = [sum(p[k] for p in t) / 3 for k in (0, 1)]
                self.blocked.append((*self.px(c), 2, 1.5))
        for s in ap["stands"]:
            self.blocked.append((*self.px(s["at"]), 2, 1))

    def px(self, p):
        return (
            self.centre[0] + (p[0] - self.mid[0]) * self.scale,
            self.centre[1] - (p[1] - self.mid[1]) * self.scale,
        )

    def inside(self, p, pad=0.0, pad_y=None):
        pad_y = pad if pad_y is None else pad_y
        x, y, w, h = self.box
        return x + pad <= p[0] <= x + w - pad and y + pad_y <= p[1] <= y + h - pad_y

    def runway_px(self, r):
        return max(r["width"] * self.scale, self.min_runway)

    def reserve(self, x, y, w, h, weight=25):
        """Keep later labels out of a page rectangle."""
        for i in range(int(w // 6) + 2):
            for j in range(int(h // 6) + 2):
                self.blocked.append(
                    (min(x + i * 6, x + w), min(y + j * 6, y + h), 1, weight)
                )

    def label(
        self, s, spots, size, bold=False, rot=0, optional=False, ignore=frozenset()
    ):
        """Write s, centred, at the first of the spots with the least under it.

        ignore holds entries of self.blocked that don't count.
        """
        w, h = text_width(s, size) / 2 + 2, size * 0.42 + 2
        sn, cs = math.sin(math.radians(rot)), math.cos(math.radians(rot))

        def cost(spot):
            total = 0 if self.inside(spot, w, h) else 500
            for item in self.blocked:
                if item in ignore:
                    continue
                bx, by, rad, weight = item
                dx, dy = bx - spot[0], by - spot[1]
                if abs(dx) > w + h + rad or abs(dy) > w + h + rad:
                    continue
                u, v = dx * cs + dy * sn, dy * cs - dx * sn
                if abs(u) < w + rad and abs(v) < h + rad:
                    total += weight
            return total

        costs = [cost(p) for p in spots]
        best = min(range(len(spots)), key=lambda i: (costs[i], i))
        if optional and costs[best] >= 12:
            return False
        x, y = spots[best]
        dx, dy = -sn * size * 0.36, cs * size * 0.36  # baseline below the centre
        self.svg.text(x + dx, y + dy, s, size, bold, "middle", rot, halo=True)
        n = max(1, int(2 * w / 6))
        for i in range(n + 1):
            u = -w + 2 * w * i / n
            self.blocked.append((x + u * cs, y + u * sn, h, 25))
        return True

    def ground(self, detail):
        svg, ap = self.svg, self.ap
        x, y, w, h = self.box
        svg.clips += 1
        svg.add(
            f'<clipPath id="c{svg.clips}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#c{svg.clips})">'
        )
        for surface, pts in ap["aprons"]:
            fill = GRASS if surface == "Turf" else PAVED
            if len(pts) > 2:
                svg.poly([self.px(p) for p in pts], fill, fill, 0.8)
        for p in ap["paths"]:
            a, b = self.px(p["a"]), self.px(p["b"])
            if p["surface"] == "Turf" and not p["stand"]:
                svg.line(
                    a,
                    b,
                    max(p["width"] * self.scale, 2),
                    GRASS,
                    'stroke-linecap="round"',
                )
        for p in ap["paths"]:
            a, b = self.px(p["a"]), self.px(p["b"])
            if p["drawn"] and p["surface"] != "Turf":
                svg.line(
                    a,
                    b,
                    max(p["width"] * self.scale, 1.6),
                    PAVED,
                    'stroke-linecap="round"',
                )
        for p in ap["paths"]:
            if (not p["drawn"] or p["surface"] == "Turf") and detail:
                a, b = self.px(p["a"]), self.px(p["b"])
                svg.line(a, b, 0.8, "#777", 'stroke-dasharray="4 3"')
        colour = "#444" if detail else "#8a8a8a"
        for tris in ap["buildings"]:
            d = "".join(
                "M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in map(self.px, t)) + "Z"
                for t in tris
            )
            svg.add(
                f'<path d="{d}" fill="{colour}" stroke="{colour}" stroke-width="0.5"/>'
            )
        for r in ap["runways"]:
            self.runway(r, detail)
        svg.add("</g>")

    def runway(self, r, detail):
        svg = self.svg
        a, b = (self.px(e["end"]) for e in r["ends"])
        wide = self.runway_px(r)
        if r["surface"] == "Water":
            svg.line(a, b, wide, WATER)
            svg.line(a, b, 1.2, "#27638f", 'stroke-dasharray="10 5"')
        elif r["surface"] == "Turf":
            svg.line(a, b, wide + 2, INK)
            svg.line(a, b, max(wide - 0.4, 1), "#b9cf9b")
        else:
            svg.line(a, b, wide, INK)
        for e in r["ends"]:
            if e["displaced"] and detail:
                h = wide / 2
                turn = e["true"]
                m = e["displaced"]
                half = h / self.scale
                p, q = (turned((s * half, m), e["end"], turn) for s in (-1, 1))
                ink = INK if r["surface"] == "Turf" else "#fff"
                svg.line(self.px(p), self.px(q), 2, ink)

    def runway_numbers(self, size):
        """Each number on the extended centreline, with the same gap off every end."""
        first, crowded = len(self.blocked), []
        ends = [self.px(e["end"]) for r in self.ap["runways"] for e in r["ends"]]

        def clear(spots, at):
            """The spots that don't read as the number of another runway's end."""
            return [
                p
                for p in spots
                if math.dist(p, at) < 1.5 * min(math.dist(p, q) for q in ends)
            ]

        for r, own in zip(self.ap["runways"], self.under):
            for e in r["ends"]:
                at = self.px(e["end"])
                out = math.radians(e["true"] + 180)
                u = (math.sin(out), -math.cos(out))
                half_w, half_h = 0.28 * size * len(e["name"]), 0.36 * size
                near = half_w * abs(u[0]) + half_h * abs(u[1]) + size * 0.3
                ahead = [
                    (at[0] + u[0] * d, at[1] + u[1] * d)
                    for d in (near + size * k for k in (0, 0.4, 0.8, 1.2, 1.6, 2))
                ]
                ahead = clear(ahead, at) or ahead[:1]
                if not self.label(
                    e["name"], ahead, size, True, optional=True, ignore=own
                ):
                    crowded.append((r, own, e["name"], at, u, near, ahead))
        # beside the end only where the centreline is taken, once the rest are down
        for r, own, name, at, u, near, ahead in crowded:
            off = self.runway_px(r) / 2 + size
            beside = [
                (at[0] + u[0] * d - u[1] * s, at[1] + u[1] * d + u[0] * s)
                for d in (near, size * 0.3, -size)
                for s in (off, -off)
            ]
            self.label(name, ahead + clear(beside, at), size, True, ignore=own)
        self.numbers = self.blocked[first:]

    def on_number(self, x, y, w, h):
        """Does a page rectangle touch a runway number?"""
        return any(
            x - rad < bx < x + w + rad and y - rad < by < y + h + rad
            for bx, by, rad, _ in self.numbers
        )

    def runway_lengths(self, size, detail):
        for r in self.ap["runways"]:
            (ax, ay), (bx, by) = (self.px(e["end"]) for e in r["ends"])
            rot = math.degrees(math.atan2(by - ay, bx - ax))
            rot = rot - 180 if rot > 90 else rot + 180 if rot <= -90 else rot
            n = math.dist((ax, ay), (bx, by)) or 1
            side = (-(by - ay) / n, (bx - ax) / n)
            small = round(size * (0.72 if detail else 0.8))
            off = self.runway_px(r) / 2 + small * 0.75
            text = f"{feet(r['length'])}"
            text += f" × {feet(r['width'])}" if detail else "′"
            spots = [
                (ax + (bx - ax) * t + side[0] * s, ay + (by - ay) * t + side[1] * s)
                for t in (0.5, 0.35, 0.65, 0.25, 0.75, 0.18, 0.82)
                for s in (off, -off)
            ]
            self.label(text, spots, small, rot=rot)

    def north(self, x, y, size, detail):
        """True north, with magnetic north beside it."""
        svg, var = self.svg, -self.ap["magvar"]
        svg.line((x, y), (x, y - size), 1.6)
        svg.poly([(x, y - size - 7), (x - 4, y - size + 3), (x + 4, y - size + 3)], INK)
        east = "E" if var >= 0 else "W"
        if detail:
            s, c = math.sin(math.radians(var)), math.cos(math.radians(var))
            tip = (x + s * size, y - c * size)
            svg.line((x, y), tip, 1)
            svg.line(tip, turned_px(tip, var + 205, 8), 1)
            svg.text(x, y + 13, f"VAR {abs(var):.0f}° {east}", 9, anchor="middle")
            self.reserve(x - 26, y - size - 10, 52, size + 26)
        else:
            svg.text(x, y + size * 0.42, "N", round(size * 0.4), True, "middle")
            self.reserve(x - 12, y - size - 10, 24, size * 1.5 + 10)


def turned_px(p, heading, d):
    h = math.radians(heading)
    return (p[0] + math.sin(h) * d, p[1] - math.cos(h) * d)


def bounds_of(points, pad):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def field_points(ap):
    """Everything the main plan has to show: the runways, the stands, and the buildings near either."""
    pts = [e["end"] for r in ap["runways"] for e in r["ends"]]
    pts += [s["at"] for s in ap["stands"]]
    x0, y0, x1, y1 = bounds_of(pts, 250)
    for tris in ap["buildings"]:
        p = tris[0][0]
        if x0 < p[0] < x1 and y0 < p[1] < y1:
            pts += [q for t in tris for q in t]
    return pts


def main_radio(ap):
    kinds = {k: f for k, f, _ in reversed(ap["coms"])}
    for k in ("TOWER", "CTAF", "UC", "AWOS", "ATIS"):
        if k in kinds:
            freq = kinds[k]
            return f"{COM_NAMES.get(k, k)} {trim(freq)}"
    return "No radio"


def trim(freq):
    """118.000 -> 118.0, 128.625 stays."""
    return re.sub(r"(\.\d+?)0+$", r"\1", freq)


def glance(ap):
    svg = Svg(600, 600)
    svg.rect(3, 3, 594, 594, sw=3)
    svg.text(20, 58, ap["ident"], 52, True)
    svg.text(580, 36, ap["name"], 21 if len(ap["name"]) < 26 else 17, True, "end")
    svg.text(580, 60, ap["place"], 16, anchor="end")
    svg.line((3, 74), (597, 74), 1.5)
    svg.line((3, 546), (597, 546), 1.5)
    longest = max(ap["runways"], key=lambda r: r["length"])
    svg.text(20, 580, f"ELEV {feet(ap['elev'])}′", 23, True)
    svg.text(300, 580, longest["surface"].upper(), 19, anchor="middle")
    svg.text(580, 580, main_radio(ap), 23, True, "end")
    pts = field_points(ap)
    plan = Plan(svg, ap, (62, 122, 476, 376), bounds_of(pts, 10), 9)
    plan.box = (6, 78, 588, 465)  # draw to the frame, but scale to the inner box
    plan.north(568, 130, 30, False)
    plan.ground(False)
    plan.runway_numbers(30)
    glance_navaids(svg, plan)
    plan.runway_lengths(30, False)
    return svg


def cells(svg, x, y, w, rows, widths, size=9.5, row_h=15, head=True):
    """A ruled table; widths are shares of w.  Returns the y below it."""
    total = sum(widths)
    edges = [x + w * sum(widths[:i]) / total for i in range(len(widths) + 1)]
    for j, row in enumerate(rows):
        top = y + j * row_h
        if head and j == 0:
            svg.rect(x, top, w, row_h, "#e9e9e9", sw=0.8)
        svg.line((x, top + row_h), (x + w, top + row_h), 0.8)
        for i, value in enumerate(row):
            mid = (edges[i] + edges[i + 1]) / 2
            svg.text(
                mid, top + row_h * 0.7, str(value), size, head and j == 0, "middle"
            )
    bottom = y + len(rows) * row_h
    for e in edges:
        svg.line((e, y), (e, bottom), 0.8)
    svg.line((x, y), (x + w, y), 0.8)
    return bottom


def degrees(value, pos, neg, minutes=2):
    d, m = divmod(round(abs(value) * 60, minutes), 60)
    return f"{pos if value >= 0 else neg}{int(d)}° {m:0{3 + minutes}.{minutes}f}′"


def runway_rows(ap):
    head = "RWY,HDG °M,LENGTH × WIDTH,SURFACE,THR ELEV,DISPL,LDA,LIGHTS,AIDS / LIMITS,CIRCUIT"
    rows = [head.split(",")]
    for r in ap["runways"]:
        for e in r["ends"]:
            limits = [n for n, ok in (("landing", e["landing"]), ("take-off", e["takeoff"])) if not ok]  # fmt: skip
            lda = feet(r["length"] - e["displaced"]) if e["landing"] else "-"
            circuit = f"{feet(ap['elev'] + r['circuit'])}′ {e['pattern'][0]}"
            rows.append(
                [
                    e["name"],
                    f"{e['mag']:03d}",
                    f"{feet(r['length'])} × {feet(r['width'])}",
                    r["surface"],
                    feet(e["alt"]) if e["alt"] is not None else "-",
                    feet(e["displaced"]) or "-",
                    lda,
                    r["edge"],
                    ", ".join(e["aids"])
                    or ("No " + ", ".join(limits) if limits else "-"),
                    circuit.replace("-", ""),
                ]
            )
    return rows


def graticule(svg, plan):
    """Latitude and longitude ticks along the frame, unlabelled where a runway number is."""
    x, y, w, h = plan.box
    f = plan.ap["frame"]
    x0 = plan.mid[0] - w / 2 / plan.scale
    y0 = plan.mid[1] - h / 2 / plan.scale
    span = min(w, h) / plan.scale / f.ky * 60  # minutes of latitude
    step = next(s for s in (0.1, 0.2, 0.5, 1, 2, 5) if span / s < 6)
    digits = 0 if step >= 1 else 1
    lo = math.ceil((f.lat + y0 / f.ky) * 60 / step)
    while True:
        lat = lo * step / 60
        v = plan.px((0, (lat - f.lat) * f.ky))[1]
        if v < y + 12:
            break
        if v < y + h - 12:
            svg.line((x, v), (x + 9, v))
            svg.line((x + w - 9, v), (x + w, v))
            if not plan.on_number(x, v - 5, 58, 10):
                svg.text(x + 12, v + 3, degrees(lat, "N", "S", digits), 8, halo=True)
                plan.reserve(x, v - 5, 58, 10)
        lo += 1
    lo = math.ceil((f.lon + x0 / f.kx) * 60 / step)
    while True:
        lon = lo * step / 60
        u = plan.px(((lon - f.lon) * f.kx, 0))[0]
        if u > x + w - 30:
            break
        if u > x + 75:
            svg.line((u, y + h - 9), (u, y + h))
            svg.line((u, y), (u, y + 9))
            if not plan.on_number(u - 28, y + h - 22, 56, 14):
                svg.text(
                    u,
                    y + h - 12,
                    degrees(lon, "E", "W", digits),
                    8,
                    anchor="middle",
                    halo=True,
                )
                plan.reserve(u - 28, y + h - 22, 56, 14)
        lo += 1


def scale_bar(svg, plan):
    """Feet, at the lower right of the plan, or the left if a runway number is there."""
    x, y, w, h = plan.box
    size = next(
        s for s in (5000, 2000, 1000, 500, 200, 100, 50) if s * FT * plan.scale < 150
    )
    n = size * FT * plan.scale
    left, top = x + w - n - 26, y + h - 38
    if plan.on_number(left - 12, top - 14, n + 34, 22):
        left = x + 80
    plan.reserve(left - 12, top - 14, n + 34, 22)
    svg.rect(left, top, n / 2, 4, INK, sw=0.8)
    svg.rect(left + n / 2, top, n / 2, 4, "#fff", sw=0.8)
    svg.text(left, top - 3, "0", 8, anchor="middle", halo=True)
    svg.text(left + n, top - 3, f"{size} ft", 8, anchor="middle", halo=True)


def beacon(svg, x, y, k=1.0):
    """The dotted rings of an NDB."""
    for rad in (3 * k, 6 * k):
        svg.add(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="none" stroke="{INK}" stroke-width="{1.2 * k:.1f}" stroke-dasharray="{1.5 * k:.1f} {1.5 * k:.1f}"/>'
        )
    svg.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.2 * k:.1f}" fill="{INK}"/>')


def dme_box(svg, x, y, k=1.0):
    """The square of a DME."""
    svg.rect(x - 5 * k, y - 5 * k, 10 * k, 10 * k, "#fff", sw=round(1.3 * k, 1))
    svg.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.4 * k:.1f}" fill="{INK}"/>')


def glance_navaids(svg, plan):
    """The NDBs and DMEs in the picture, and an arrow at the frame towards any other NDB within 5 NM."""
    x0, y0, w, h = plan.box
    for kind, ident, freq, _, at in plan.ap["navaids"]:
        if kind not in ("NDB", "DME") or math.hypot(*at) > 5 * 1852:
            continue
        text = f"{ident} {freq.split()[0]}"
        if kind == "DME":
            text = f"{ident} DME {trim(freq)}"
        x, y = plan.px(at)
        if plan.inside((x, y), 12):
            (dme_box if kind == "DME" else beacon)(svg, x, y, 1.4)
            plan.reserve(x - 9, y - 9, 18, 18)
        else:
            cx, cy = x0 + w / 2, y0 + h / 2
            dx, dy = x - cx, y - cy
            t = min(
                (w / 2 - 12) / max(abs(dx), 1e-6), (h / 2 - 12) / max(abs(dy), 1e-6)
            )
            x, y = cx + dx * t, cy + dy * t
            turn = math.degrees(math.atan2(dx, -dy))
            tip = [turned_px((x, y), turn + a, d) for a, d in ((0, 9), (140, 9), (220, 9))]  # fmt: skip
            svg.poly(tip, INK)
            plan.reserve(x - 9, y - 9, 18, 18)
        off = text_width(text, 15) / 2 + 13
        spots = [(x - off, y), (x + off, y), (x, y - 19), (x, y + 19)]
        plan.label(text, spots, 15, True)


def symbols(svg, plan):
    ap = plan.ap
    for p in ap["windsocks"]:
        x, y = plan.px(p)
        if plan.inside((x, y), 4):
            svg.poly(
                [(x, y - 3.5), (x + 11, y - 1), (x + 11, y + 1), (x, y + 3.5)],
                "#fff",
                INK,
                1,
            )
            svg.line((x, y - 5), (x, y + 6), 1.2)
            plan.reserve(x - 2, y - 5, 14, 11, 8)
    for p in ap["towers"]:
        x, y = plan.px(p)
        if plan.inside((x, y), 4):
            star = [
                turned_px((x, y), 36 * i, 7 if i % 2 == 0 else 3) for i in range(10)
            ]
            svg.poly(star, "#fff", INK, 1)
            plan.label(
                "TWR", [(x + 22, y), (x - 22, y), (x, y - 14), (x, y + 14)], 9, True
            )
    for kind, ident, _, _, at in ap["navaids"]:
        if at is None:
            continue
        x, y = plan.px(at)
        if plan.inside((x, y), 8):
            (dme_box if kind == "DME" else beacon)(svg, x, y)
            spots = [(x, y - 14), (x, y + 14), (x + 30, y), (x - 30, y)]
            plan.label(f"{ident} {kind}", spots, 9, True)


def taxi_letters(plan):
    """Each letter once per stretch: on its longest segments, at least 130 px apart."""
    named = {}
    for p in plan.ap["paths"]:
        if p["name"]:
            named.setdefault(p["name"], []).append((plan.px(p["a"]), plan.px(p["b"])))
    for name, segs in sorted(named.items()):
        segs.sort(key=lambda s: -math.dist(*s))
        done = []
        for a, b in segs:
            spots = [
                (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                for t in (0.5, 0.35, 0.65, 0.2, 0.8)
            ]
            if any(math.dist(spots[0], d) < 130 for d in done) or len(done) == 3:
                continue
            if plan.label(name, spots, 11, True, optional=bool(done)):
                done.append(spots[0])


def draw_stands(svg, plan, numbers):
    """Every stand, then the numbers that fit (all of them, where there is room)."""
    seen = [(s, *plan.px(s["at"])) for s in plan.ap["stands"]]
    seen = [(s, x, y) for s, x, y in seen if plan.inside((x, y), 3)]
    size = {}
    for s, x, y in seen:
        rad = min(max(s["radius"] * plan.scale, 4), 13) if numbers else 1.7
        size[id(s)] = rad
        svg.add(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="#fff" stroke="{INK}" stroke-width="0.8"/>'
        )
        plan.blocked.append((x, y, rad * 0.7, 0 if rad > 7 else 14))
    for s, x, y in seen:
        rad, fuel = size[id(s)], s["type"] == "FUEL"
        if not (numbers or fuel):
            continue
        text = "FUEL" if fuel else s["number"]
        dx, dy = rad + text_width(text, 9) / 2 + 3, rad + 7
        spots = [(x + dx, y), (x - dx, y), (x, y - dy), (x, y + dy)]
        if rad > 7 and not fuel:
            spots = [(x, y)]
        plan.label(text, spots, 9, True, optional=not fuel and rad <= 7)


def draw_plan(svg, ap, box, points, pad, numbers, title=None):
    x, y, w, h = box
    # leave room inside the frame for the ticks and the runway numbers
    inner = (
        (x + 62, y + 34, w - 124, h - 84)
        if not title
        else (x + 14, y + 26, w - 28, h - 60)
    )
    plan = Plan(svg, ap, inner, bounds_of(points, pad), 5)
    plan.box = box
    if title:
        svg.text(x + 8, y + 15, title, 10, True)
        plan.reserve(x, y, text_width(title, 10) + 12, 20)
    else:
        plan.north(x + w - 40, y + 66, 42, True)
    plan.ground(True)
    if not title:
        plan.runway_numbers(17)
    scale_bar(svg, plan)
    if not title:
        graticule(svg, plan)
        plan.runway_lengths(17, True)
    draw_stands(svg, plan, numbers)
    symbols(svg, plan)
    taxi_letters(plan)
    svg.rect(*box, sw=1.4)
    return plan


def aerodrome(ap):
    svg = Svg(850, 1100)
    x, w = 40, 770
    svg.text(x, 48, "AERODROME CHART", 21, True)
    svg.text(x, 65, f"ELEV {feet(ap['elev'])}′  ·  {degrees(ap['frame'].lat, 'N', 'S')}  {degrees(ap['frame'].lon, 'E', 'W')}", 11)  # fmt: skip
    svg.text(x + w, 46, f"{ap['name']} ({ap['ident']})", 17, True, "end")
    svg.text(x + w, 64, ap["place"], 12, anchor="end")
    y = 74
    coms = sorted(ap["coms"], key=lambda c: COM_ORDER.index(c[0]) if c[0] in COM_ORDER else 99)  # fmt: skip
    if coms:
        cw = w / len(coms)
        for i, (kind, freq, name) in enumerate(coms):
            svg.rect(x + i * cw, y, cw, 42)
            mid = x + (i + 0.5) * cw
            size = min(8, cw / 0.72 / max(len(name or ""), 1))
            svg.text(mid, y + 13, COM_NAMES.get(kind, kind), 10, True, "middle")
            svg.text(mid, y + 26, trim(freq), 12, True, "middle")
            svg.text(mid, y + 37, name or "", round(size, 1), anchor="middle")
        y += 42
    y = cells(svg, x, y + 6, w, runway_rows(ap), [5, 7, 13, 11, 8, 6, 6, 11, 15, 10])

    # The bottom block is measured first; the plan takes what is left
    navaids = [n[:4] for n in ap["navaids"]]
    approaches = ap["approaches"]
    fuel = {"100": "100LL", "JETA1": "Jet A-1", "JETA": "Jet A"}
    facts = [f"{len(ap['stands'])} stands"]
    has_pump = any(s["type"] == "FUEL" for s in ap["stands"])
    if ap["fuel"]:
        facts.append("fuel: " + ", ".join(fuel.get(f, f) for f in ap["fuel"]))
    else:
        facts.append("fuel stand" if has_pump else "no fuel")
    rows = max(len(navaids) + 1 if navaids else 0, 1 + math.ceil(len(approaches) / 2))
    foot = 1100 - 62 - rows * 15 - 12 * len(ap["notes"])
    top, height = y + 8, foot - y - 16

    pts = field_points(ap)
    x0, y0, x1, y1 = bounds_of(pts, 0)
    ramp = [s["at"] for s in ap["stands"]]
    rx0, ry0, rx1, ry1 = bounds_of(ramp, 0) if ramp else (0, 0, 0, 0)
    small = ramp and max(rx1 - rx0, ry1 - ry0) < 0.35 * max(x1 - x0, y1 - y0)
    if small:  # the stands would be a smudge: give them a plan of their own
        share = 0.5 if (x1 - x0) > 1.8 * (y1 - y0) else 0.66
        upper = height * share
        draw_plan(svg, ap, (x, top, w, upper), pts, 20, False)
        pad = max(25, 0.12 * max(rx1 - rx0, ry1 - ry0))
        draw_plan(svg, ap, (x, top + upper + 6, w, height - upper - 6), ramp, pad, True, "PARKING, ENLARGED")  # fmt: skip
    else:
        draw_plan(svg, ap, (x, top, w, height), pts, 20, len(ramp) <= 40)

    if navaids:
        cells(svg, x, foot, 375, [["NAVAID", "IDENT", "FREQ", "WHERE"], *navaids], [3, 2.3, 3, 7])  # fmt: skip
    left = x + 395 if navaids else x
    svg.text(left, foot + 11, "APPROACHES IN THE SIM", 9.5, True)
    if not approaches:
        svg.text(left, foot + 26, "None: visual only", 9.5)
    half = math.ceil(len(approaches) / 2)
    for i, name in enumerate(approaches):
        col, row = divmod(i, half)
        svg.text(left + col * 190, foot + 26 + row * 15, name, 9.5)
    svg.text(x + w, foot + 11, "; ".join(facts), 9.5, anchor="end")
    base = 1100 - 38
    for i, note in enumerate(ap["notes"]):
        svg.text(x, base - 12 * (len(ap["notes"]) - i), "Note: " + note, 9.5, True)
    svg.text(x, base + 2, "Lengths and heights in feet; headings magnetic; circuit height above sea level, L/R = direction. LDA = landing distance.", 8.5)  # fmt: skip
    svg.text(
        x,
        base + 14,
        "FOR FLIGHT SIMULATION ONLY. NOT FOR REAL-WORLD NAVIGATION.",
        9,
        True,
    )
    svg.text(
        x + w,
        base + 14,
        "Drawn from the add-on's XML by tools/draw_charts.py",
        8.5,
        anchor="end",
    )
    return svg


def to_png(job):
    svg, width = job
    out = svg.with_suffix(".png")
    subprocess.run(
        [shutil.which("inkscape"), str(svg), f"--export-filename={out}", f"--export-width={width}"],
        check=True,
        capture_output=True,
    )  # fmt: skip


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("idents", nargs="*", help="only these airports")
    ap.add_argument("--no-png", action="store_true")
    args = ap.parse_args()
    wanted = {i.upper() for i in args.idents}
    jobs = []
    for path in sorted(ROOT.glob("airport-*/PackageSources/Scenery/airport-*/*.xml")):
        ident = path.stem.upper()
        if wanted and ident not in wanted:
            continue
        data = read_xml(path, path.parents[3])
        fill_from_sim(data)
        if not data["runways"]:
            print(f"{ident}: no runway in the XML or the sim data, skipped")
            continue
        out = ROOT / "docs" / ident.lower() / "rendered"
        for name, draw, width in (
            ("glance", glance, 600),
            ("aerodrome", aerodrome, 1700),
        ):
            svg = out / f"{ident}-{name}.svg"
            draw(data).save(svg)
            jobs.append((svg, width))
        print(f"{ident}: {len(data['runways'])} runways, {len(data['stands'])} stands, {len(data['buildings'])} buildings")  # fmt: skip
    if args.no_png or not shutil.which("inkscape"):
        return
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(to_png, jobs))


if __name__ == "__main__":
    main()
