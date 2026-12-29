import collections
import glob
import json
import math
import os
import re

R = "D:/Code/msfs-airports/scenery-edmonton-bridges/"
D = json.load(open(R + "tools/placements.json", encoding="utf8"))
try:
    import numpy as np
except ImportError:
    raise SystemExit("no numpy")
T = {5126: "<f4", 5125: "<u4", 5123: "<u2", 5121: "u1", 5120: "i1", 5122: "<i2"}
N = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
allf = collections.defaultdict(list)
for f in glob.glob(
    R + "../scenery-*/PackageSources/modelLib/**/*.gltf", recursive=True
):
    allf[re.sub(r"_LOD\d+$", "", os.path.basename(f)[:-5])].append(f)
mats = collections.Counter()
out = []


def acc(g, B, i):
    a = g["accessors"][i]
    v = g["bufferViews"][a["bufferView"]]
    n = N[a["type"]]
    dt = np.dtype(T[a["componentType"]])
    o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    st = v.get("byteStride", 0) or n * dt.itemsize
    raw = np.frombuffer(B[v["buffer"]], np.uint8)
    idx = o + np.arange(a["count"])[:, None] * st + np.arange(n * dt.itemsize)
    return raw[idx].copy().view(dt).reshape(-1, n)


for k in D:
    if k[0] == "_":
        continue
    w = []
    for m in D[k].values():
        for x in m:
            nm = x[0].rsplit("(", 1)[1][:-1]
            F = sorted(allf.get(nm, []))
            F = [f for f in F if "LOD0" in f] or F[:1]
            for f in F[:1]:
                g = json.load(open(f, encoding="utf8"))
                B = [
                    open(os.path.join(os.path.dirname(f), b["uri"]), "rb").read()
                    for b in g["buffers"]
                ]
                for me in g["meshes"]:
                    for p in me["primitives"]:
                        mt = (
                            g["materials"][p["material"]]["name"]
                            if "material" in p
                            else "-"
                        )
                        mats[mt] += 1
                        if mt != "bridge_palette":
                            continue
                        P = acc(g, B, p["attributes"]["POSITION"]).astype(float)
                        I = acc(g, B, p["indices"]).reshape(-1, 3).astype(int)
                        U = acc(g, B, p["attributes"]["TEXCOORD_0"])[:, 0]
                        I = I[np.isin((U[I[:, 0]] * 64).astype(int), (37, 38))]
                        t = P[I]
                        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
                        a = np.linalg.norm(n, axis=1) / 2
                        ny = np.abs(n[:, 1]) / (2 * a + 1e-9)
                        sl = np.sqrt(np.maximum(0, 1 - ny**2)) / np.maximum(ny, 1e-6)
                        q = (a > 4) & (sl > 0.13) & (sl < 2.5)
                        dy = np.ptp(t[:, :, 1], axis=1)
                        if q.any():
                            j = int(np.argmax(np.where(q, dy, 0)))
                            c = t[j].mean(0)
                            w.append(
                                (
                                    round(float(a[q].sum())),
                                    round(float(sl[q].max()), 2),
                                    round(float(dy[q].max()), 1),
                                    mt,
                                    nm,
                                    c.round(0).tolist(),
                                    x[1:5],
                                )
                            )
    if w:
        z = max(w, key=lambda z: z[2])
        out.append(
            (k, sum(y[0] for y in w), max(y[1] for y in w), z[2], z[4], z[5], z[6])
        )
print(mats.most_common(40))
out.sort(key=lambda z: -z[3])
print(len(out))
for o in out[:70]:
    print(*o)
