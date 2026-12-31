"""Makes the one release zip of the bridge and landmark packages, after checking each built package.

python -I tools/release_zip.py          (from anywhere; writes to _build/)

The zip holds the eight package folders side by side, so it is unpacked straight into the Community folder.  The map
markers (scenery-edmonton-bridges-poi) stay out on purpose.
"""

import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "scenery-alberta-vfr"
PACKAGES = (
    "cardboardgt-scenery-edmonton-bridges",
    "cardboardgt-scenery-edmonton-buildings",
    "cardboardgt-scenery-calgary-bridges",
    "cardboardgt-scenery-calgary-buildings",
    "cardboardgt-scenery-red-deer-bridges",
    "cardboardgt-scenery-lethbridge-bridges",
    "cardboardgt-scenery-grande-prairie-bridges",
    "cardboardgt-scenery-alberta-bridges",
)
NAME = "cardboardgt-scenery-edmonton-alberta-vfr-bridges-and-landmarks"


def check(package):
    """Returns (package folder, version, files), or stops with what is wrong."""
    definition = PROJECT / "PackageDefinitions" / f"{package}.xml"
    want = re.search(
        r'<AssetPackage [^>]*Version="([^"]+)"', definition.read_text("utf8")
    )[1]
    folder = PROJECT / "Packages" / package
    manifest = json.loads((folder / "manifest.json").read_text("utf8"))
    bad = []
    if manifest["package_version"] != want:
        bad.append(f"manifest says {manifest['package_version']}, not {want}")
    if f"VERSION {want} " not in manifest["release_notes"]["neutral"]["LastUpdate"]:
        bad.append(f"no release note for {want}")
    files = {
        p.relative_to(folder).as_posix(): p for p in folder.rglob("*") if p.is_file()
    }
    listed = {
        e["path"].lower(): e["size"]
        for e in json.loads((folder / "layout.json").read_text("utf8"))["content"]
    }
    real = {
        k.lower(): p.stat().st_size
        for k, p in files.items()
        if k not in ("layout.json", "manifest.json")
    }
    for k in sorted(listed.keys() | real.keys()):
        if listed.get(k) != real.get(k):
            bad.append(f"{k}: layout.json {listed.get(k)}, on disk {real.get(k)}")
    if not any(k.endswith("modellib.bgl") for k in real):
        bad.append("no modelLib.BGL")
    if not any(k.endswith("thumbnail.jpg") for k in real):
        bad.append("no thumbnail")
    if bad:
        sys.exit(f"{package}:\n  " + "\n  ".join(bad))
    return folder, want, files


packages = [check(p) for p in PACKAGES]
versions = {v for _, v, _ in packages}
if len(versions) > 1:
    sys.exit(f"the packages have different versions: {sorted(versions)}")
out = ROOT / "_build" / f"{NAME}-v{versions.pop()}.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for folder, version, files in packages:
        for k, p in sorted(files.items()):
            z.write(p, f"{folder.name}/{k}")
        print(f"{folder.name} {version}: {len(files)} files")
with zipfile.ZipFile(out) as z:
    if z.testzip():
        sys.exit("the zip is damaged")
print(f"{out}  {out.stat().st_size / 1e6:.1f} MB")
