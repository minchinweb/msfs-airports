import csv
import json
import math
import os
import re
import sys

import numpy as np
from pyproj import Transformer
from shapely.geometry import LineString, Point

T = Transformer.from_crs(4326, 3979, always_xy=True)
S = json.load(open("sites.json"))
AB = {}
for r in csv.DictReader(
    open("../ab/Structure-Export.csv", encoding="utf-8-sig", errors="replace")
):
    k = r["FILE_NUMBER"].lstrip("0") + "-" + r["STRUCTURE_NUMBER"]
    if (
        k not in AB
        and r["NOMINAL_BRIDGE_LENGTH"]
        or "BRIDGE" in r["STRUCTURE_TYPE"]
        and k not in AB
    ):
        AB[k] = r
W = {}
for f in os.listdir("../osm"):
    if f.endswith(".json"):
        for e in json.load(open("../osm/" + f))["elements"]:
            if e.get("geometry") and e["type"] == "way":
                W[e["id"]] = dict(
                    tags=e.get("tags", {}),
                    n=[(p["lat"], p["lon"]) for p in e["geometry"] if p],
                )
for g_ in json.load(open("joined.json")):
    W.pop(g_, None)
for e in json.load(open("../osm/" + json.load(open("main.json"))))["elements"]:
    if e.get("geometry") and e["type"] == "way":
        W[e["id"]] = dict(
            tags=e.get("tags", {}), n=[(p["lat"], p["lon"]) for p in e["geometry"] if p]
        )
NOFULL = set()
OSML = {
    271678267,
    1357857685,
    1352334286,
    172399499,
    10550799,
    23212352,
    1357857630,
    432962026,
    635528556,
}  # the longer run is a building, trees or the next span
NOAB = {10550799}  # the record is the old truss beside it
num = lambda v: float(v) if v not in ("", None) else 0.0
PATHK = {"footway", "cycleway", "path", "steps", "track", "bridleway", "pedestrian"}


