"""Writes scenery-edmonton-bridges/SITES.md: every bridge and building in the release, with its position.

python -I tools/site_list.py          (after any change of sites, before tools/release_zip.py)

Names and positions come from the comments and placements in the packages' scenery XML, so hidden sites are left out.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PACKAGES = (
    ("Edmonton bridges", "scenery-edmonton-bridges"),
    ("Edmonton buildings", "scenery-edmonton-buildings"),
    ("Calgary bridges", "scenery-bridges-calgary"),
    ("Calgary buildings", "scenery-buildings-calgary"),
    ("Red Deer bridges", "scenery-bridges-red-deer"),
    ("Lethbridge bridges", "scenery-bridges-lethbridge"),
    ("Grande Prairie bridges", "scenery-bridges-grande-prairie"),
    ("Alberta bridges", "scenery-bridges-alberta"),
)
PLACED = re.compile(
    r'<!-- ([^>]*?) -->\s*<SceneryObject lat="([-\d.]+)" lon="([-\d.]+)"'
)
SKIP = re.compile(r"^car park:|\btree \(")  # parked cars and stock trees
NAMES = {
    "R331": "Highway 897, north of Marwayne"
}  # sites whose comment holds only the code


def sites(project):
    """Returns {(code, name): (lat, lon)}, one entry for each named thing."""
    found = {}
    for xml in sorted((ROOT / project / "PackageSources" / "Scenery").rglob("*.xml")):
        for text, lat, lon in PLACED.findall(xml.read_text("utf8")):
            if SKIP.search(text):
                continue
            text = re.sub(r" \((br|edmbld)_\w+\)$", "", text)
            text = re.sub(r"^rank \w+: | \(ranks [^)]*\)", "", text)
            code, name = re.match(r"(?:([A-Z]\d+[A-Z]?) )?(.*)", text).groups()
            found.setdefault(
                (code or "", NAMES.get(code, name)), (float(lat), float(lon))
            )
    return found


def table(rows):
    lines = ["| Name | Latitude, longitude | Code |", "| --- | --- | --- |"]
    for (code, name), (lat, lon) in sorted(
        rows.items(), key=lambda r: (r[0][1].lower(), r[0][0], r[1])
    ):
        name = name[0].upper() + name[1:]
        lines.append(f"| {name} | {lat:.4f}, {lon:.4f} | {code} |")
    return lines


everything = [(title, sites(project)) for title, project in PACKAGES]
out = [
    "Every site in Edmonton and Alberta VFR Bridges and Landmarks",
    "=" * 60,
    "",
    "Written by `tools/site_list.py`; don't edit it by hand. Positions are WGS 84, near",
    "the middle of each site. The code is the project's own number. Several bridges",
    "in one interchange share a line.",
    "",
]
for title, found in everything:
    anchor = title.lower().replace(" ", "-")
    lights = sum(n.startswith("red light on ") for _, n in found)
    more = f", and red lights on {lights} of the sim's own towers" if lights else ""
    out.append(f"- [{title}](#{anchor}): {len(found) - lights}{more}")
for title, found in everything:
    lights = {k: v for k, v in found.items() if k[1].startswith("red light on ")}
    out += ["", title, "-" * len(title), ""]
    out += table({k: v for k, v in found.items() if k not in lights})
    if lights:
        out += ["", "### Red lights added to the sim's own towers", ""]
        out += table({(c, n[13:]): v for (c, n), v in lights.items()})
(ROOT / "scenery-edmonton-bridges" / "SITES.md").write_text(
    "\n".join(out) + "\n", "utf8", newline="\n"
)
print({title: len(found) for title, found in everything})
