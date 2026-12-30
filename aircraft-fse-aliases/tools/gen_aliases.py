"""Generate the FSEconomy alias presets and the package definition.

Each alias is a preset that merges into a stock MSFS 2024 plane. It copies the
stock preset's (small) files, then changes the title to one FSEconomy
recognizes, the tank sizes to FSEconomy's, and, where the range would come out
more than 20% short, the fuel flow.

The stock files come from DevMode's VFS projection (DevMode > Tools > Virtual
File System > start the projection), or a copy of it given with --stock.

    uv run --with pillow python tools/gen_aliases.py [--stock DIR]
"""

import argparse
import html
import os
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FSE = ROOT.parent / "docs" / "fse"
PKG = "cardboardgt-aircraft-fse-aliases"
VERSION = "0.1.0"
VFS = (
    Path(os.environ.get("LOCALAPPDATA", ""))
    / "Packages/Microsoft.Limitless_8wekyb3d8bbwe/LocalState/VFSProjection"
    / "simobjects/airplanes"
)

# stock folder: (streamed package, stock preset, plane's name, cruise ktas,
#                gal/hr from the plane's ui_fuel_burn_rate,
#                {FSE tank slot: stock tank})
PLANES = {
    "asobo_bonanza_g36": (
        "fs24-asobo-aircraft-bonanza-g36", "asobo/bonanza", "Bonanza G36",
        176, 100 / 6, {"LMain": "LeftMain", "RMain": "RightMain"}),
    "asobo_c152": (
        "fs24-asobo-aircraft-c152", "asobo/cessna_c152", "Cessna 152",
        107, 40 / 6, {"LMain": "LeftMain", "RMain": "RightMain"}),
    "asobo_c172sp_g1000": (
        "fs24-asobo-aircraft-c172sp-as1000", "asobo/c172sp_avionics_passengers",
        "Cessna 172SP G1000",
        124, 54 / 6, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "asobo_c208b": (
        "fs24-asobo-aircraft-208b-grand-caravan-ex", "asobo/c208b_passengers",
        "Cessna 208B Grand Caravan",
        185, 400 / 6.7, {"LMain": "LeftFuelTank", "RMain": "RightFuelTank"}),
    "asobo_cj4": (
        "fs24-asobo-aircraft-cj4", "asobo/cj4", "Citation CJ4",
        451, 1260 / 6.7, {"LMain": "LeftWingTank", "RMain": "RightWingTank"}),
    "asobo_ctsl": (
        "fs24-asobo-aircraft-flightdesignct", "asobo/flightdesign_ctsl",
        "Flight Design CTSL",
        120, 22 / 6, {"LMain": "TankLeft", "RMain": "TankRight"}),
    "asobo_da40ng": (
        "fs24-asobo-aircraft-da40-ng", "asobo/da40ng", "DA40 NG",
        130, 34 / 6.7, {"LMain": "main_tank_1", "RMain": "main_tank_2"}),
    "asobo_da62": (
        "fs24-asobo-aircraft-da62", "asobo/da62_passengers", "DA62",
        171, 79 / 6.7, {"LMain": "LeftInner", "RMain": "RightInner",
                        "LAux": "LeftAux", "RAux": "RightAux"}),
    "asobo_kingair350": (
        "fs24-asobo-aircraft-kingair350", "asobo/kingair350", "King Air 350i",
        300, 450 / 6.7, {"LAux": "aux_tank_1", "LMain": "main_tank_1",
                         "RMain": "main_tank_2", "RAux": "aux_tank_2"}),
    "asobo_tbm930": (
        "fs24-asobo-aircraft-tbm930", "asobo/tbm930_passengers", "TBM 930",
        330, 248 / 6.7, {"LMain": "LeftMain", "RMain": "RightMain"}),
    "asobo_xcub": (
        "fs24-asobo-aircraft-xcub", "asobo/xcub_passengers", "XCub",
        126, 40 / 6, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "blackbirdsims_dhc2": (
        "fs24-microsoft-aircraft-dhc2", "milviz/dhc2_wheels_passenger_radios",
        "DHC-2 Beaver",
        109, 150 / 6, {"Center1": "front_tank", "Center2": "center_tank",
                       "Center3": "rear_tank"}),
    "microsoft_c185f_skywagon": (
        "fs24-microsoft-aircraft-c185f-skywagon",
        "microsoft/185f skywagon standard", "Cessna 185F Skywagon",
        147, 109 / 6, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "microsoft_c400_corvalis": (
        "fs24-microsoft-aircraft-c400-corvalis", "microsoft/c400_corvalis",
        "C400 Corvalis TT",
        235, 166 / 6, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "microsoft_pa28_236_dakota": (
        "fs24-microsoft-aircraft-pa28-236-dakota", "microsoft/std",
        "PA-28-236 Dakota",
        142, 107 / 6, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "microsoft_pc12_ngx": (
        "fs24-microsoft-aircraft-pc12-ngx", "microsoft/pc12-ngx_passenger",
        "PC-12 NGX",
        290, 344 / 6.7, {"LMain": "LeftTank", "RMain": "RightTank"}),
    "microsoft_r66": (
        "fs24-microsoft-aircraft-r66", "microsoft/r66_passenger", "R66",
        110, 155 / 6.7, {"Center1": "Tank"}),
}  # fmt: skip

# preset folder, stock folder, FSE model, title (must be one of its aliases)
ALIASES = [
    ("fse_c210", "asobo_bonanza_g36", "Cessna 210 Centurion", "Cessna 210"),
    ("fse_m20j", "asobo_bonanza_g36", "Mooney M20 Juliet", "Mooney M20 Juliet"),
    ("fse_pa32", "asobo_bonanza_g36", "Piper PA-32 Cherokee Six/ Saratoga",
     "Piper PA-32 Saratoga"),
    ("fse_sr22", "asobo_bonanza_g36", "Cirrus SR22 G2", "SR22 G2"),
    ("fse_c162", "asobo_c152", "Cessna 162 Skycatcher", "Cessna 162 Skycatcher"),
    ("fse_c177", "asobo_c172sp_g1000", "Cessna 177 Cardinal",
     "Cessna 177 Cardinal"),
    ("fse_kodiak", "asobo_c208b", "Quest Kodiak", "Quest Kodiak"),
    ("fse_c550", "asobo_cj4", "Cessna Citation II", "Cessna Citation II"),
    ("fse_e55p", "asobo_cj4", "Embraer Phenom 300", "Embraer Phenom 300"),
    ("fse_pa38", "asobo_ctsl", "Piper PA-38 Tomahawk", "Piper Tomahawk"),
    ("fse_da40d", "asobo_da40ng", "Diamond DA40D DiamondStar", "DA40D"),
    ("fse_da42", "asobo_da62", "Diamond DA42 Twin Star", "Diamond DA42"),
    ("fse_b300", "asobo_kingair350", "Beechcraft King Air 300", "King Air 300"),
    ("fse_pa42", "asobo_kingair350", "Piper PA-42-1000 Cheyenne 400",
     "Piper Cheyenne 400"),
    ("fse_tbm850", "asobo_tbm930", "Socata TBM 850", "Socata TBM850"),
    ("fse_a1", "asobo_xcub", "Aviat A-1 Husky", "Aviat A-1 Husky"),
    ("fse_l19", "asobo_xcub", "Cessna L-19/O-1 Birddog", "BirdDog"),
    ("fse_dhc3", "blackbirdsims_dhc2", "DeHavilland DHC-3 Otter", "DHC-3 Otter"),
    ("fse_c195", "microsoft_c185f_skywagon", "Cessna 195", "Cessna 195"),
    ("fse_lnc4", "microsoft_c400_corvalis", "Lancair IV-P", "Lancair IV-P"),
    ("fse_pa28_warrior", "microsoft_pa28_236_dakota", "Piper PA-28 Warrior",
     "Piper Warrior"),
    ("fse_pa28_arrow", "microsoft_pa28_236_dakota", "Piper PA-28 Arrow",
     "PA-28 Arrow"),
    ("fse_tbm700", "microsoft_pc12_ngx", "Socata TBM 700", "TBM 700"),
    ("fse_b206", "microsoft_r66", "Bell 206B", "Bell 206B"),
]  # fmt: skip

CFGS = ("ai aircraft attached_objects cameras cockpit engines flight_model "
        "flight_performance gameplay reference_points systems").split()  # fmt: skip
MERGE = "[MODULAR_MERGE]\nauto = 1\n"
SLOTS = ("Ext1 LTip LAux LMain Center1 Center2 Center3 RMain RAux RTip "
         "Ext2").split()  # fmt: skip


def read(p):
    return p.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")


def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def fse_models():
    text = read(FSE / "aircraft-configs.xml")
    out = {}
    for block in re.findall(r"<AircraftConfig>(.*?)</AircraftConfig>", text, re.S):
        d = {k: html.unescape(v) for k, v in re.findall(r"<(\w+)>(.*?)</\1>", block)}
        out[d["MakeModel"]] = d
    return out


def fse_aliases():
    text = (FSE / "aliases.xml").read_text(encoding="cp1252", errors="replace")
    out = {}
    for block in re.findall(r"<AircraftAliases>(.*?)</AircraftAliases>", text, re.S):
        model = html.unescape(re.search(r"<MakeModel>(.*?)</MakeModel>", block)[1])
        for a in re.findall(r"<Alias>(.*?)</Alias>", block, re.S):
            out.setdefault(html.unescape(a), set()).add(model)
    return out


def tank_lines(stock, slots, sizes):
    """The stock tank lines with their capacities changed, and the section."""
    want = {tank: sizes[slot] for slot, tank in slots.items()}
    for f in sorted(stock.rglob("flight_model.cfg")):
        if "presets" in f.relative_to(stock).parts:
            continue
        new, old = [], {}
        for line in read(f).splitlines():
            m = re.match(r"\s*Tank\.\d+\s*=\s*Name:\s*(\w+)", line, re.I)
            if m and m[1] in want:
                old[m[1]] = float(re.search(r"#\s*Capacity:\s*([\d.]+)", line)[1])
                line = re.sub(
                    r"(#\s*Capacity:\s*)[\d.]+", rf"\g<1>{want[m[1]]:g}", line
                )
                if set(slots) == {"Center1"}:
                    # The R66's is 0.6 ft left of centre, so the sim calls it
                    # the left main tank, and FSE looks for a centre one.
                    line = re.sub(
                        r"(#\s*Position:[^,#]+,)[^,#]+,", r"\g<1> 0,", line
                    )
                new.append(re.sub(r"[ \t]+#", " #", line).rstrip())
                continue
            m = re.match(r"\s*(\w+)\s*=\s*([^;]+)", line)
            if m and m[1] in want and m[2].count(",") == 4:
                v = [x.strip() for x in m[2].split(",")]
                old[m[1]] = float(v[3])
                v[3] = f"{want[m[1]]:g}"
                new.append(f"{m[1]} = {', '.join(v)}")
        if new:
            assert len(new) == len(want), (stock.name, old, want)
            section = "[FUEL_SYSTEM]" if new[0].lower().startswith("tank") else "[FUEL]"
            return section, new, old
    raise SystemExit(f"{stock.name}: tanks not found")


def stock_scalar(stock):
    for f in sorted(stock.rglob("engines.cfg")):
        if "presets" in f.relative_to(stock).parts:
            continue
        m = re.search(r"^\s*fuel_flow_scalar\s*=\s*([\d.]+)", read(f), re.M | re.I)
        if m:
            return float(m[1])
    raise SystemExit(f"{stock.name}: fuel_flow_scalar not found")


def card(path, size, name, plane):
    """A plain title card. The stock pictures show a different variant."""
    w, h = size
    im = Image.new("RGB", size, (24, 42, 62))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - h // 24, w, h], fill=(232, 168, 56))

    def text(y, s, px, fill):
        font = ImageFont.truetype("arialbd.ttf", px)
        while d.textlength(s, font=font) > w * 0.9:
            px -= 1
            font = ImageFont.truetype("arialbd.ttf", px)
        d.text((w * 0.05, y), s, font=font, fill=fill)

    text(h * 0.14, "FSEconomy", h // 9, (232, 168, 56))
    text(h * 0.34, name, h // 5, (255, 255, 255))
    text(h * 0.66, f"flown on the {plane}", h // 9, (176, 196, 214))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)


def make(preset, folder, model, title, stockroot, fse, aliases):
    pkg, base, plane, kt, gph, slots = PLANES[folder]
    assert aliases.get(title) == {model}, (title, aliases.get(title))
    d = fse[model]
    sizes = {s: float(d[s]) for s in SLOTS if float(d.get(s) or 0)}
    assert set(sizes) == set(slots), (model, sizes, slots)
    stock = stockroot / folder
    src = stock / "presets" / base
    dst = ROOT / "PackageSources/SimObjects/Airplanes" / folder / "presets"
    dst = dst / "cardboardgt" / preset

    for f in src.rglob("*"):
        rel = f.relative_to(src)
        if f.is_file() and rel.parts[0] not in ("thumbnail", "config"):
            if rel.suffix.lower() != ".png":
                body = read(f)
                if not body.strip():  # the TBM's panel.xml
                    body = '<PlaneHTMLConfig AutoMerge="1">\n</PlaneHTMLConfig>'
                write(dst / rel, body)
    cfg = {c: MERGE for c in CFGS}
    for f in (src / "config").glob("*.cfg"):
        cfg[f.stem.lower()] = read(f)

    gal = sum(sizes.values())
    target = gal / float(d["GPH"]) * float(d["CruiseSpeed"])
    rng = gal / gph * kt
    scale = 1.0
    if rng < 0.8 * target:
        scale = round(rng / target, 2)
        rng, gph = rng / scale, gph * scale
        old = stock_scalar(stock)
        cfg["engines"] = (
            cfg["engines"].rstrip()
            + "\n\n[GENERALENGINEDATA]\n"
            + f"fuel_flow_scalar = {old * scale:.3g}"
            + f"  ; was {old:g}, to match FSEconomy's range\n"
        )

    section, lines, old = tank_lines(stock, slots, sizes)
    cfg["flight_model"] = (
        cfg["flight_model"].rstrip()
        + f"\n\n; tank sizes to match FSEconomy's {model}\n{section}\n"
        + "\n".join(lines)
        + "\n"
    )

    fuel = 6.7 if d["FuelType"] == "1" else 6
    ac = cfg["aircraft"]
    for key in ("title", "ui_variation", "ui_additional_information", "ui_type",
                "isUserSelectable"):  # fmt: skip
        ac = re.sub(rf"^\s*{key}\s*=.*\n?", "", ac, flags=re.M | re.I)
    ac = ac.replace(
        "[FLTSIM.0]\n",
        "[FLTSIM.0]\n"
        f'title = "{title}" ; must match an existing FSE alias\n'
        f'ui_variation = "FSE {model}" ; what it will show as on the Variant screen\n'
        f'ui_additional_information = "{model} in FSEconomy"\n'
        f'short_description = "{model} (in FSEconomy)"\n'
        f"description = \"FSEconomy thinks this {plane} is a '{model}'. "
        'Configured by Cardboard GT."\n'
        f"ui_max_range = {rng:.0f} ; NM\n"
        f"ui_autonomy = {gal / gph:.1f} ; Hrs\n"
        f"ui_fuel_burn_rate = {gph * fuel:.0f} ; lbs/hr\n"
        "isUserSelectable = 1\n",
        1,
    )
    assert "title =" in ac, preset
    cfg["aircraft"] = ac
    for name, text in cfg.items():
        write(dst / "config" / f"{name}.cfg", text)

    for name, size in (("thumbnail", (720, 344)), ("thumbnail_button", (830, 260)),
                       ("thumbnail_variation", (660, 300))):  # fmt: skip
        card(dst / "thumbnail" / f"{name}.png", size, model, plane)
    return dict(preset=preset, folder=folder, pkg=pkg, plane=plane, model=model,
                title=title, sizes=sizes, old=old, slots=slots, kt=kt,
                fkt=float(d["CruiseSpeed"]), scale=scale, rng=rng,
                target=target)  # fmt: skip


def package(rows):
    deps = "".join(
        f'\t\t<Dependency Version="0.1.0">\n\t\t\t<Name>{p}</Name>\n\t\t</Dependency>\n'
        for p in sorted({r["pkg"] for r in rows})
    )
    groups = ""
    for folder in sorted({r["folder"] for r in rows}):
        # The builder leaves these folders out unless they are listed.
        base = ROOT / "PackageSources/SimObjects/Airplanes" / folder
        files = "".join(
            f"\t\t\t\t\t<File>{str(f.relative_to(base)).replace('/', chr(92))}</File>\n"
            for f in sorted(base.rglob("*"))
            if f.is_file() and f.parent.name in ("thumbnail", "checklist", "input")
        )
        groups += f"""\t\t<AssetGroup Name="fse-{folder.replace("_", "-")}">
\t\t\t<Type Version="0">ModularSimObject</Type>
\t\t\t<Flags>
\t\t\t\t<FSXCompatibility>false</FSXCompatibility>
\t\t\t</Flags>
\t\t\t<AssetDir>PackageSources\\SimObjects\\Airplanes\\{folder}\\</AssetDir>
\t\t\t<OutputDir>SimObjects\\Airplanes\\{folder}\\</OutputDir>
\t\t\t<Config>
\t\t\t\t<Extras>
{files}\t\t\t\t</Extras>
\t\t\t</Config>
\t\t</AssetGroup>
"""
    write(ROOT / "PackageDefinitions" / f"{PKG}.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<AssetPackage ReleaseNotes="PackageDefinitions\\{PKG}\\ReleaseNotes.xml" Version="{VERSION}">
\t<ItemSettings>
\t\t<ContentType>AIRCRAFT</ContentType>
\t\t<Title>FSEconomy Aliases</Title>
\t\t<Manufacturer>Various</Manufacturer>
\t\t<Creator>Cardboard GT</Creator>
\t</ItemSettings>
\t<Flags>
\t\t<VisibleInStore>false</VisibleInStore>
\t\t<CanBeReferenced>false</CanBeReferenced>
\t</Flags>
\t<Dependencies>
{deps}\t</Dependencies>
\t<PackageOrderHint>CUSTOM_SIMOBJECTS</PackageOrderHint>
\t<AssetGroups>
\t\t<AssetGroup Name="ContentInfo">
\t\t\t<Type Version="0">ContentInfo</Type>
\t\t\t<Flags>
\t\t\t\t<FSXCompatibility>false</FSXCompatibility>
\t\t\t</Flags>
\t\t\t<AssetDir>PackageDefinitions\\{PKG}\\ContentInfo\\</AssetDir>
\t\t\t<OutputDir>ContentInfo\\{PKG}\\</OutputDir>
\t\t</AssetGroup>
{groups}\t</AssetGroups>
</AssetPackage>""")  # fmt: skip
    write(ROOT / "airplane-fse-aliases.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<Project Version="2" Name="airplane-FSE-aliases" FolderName="Packages" MetadataFolderName="PackagesMetadata">
\t<OutputDirectory>.</OutputDirectory>
\t<TemporaryOutputDirectory>_PackageInt</TemporaryOutputDirectory>
\t<Packages>
\t\t<Package>PackageDefinitions\\{PKG}.xml</Package>
\t</Packages>
\t<PublishingGroups/>
</Project>""")  # fmt: skip
    notes = ROOT / "PackageDefinitions" / PKG / "ReleaseNotes.xml"
    if not notes.exists():
        write(notes, f"""<ReleaseNotes>
\t<ReleaseNote Version="{VERSION}" Date="2026-12-30">- first version: {len(rows)} FSEconomy aliases on stock planes</ReleaseNote>
</ReleaseNotes>""")  # fmt: skip
    for f in (ROOT / f"PackageDefinitions/{PKG}.xml", ROOT / "airplane-fse-aliases.xml"):
        ET.parse(f)
    thumb = Image.new("RGB", (412, 170))
    tmp = ROOT / "PackageDefinitions" / PKG / "ContentInfo" / "thumbnail.png"
    card(tmp, thumb.size, f"{len(rows)} aliases", "stock planes")
    Image.open(tmp).save(tmp.with_suffix(".jpg"), quality=90)
    tmp.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--stock", type=Path, default=VFS)
    args = ap.parse_args()
    fse, aliases = fse_models(), fse_aliases()
    out = ROOT / "PackageSources/SimObjects/Airplanes"
    if out.exists():
        shutil.rmtree(out)
    rows = [make(*a, args.stock, fse, aliases) for a in ALIASES]
    package(rows)
    for r in rows:
        tanks = " ".join(
            f"{s}={r['old'][r['slots'][s]]:g}->{v:g}" for s, v in r["sizes"].items()
        )
        print(f"| {r['model']} | `{r['title']}` | {r['plane']} | {tanks} | "
              f"{r['fkt']:.0f} / {r['kt']} | {r['target']:.0f} / {r['rng']:.0f} | "
              f"{r['scale']:g} |")  # fmt: skip


if __name__ == "__main__":
    main()