def fit(i):
    s = S[i]
    la0, lo0 = s["c"]
    kx = 111320 * math.cos(math.radians(la0))
    kz = 111290.0
    xy = lambda p: ((p[1] - lo0) * kx, (p[0] - la0) * kz)
    ll = lambda x, z: (z / kz + la0, x / kx + lo0)
    near = {
        k: LineString([xy(p) for p in w["n"]])
        for k, w in W.items()
        if len(w["n"]) > 1
        and any(
            abs(p[0] - la0) < 0.006 and abs(p[1] - lo0) < 0.01
            for p in w["n"][:: max(1, len(w["n"]) // 40)]
        )
    }
    fn = f"lid/{i}.npz"
    Z = np.load(fn) if os.path.exists(fn) else None
    if Z is not None:
        ds, dt, x0, y0 = Z["dsm"], Z["dtm"], float(Z["x0"]), float(Z["y0"])

    def grid(g, X, Y):
        a, o = zip(*[ll(x, z) for x, z in zip(np.ravel(X), np.ravel(Y))])
        px, py = T.transform(o, a)
        c = np.floor(np.array(px) - x0).astype(int)
        r = np.floor(y0 - np.array(py)).astype(int)
        ok = (c >= 0) & (r >= 0) & (c < g.shape[1]) & (r < g.shape[0])
        v = np.full(len(c), np.nan)
        v[ok] = g[r[ok], c[ok]]
        return v.reshape(np.shape(X))

    out = []
    used = set()
    order = sorted(
        s["ways"], key=lambda w: ({"road": 0, "rail": 1, "path": 2}[w["k"]], -w["L"])
    )
    for w in order:
        if w["id"] in used:
            continue
        used.add(w["id"])
        o = W[w["id"]]
        tg = o["tags"]
        P = [xy(p) for p in o["n"]]
        LO = LineString(P).length
        # Alberta record
        mid = LineString(P).interpolate(0.5, normalized=True)
        best = None
        for a in s["ab"]:
            r = AB.get(a.lstrip("0"))
            if not r or num(r["NOMINAL_BRIDGE_LENGTH"]) < 5:
                continue
            q = xy((num(r["LATITUDE"]), num(r["LONGITUDE"])))
            d = mid.distance(Point(q))
            la = num(r["NOMINAL_BRIDGE_LENGTH"])
            wd = num(r["GROSS_DECK_WIDTH"])
            if (
                w["k"] == "path"
                and wd > 6.5
                or w["k"] != "path"
                and 0 < wd < 4.5
                or w["k"] == "rail"
            ):
                continue
            if abs(la - LO) > max(18, 0.5 * LO):
                continue
            sc = d + 2 * abs(la - LO)
            if d < max(140, 0.8 * la) and (best is None or sc < best[0]):
                best = (sc, a, la)
        if w["id"] in NOAB:
            best = None
        a = best and best[1]
        r = AB.get(a.lstrip("0")) if a else None
        LA = best[2] if best else None

        # chain
        def ext(P, need):
            got = 0
            cur = w["id"]
            seen = {cur}
            P = list(P)
            while got < need:
                p, q = P[-1], P[-2]
                u = (p[0] - q[0], p[1] - q[1])
                lu = math.hypot(*u)
                b = None
                for k, g in near.items():
                    if k in seen:
                        continue
                    kd = W[k]["tags"]
                    same = (
                        ("railway" in kd) == (w["k"] == "rail")
                        and "waterway" not in kd
                        and not ((kd.get("highway") in PATHK) != (w["k"] == "path"))
                    )
                    if not same:
                        continue
                    c = list(g.coords)
                    for e in (0, 1):
                        z = c if e == 0 else c[::-1]
                        if math.dist(z[0], p) < 1.0:
                            v = (z[1][0] - z[0][0], z[1][1] - z[0][1])
                            cs = (v[0] * u[0] + v[1] * u[1]) / (
                                math.hypot(*v) * lu + 1e-9
                            )
                            if cs > 0.7 and (b is None or cs > b[0]):
                                b = (cs, k, z)
                if not b:
                    P.append(
                        (
                            p[0] + u[0] / lu * (need - got + 1),
                            p[1] + u[1] / lu * (need - got + 1),
                        )
                    )
                    break
                seen.add(b[1])
                chain.add(b[1])
                for z in b[2][1:]:
                    got += math.dist(P[-1], z)
                    P.append(z)
            return P

        chain = set()
        N = len(P)
        P = ext(P, 165)
        P = ext(P[::-1], 165)[::-1]
        ax = LineString(P)
        a0 = ax.project(Point(xy(o["n"][0])))
        a1 = a0 + LO

        def at(q):
            p = ax.interpolate(q)
            b = ax.interpolate(min(q + 1, ax.length))
            c = ax.interpolate(max(q - 1, 0))
            u = (b.x - c.x, b.y - c.y)
            l = math.hypot(*u) or 1.0
            return p.x, p.y, u[0] / l, u[1] / l

        def samp(g, ss, tt):
            A = [at(q) for q in ss]
            return grid(
                g,
                np.array([[x - uy * t for t in tt] for x, y, ux, uy in A]),
                np.array([[y + ux * t for t in tt] for x, y, ux, uy in A]),
            )  # t>0 is to the left

        typ = (r or {}).get("UNIQUE_SPAN_TYPES", "") if r else ""
        flags = []
        L = LA or LO
        m = (a0 + a1) / 2
        lid = Z is not None
        k = w["k"]
        WA = num(r["GROSS_DECK_WIDTH"]) if r else 0
        lanes = int(num(re.sub("[^0-9].*", "", tg.get("lanes", "")))) or (
            2 if not tg.get("oneway") == "yes" else 2
        )
        if tg.get("highway", "").endswith("_link"):
            lanes = int(num(re.sub("[^0-9].*", "", tg.get("lanes", "")))) or 1
        dfl = {"rail": 5.0, "path": 3.6}.get(k) or max(
            8.6 if lanes < 3 else 0, lanes * 3.7 + 2.6
        )
        if (
            k == "road"
            and tg.get("highway") in ("unclassified", "track", "service", "residential")
            and not r
        ):
            dfl = 8.4
        if lid:
            xw = 70 if k == "road" and LO < 150 else 30
            ss = np.arange(max(0, a0 - xw), min(ax.length, a1 + xw), 1.0)
            h = np.nanmedian(samp(ds, ss, [-1, 0, 1]) - samp(dt, ss, [-1, 0, 1]), 1)
            up = np.nan_to_num(h) > 0.8
            idx = np.where(up)[0]
            run = None
            if len(idx):
                gr = np.split(idx, np.where(np.diff(idx) > 4)[0] + 1)
                g = max(gr, key=len)
                run = (ss[g[0]], ss[g[-1]] + 1)
            if np.isfinite(h).mean() < 0.5:
                lid = False
                flags.append("nolid")
            elif run is None or run[1] - run[0] < 0.35 * L:
                flags.append("LiDAR shows no deck")
            else:
                lr = run[1] - run[0]
                if 0.6 < lr / L < 1.5 and abs((run[0] + run[1]) / 2 - m) < 0.35 * L:
                    m = (run[0] + run[1]) / 2
                    if not LA:
                        L = max(lr, 0.8 * LO)
                else:
                    flags.append("run %.0f vs %.0f" % (lr, L))
        if w["id"] in OSML:
            L = LO
            m = (a0 + a1) / 2
        s0, s1 = m - L / 2, m + L / 2
        if lid and LA and LO > 1.12 * L:
            f = lambda q: float(
                np.nanmedian(samp(ds, [q - 1, q, q + 1], [-1, 0, 1]))
                - np.nanmedian(samp(dt, [q - 1, q, q + 1], [-1, 0, 1]))
            )
            if max(f(s0 - 3), f(s1 + 3)) > 1.5:
                L = LO
                m = (a0 + a1) / 2
                s0, s1 = a0, a1
                flags.append("L=OSM")
        if s0 < 40 or s1 > ax.length - 40:
            flags.append("short chain")
        full = False
        if (
            lid
            and k == "road"
            and w["id"] not in NOFULL
            and run
            and L + 12 < run[1] - run[0] < 3 * L + 10
            and LO < 150
        ):
            e = lambda a_, b_: float(
                np.nanmedian(
                    samp(ds, np.arange(a_, b_), [-1, 0, 1])
                    - samp(dt, np.arange(a_, b_), [-1, 0, 1])
                )
            )
            if (
                max(e(s0 - 7, s0 - 3), e(s1 + 3, s1 + 7)) > 2.8
                and tg.get("highway") != "motorway"
            ):
                L = run[1] - run[0]
                m = (run[0] + run[1]) / 2
                s0, s1 = run
                full = True
                flags.append("L=run")
        lo, hi = -(WA or dfl) / 2, (WA or dfl) / 2
        lev = [0.1, 0.1, 0.1]
        prof = []
        if lid:
            tt = np.arange(-34, 34.1, 0.5)
            truss = "TH" in typ or "PT" in typ.split() or k == "rail" and "TH" in typ
            gnd = lambda q: float(np.nanmedian(samp(dt, [q - 2, q, q + 2], [-1, 0, 1])))
            g0, g1 = gnd(s0 - 6), gnd(s1 + 6)
            if "LiDAR shows no deck" in flags or truss:
                c = np.array([0, (g1 - g0) / L, g0])
                lv = lambda q: g0 + (g1 - g0) * (q - s0) / L
            else:
                q = np.arange(s0 + 1, s1 - 1, 1.5)
                y = np.nanpercentile(
                    samp(ds, q, [-1.5, -0.75, 0, 0.75, 1.5]), 40, axis=1
                )
                ok = np.isfinite(y)
                c = None
                for _ in range(6):
                    if ok.sum() < 6:
                        break
                    c = np.polyfit(q[ok] - m, y[ok], 2 if L > 25 else 1)
                    res = y - np.polyval(c, q - m)
                    ok = np.isfinite(y) & (res < 0.35) & (res > -0.8)
                g = np.array([(g1 - g0) / L, (g0 + g1) / 2])
                if c is None:
                    c = g
                    flags.append("no fit")
                e = [float(np.polyval(c, v)) for v in (-L / 2, 0, L / 2)]
                if (
                    abs(e[1] - (e[0] + e[2]) / 2) > (0.035 if full else 0.012) * L + 0.3
                    or abs(e[2] - e[0]) / L > 0.09
                ):
                    c = g
                    flags.append("bad fit")
                lv = lambda q, c=c: float(np.polyval(c, q - m))
                if abs(lv(s0) - g0) > 2.5 or abs(lv(s1) - g1) > 2.5:
                    flags.append("ends off %.1f %.1f" % (lv(s0) - g0, lv(s1) - g1))
                # cross sections
                Q = np.linspace(s0 + 0.12 * L, s1 - 0.12 * L, 25)
                C = samp(ds, Q, tt) - np.array([[lv(q)] for q in Q])
                c0 = len(tt) // 2
                E = []
                for row in C:
                    g = np.abs(np.nan_to_num(row, nan=-99)) < 1.3
                    if not g[c0 - 1 : c0 + 2].any():
                        continue
                    j = c0
                    while j < len(tt) - 1 and (
                        g[j + 1] or (j + 2 < len(tt) and g[j + 2] and row[j + 1] > -1.3)
                    ):
                        j += 1
                    l = c0
                    while l > 0 and (
                        g[l - 1] or (l > 1 and g[l - 2] and row[l - 1] > -1.3)
                    ):
                        l -= 1
                    E.append((tt[l] - 0.25, tt[j] + 0.25))
                if len(E) > 5:
                    E = np.array(E)
                    e0, e1 = np.percentile(E[:, 0], 60), np.percentile(E[:, 1], 40)
                    wm = e1 - e0
                    if WA and abs(wm - WA) > 2.2:
                        flags.append("w %.1f vs %.1f" % (wm, WA))
                        if WA > 1.3 * wm > 6:
                            lo, hi = float(e0), float(e1)
                    if WA and WA < wm - 2.2 or WA and wm < WA - 2.2 and WA <= 1.3 * wm:
                        c_ = (e0 + e1) / 2 if wm < WA + 6 else 0
                        lo, hi = c_ - WA / 2, c_ + WA / 2
                    elif not WA and not (
                        (0.6 if k != "path" else 0.7) * dfl < wm < 2.2 * dfl
                    ):
                        flags.append("w? %.1f" % wm)
                    else:
                        lo, hi = float(e0), float(e1)
                    if abs(lo + hi) / 2 > 5:
                        flags.append("off %.1f" % ((lo + hi) / 2))
            lev = [lv(s0), lv(m), lv(s1)]
            q = np.arange(s0 - 152, s1 + 152.1, 4.0)
            wd = max(-lo, hi) + 4
            G = samp(dt, q, [-wd, (lo + hi) / 2, wd])
            for j in range(3):
                v = G[:, j]
                ok = np.isfinite(v)
                if ok.any():
                    v[~ok] = np.interp(q[~ok], q[ok], v[ok])
                else:
                    v[:] = lev[0]
            prof = [
                [round(float(a_), 2) for a_ in (qq - s0, *g_)] for qq, g_ in zip(q, G)
            ]
        # parallel ways on the same deck
        sub = None
        ln = lanes
        for v in order:
            if v["id"] in used:
                continue
            g = near.get(v["id"])
            if g is None:
                continue
            p = g.interpolate(0.5, normalized=True)
            sv = ax.project(p)
            if not s0 - 5 < sv < s1 + 5:
                continue
            x, y, ux, uy = at(sv)
            t = -(p.x - x) * uy + (p.y - y) * ux
            c = g.coords
            vv = (c[-1][0] - c[0][0], c[-1][1] - c[0][1])
            cs = abs(vv[0] * ux + vv[1] * uy) / math.hypot(*vv)
            if (
                cs > 0.96
                and lo - 1.2 < t < hi + 1.2
                or cs > 0.96
                and v["k"] == "path"
                and lo - 3.5 < t < hi + 3.5
                and k == "road"
            ):
                used.add(v["id"])
                if v["k"] == "path":
                    sub = 1 if t > 0 else -1
                    if not lo < t < hi:
                        if t > 0:
                            hi = t + 1.4
                        else:
                            lo = t - 1.4
                else:
                    ln += 2 if W[v["id"]]["tags"].get("oneway") == "yes" else 0
        # crossings
        seg = LineString([at(q)[:2] for q in np.linspace(s0 - 6, s1 + 6, 40)])
        X = []
        for kk, g in near.items():
            tk = W[kk]["tags"]
            if (
                kk in used
                or kk in chain
                or tk.get("bridge")
                and int(num(re.sub("[^0-9-].*", "", tk.get("layer", "1"))) or 1)
                >= int(num(re.sub("[^0-9-].*", "", tg.get("layer", "1"))) or 1)
            ):
                continue
            if tk.get("tunnel") or tk.get("railway") in (
                "razed",
                "abandoned",
                "proposed",
            ):
                continue
            if not g.intersects(seg):
                continue
            I = g.intersection(seg)
            I = (
                [I]
                if I.geom_type == "Point"
                else [z for z in getattr(I, "geoms", []) if z.geom_type == "Point"]
            )
            for p in I[:1]:
                sv = ax.project(p)
                x, y, ux, uy = at(sv)
                d = g.project(p)
                a_, b_ = g.interpolate(max(0, d - 4)), g.interpolate(
                    min(g.length, d + 4)
                )
                v = (b_.x - a_.x, b_.y - a_.y)
                ds_ = v[0] * ux + v[1] * uy
                dt_ = -v[0] * uy + v[1] * ux
                K = (
                    ds_ / dt_
                    if abs(dt_) > 0.2 * math.hypot(*v)
                    else (5 if ds_ * dt_ > 0 else -5)
                )
                if abs(K) > 2.4 and not tk.get("waterway"):
                    continue
                kind = (
                    "rail"
                    if tk.get("railway")
                    else (
                        "water"
                        if tk.get("waterway")
                        else "path" if tk.get("highway") in PATHK else "road"
                    )
                )
                hw = {"rail": 3.2, "water": 3, "path": 2}.get(kind) or max(
                    4.5,
                    (int(num(re.sub("[^0-9].*", "", tk.get("lanes", "")))) or 2) * 1.85
                    + 1.2,
                )
                X.append((round(sv - s0, 1), round(K, 3), kind, round(hw, 1), kk))
        sk = 0.0
        ask = abs(num(r["SKEW_DEGREES"])) if r else None
        ks = [z[1] for z in X if z[2] in ("rail", "road")] or [
            z[1] for z in X if z[2] == "water"
        ]
        k0 = float(np.median(ks)) if ks else 0
        if r:
            sk = (
                math.copysign(math.tan(math.radians(min(ask, 55))), k0)
                if ask >= 4
                else 0
            )
        elif ks and abs(k0) < 1.2 and k != "path" and any(z[2] != "water" for z in X):
            sk = k0
        # spans
        sp = []
        if r:
            n = int(num(r["NUMBER_OF_SPANS_PIPES"]) or 1)
            sp = [num(r[f"LENGTH_SPAN_{j}"]) for j in range(1, 6)]
            sp = [v for v in sp if v > 0]
            if n > len(sp) and len(sp) >= 5:
                rest = L - sum(sp)
                if rest > 3:
                    sp = sp[:4] + [rest / (n - 5)] * (n - 5) + sp[4:] if n > 5 else sp
            if len(sp) == 1 and n > 1:
                sp = [L / n] * n
            if abs(sum(sp) - L) > 0.12 * L or full:
                sp = []
        hw = lambda z: z[3] * math.sqrt(1 + min(z[1], 2) ** 2)
        block = [(z[0], hw(z)) for z in X if z[2] in ("rail", "road")]

        def clear(pp):
            return min([abs(p - c) - w_ for p in pp for c, w_ in block] or [9])

        def piers(sp):
            c = np.cumsum(sp)[:-1]
            return [float(v) for v in c]

        if not sp:
            cand = []
            top = {"road": 34, "rail": 24, "path": 32}[k]
            for n in range(1, 14):
                if L / n > top * (1.35 if n == 1 else 1.25):
                    continue
                if L / n < 9 and n > 1:
                    continue
                e = [1.0] * n
                for f in (1.0, 0.8, 0.65):
                    e = [f if j in (0, n - 1) and n > 2 else 1.0 for j in range(n)]
                    q = [v * L / sum(e) for v in e]
                    if max(q) > top * 1.5:
                        continue
                    cl = clear(piers(q))
                    cand.append((min(cl, 1.5) * 4 - abs(n - L / (top * 0.72)), q))
            sp = max(cand, key=lambda c: c[0])[1] if cand else [L]
        else:
            f = L / sum(sp)
            sp = [v * f for v in sp]
            if clear(piers(sp[::-1])) > clear(piers(sp)):
                sp = sp[::-1]
        if block and clear(piers(sp)) < -0.5:
            flags.append("pier %.1f in road" % clear(piers(sp)))
        surf = (
            "gravel"
            if tg.get("surface")
            in ("gravel", "unpaved", "dirt", "ground", "compacted", "fine_gravel")
            or (
                r
                and re.search(
                    "GRAVEL|UNTREATED TIMBER", r["WEAR_SURFACE_TYPE_DESCRIPTION"] or ""
                )
            )
            else (
                "wood"
                if "TIMBER" in ((r or {}).get("WEAR_SURFACE_TYPE_DESCRIPTION") or "")
                else "paved"
            )
        )
        q0, q1 = max(0, s0 - 155), min(ax.length, s1 + 155)
        st = sorted(
            {
                q0,
                s0,
                s1,
                q1,
                *[ax.project(Point(p)) for p in P if q0 < ax.project(Point(p)) < q1],
            }
        )
        out.append(
            dict(
                way=w["id"],
                kind=k,
                hw=tg.get("highway") or tg.get("railway"),
                name=tg.get("name") or tg.get("ref") or "",
                ref=tg.get("ref", ""),
                oneway=tg.get("oneway") == "yes",
                ab=a,
                desc=(r or {}).get("LOCATION_DESCRIPTION", ""),
                over=(r or {}).get("LOCATED_OVER", ""),
                yr=(r or {}).get("FIRST_IN_SERVICE_YEAR", ""),
                type=typ,
                psh=(r or {}).get("PIER_SHAFT_MATERIAL_DESC", ""),
                nodes=[
                    (
                        [round(v, 7) for v in ll(*at(q)[:2])]
                        if 0
                        else [
                            round(v, 7)
                            for v in ll(ax.interpolate(q).x, ax.interpolate(q).y)
                        ]
                    )
                    for q in st
                ],
                a0=round(s0 - q0, 2),
                L=round(L, 1),
                spans=[round(v, 1) for v in sp],
                t=[round(lo, 2), round(hi, 2)],
                lev=[round(v, 2) for v in lev],
                lid=lid,
                prof=prof,
                skew=round(sk, 3),
                lanes=ln,
                walk=sub,
                surf=surf,
                x=X,
                flags=flags,
                LO=round(LO, 1),
                tb=tg.get("bridge"),
            )
        )
    return out


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    R = {}
    for i in range(a, min(b, len(S))):
        try:
            R[i] = fit(i)
        except Exception as e:
            import traceback

            print(i, repr(e), traceback.format_exc().splitlines()[-3:-1])
    json.dump(R, open(f"fit{a}.json", "w"))
