import json
import math
import re
import unicodedata

from fitb import S, W

M = json.load(open("merged.json"))
out = []
smart = lambda t: " ".join(
    (
        w
        if re.search(r"\d", w) or w in ("CN", "CP", "CPKC", "NW", "SW")
        else w.capitalize()
    )
    for w in t.split()
)
KN = {
    195774003: "Township Road over Trans-Canada Highway",
    1095437603: "16 Avenue NW over Valley Ridge Boulevard",
    1095437606: "16 Avenue NW ramp at Valley Ridge Boulevard",
    32101124: "Highway 1X over Trans-Canada Highway",
    741753694: "Footbridge near 16 Avenue NW, Bowness",
    489007436: "Ramp over Na'a Drive SW",
    517843297: "Sarcee Trail ramps at 16 Avenue NW",
    1432642779: "16 Avenue NW over Bow River",
    1352334283: "Stadium Pedestrian Bridge over 16 Avenue NW",
    432962026: "16 Avenue Overpass, North Hill",
    28256884: "Sunridge Way NE over a ramp",
    172399499: "Footbridge over CTrain Red Line, SAIT",
    750879940: "Range Road 262 over a canal",
}
REG = json.load(open("region.json"))
for i, n, D in M["sites"]:
    d = D[0]
    nm = next((x["name"] for x in D if x["name"]), "")
    if re.fullmatch(r"[\d;A]+", nm):
        nm = "Highway " + nm.split(";")[0]
    hw = next((x["hw"] for x in D), "")
    if not nm:
        nm = {"rail": "Railway bridge", "path": "Footbridge"}.get(d["kind"]) or (
            "Ramp"
            if "link" in (d["hw"] or "")
            else (
                "Deerfoot Trail"
                if d["hw"] == "motorway"
                else "Service road" if d["hw"] == "service" else "Local road"
            )
        )
    ov = ""
    for kind in ("rail", "road", "water", "path"):
        for x in d["x"]:
            if x[2] != kind:
                continue
            t = W[x[4]]["tags"]
            a = (
                t.get("name")
                or (t.get("ref") and "Highway " + t["ref"].split(";")[0])
                or ""
            )
            if a and a != nm:
                ov = a
                break
        if ov:
            break
    if (not ov or ov.lower().endswith("trail")) and d["over"]:
        a = re.sub(r"\(.*?\)", "", d["over"].split(",")[0]).strip(" -")
        if a and not re.search("WATERCOURSE|UNKNOWN", a) and len(a) < 34:
            ov = smart(a)
    m = re.match(r"(\d+[A-Z]?):\d+ ", ov)
    if m:
        ov = "Highway " + m[1]
    if re.match(r"Ramp \d", ov):
        ov = "a ramp"
    if re.match(r"(Highway 201|201)$", ov):
        ov = "Stoney Trail"
    if ov == nm:
        ov = "a road"
    if not ov:
        ov = {"rail": "railway", "road": "road", "water": "creek"}.get(
            (d["x"] or [[0, 0, ""]])[0][2], ""
        )
    t = KN.get(d["way"]) or nm + (" over " + ov if ov else "")
    slug = (
        re.sub(
            "[^a-z0-9]+",
            "_",
            unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower(),
        )
        .strip("_")[:44]
        .strip("_")
    )
    la, lo = S[i]["c"]
    for x in D:
        x.pop("LO", 0)
        x["type"] = x["type"] or ""
    b = D[0]["nodes"]
    az = (
        math.degrees(math.atan2((b[-1][1] - b[0][1]) * 0.6, b[-1][0] - b[0][0])) + 50
    ) % 360
    out.append(
        dict(
            code="Z%d" % n,
            title=t.replace("&", "and"),
            model="br_z%d_%s" % (n, slug),
            centre=[round(la, 6), round(lo, 6)],
            region=REG,
            km=S[i]["R"],
            az=round(az),
            decks=D,
        )
    )
p = "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/plain_bridges.json"
old = [r for r in json.load(open(p, encoding="utf-8")) if r["region"] != REG]
assert not {r["code"] for r in old} & {r["code"] for r in out}
new = out
out = old + out
open(p, "w", encoding="utf-8", newline="\n").write(
    "[\n"
    + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in out)
    + "\n]\n"
)
out = new
import os

print(len(out), os.path.getsize(p))
json.dump(M["skip"], open("skip.json", "w"))
print("\n".join(r["code"] + " " + r["title"] for r in out))
