# v.py CODE VIEW [wait] : a = oblique from the side, b = other side, t = from above, l = low from the side, e/f = low along the deck from each end
import json
import math
import sys
import time

D = (
    json.load(
        open(
            "D:/Code/msfs-airports-cef4/scenery-edmonton-bridges/tools/placements.json",
            encoding="utf8",
        )
    )
    if 0
    else json.load(
        open(
            "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/placements.json",
            encoding="utf8",
        )
    )
)
k = sys.argv[1].lower()
ex = D["_exclusions"][k]
ON = json.load(open("g4out.json"))
if k in ON:
    for m in D[k].values():
        for x in m:
            x[3] = (
                ON[k]["o2"] + 0.1
            )  # on the sim's ground: the measured height, not the stand-in 700 m
q = [x for m in D[k].values() for x in m][0]
pts = []
for _, a, poly in ex:
    pts += [tuple(p[:2]) for p in poly]
if "--raw" in sys.argv:
    print(q[:4], len(ex), ex[0][2][:3])
la0, lo0, alt = q[1], q[2], q[3]
if abs(pts[0][0] - la0) > 1:
    pts = [(b, a) for a, b in pts]
ky = 111300
kx = 111320 * math.cos(math.radians(la0))
P = [((lo - lo0) * kx, (la - la0) * ky) for la, lo in pts]
cx = (min(p[0] for p in P) + max(p[0] for p in P)) / 2
cy = (min(p[1] for p in P) + max(p[1] for p in P)) / 2
sxx = sum((p[0] - cx) ** 2 for p in P)
syy = sum((p[1] - cy) ** 2 for p in P)
sxy = sum((p[0] - cx) * (p[1] - cy) for p in P)
th = 0.5 * math.atan2(2 * sxy, sxx - syy)
ux, uy = math.cos(th), math.sin(th)
s = [(p[0] - cx) * ux + (p[1] - cy) * uy for p in P]
L = max(s) - min(s)
mid = (max(s) + min(s)) / 2
cx += mid * ux
cy += mid * uy
nx, ny = uy, -ux
if ny > 0:
    nx, ny = -nx, -ny  # a = seen from the south

import glob
import os

R = "D:/Code/msfs-airports/"
hi = []
lo = []
for m in D[k].values():
    for x in m:
        n = x[0].rsplit("(", 1)[1][:-1]
        F = [
            f
            for f in glob.glob(
                R
                + "scenery-alberta-vfr/PackageSources/*/modelLib/"
                + n
                + "/"
                + n
                + "*.gltf"
            )
        ]
        F = [f for f in F if "LOD0" in f.upper()] or F[:1]
        for f in F:
            g = json.load(open(f, encoding="utf8"))
            for me in g["meshes"]:
                for p in me["primitives"]:
                    a = g["accessors"][p["attributes"]["POSITION"]]
                    hi.append(x[3] + a["max"][1])
                    lo.append(x[3] + a["min"][1])
top = max(hi) if hi else alt + 8
bot = min(lo) if lo else alt

v = sys.argv[2]
d = max(60, min(L * 0.62, 700))
o = {
    "a": (nx * d, ny * d, d * 0.45),
    "b": (-nx * d * 0.8, -ny * d * 0.8, max(14, d * 0.16)),
    "t": (nx * d * 0.12, ny * d * 0.12, max(90, min(L * 0.95, 1200))),
    "l": (nx * d * 0.7, ny * d * 0.7, 6),
    "e": (-ux * (L / 2 + 45), -uy * (L / 2 + 45), 22),
    "f": (ux * (L / 2 + 45), uy * (L / 2 + 45), 22),
}.get(v, (0, 0, 0))
E = 0
if v in ("g", "h"):
    sg = -1 if v == "g" else 1
    E = sg * (L / 2 - 5)
    o = (ux * E - ux * sg * 20 + nx * 45, uy * E - uy * sg * 20 + ny * 45, 75)
wd = max(abs(-(p[0] - cx) * uy + (p[1] - cy) * ux) for p in P) * 2
if v in ("p", "q", "r"):
    cx = cy = 0
    o = {
        "p": (0, -25, 170),
        "q": (nx * 95, ny * 95, 14),
        "r": (-nx * 95, -ny * 95, 14),
    }[v]
    E = 0
if v == "shape":
    print("WIDE" if L > 350 and wd > 0.25 * L else "LINE")
    sys.exit()
f = lambda x, y: (la0 + y / ky, lo0 + x / kx)
c = f(cx + o[0], cy + o[1])
t = f(cx + ux * E, cy + uy * E)
pl = f(cx + nx * 900, cy + ny * 900)
i = f"{k}{v}{time.time():.0f}"
open("cmd.txt", "w").write(
    f"{i} {c[0]:.7f} {c[1]:.7f} {top+o[2]:.1f} {t[0]:.7f} {t[1]:.7f} {top-4:.1f} 0.8 {pl[0]:.6f} {pl[1]:.6f} {alt+900:.0f}"
)
time.sleep(float(sys.argv[3]) if len(sys.argv) > 3 else 5)
print(
    q[0],
    f"L={L:.0f} bot={bot:.1f} top={top:.1f} models={len(hi)}",
    open("ack.txt").read(),
)
