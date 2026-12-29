import glob
import json
import math

R = {}
for f in glob.glob("fit[0-9]*.json"):
    R.update({int(k): v for k, v in json.load(open(f)).items()})
S = json.load(open("sites.json"))
SKIP = {}


def _at(d, s, la0, lo0, kx):
    p = [((b - lo0) * kx, (a - la0) * 111290.0) for a, b in d["nodes"]]
    s += d["a0"]
    for a, b in zip(p, p[1:]):
        l = math.dist(a, b)
        if s <= l or b == p[-1]:
            return (
                a[0] + (b[0] - a[0]) * s / l,
                a[1] + (b[1] - a[1]) * s / l,
                (b[0] - a[0]) / l,
                (b[1] - a[1]) / l,
            )
        s -= l


DROPW = {}
WHY = {"g": "a path ramp at ground level"}
# long ramps and LRT viaducts, read off the LiDAR by hand (along.py)
FIX = {
    921413372: dict(type="", yr=""),
    53191498: dict(lev=[1046.9, 1054.2, 1048.9]),
    53188460: dict(spans=[37.0] * 15, lev=[1042.7, 1053.6, 1045.8]),
    53188459: dict(spans=[36.7] * 14 + [37.2], lev=[1045.6, 1053.6, 1042.8]),
    40029569: dict(lev=[1052.3, 1056.3, 1049.8]),
    46694260: dict(lev=[1049.8, 1056.4, 1051.4]),
    1372893519: dict(lev=[1019.4, 1022.4, 1019.3]),
    46696446: dict(lev=[1013.1, 1015.2, 1012.6]),
    1557691963: dict(lev=[1107.5, 1107.6, 1106.6]),
    1134685518: dict(lev=[1048.0, 1048.3, 1048.0]),
    5347058: dict(lev=[1050.0, 1050.1, 1050.4]),
    117568301: dict(lev=[1043.7, 1043.8, 1043.9]),
    48250894: dict(lev=[1043.7, 1043.8, 1043.9]),
}  # the last two: the fit found the top of the trusses
# two bridges with an island between them: (start, length, bridge type)
SPLIT = {46699714: [(0, 74, "TH"), (207, 69.6, "TH")]}


def split(d):
    for a, L, ty in SPLIT.get(d["way"], [(0, 0, 0)]):
        if not L:
            yield d
            continue
        e = json.loads(json.dumps(d))
        q = lambda s: d["lev"][0] + (d["lev"][2] - d["lev"][0]) * s / d["L"]
        e.update(
            a0=d["a0"] + a,
            L=L,
            LO=L,
            type=ty,
            spans=[L],
            lev=[round(q(a), 2), round(q(a + L / 2), 2), round(q(a + L), 2)],
            prof=[[round(p[0] - a, 1), *p[1:]] for p in d["prof"]],
            x=[[x[0] - a, *x[1:]] for x in d["x"] if 0 < x[0] - a < L],
            flags=["split"],
        )
        yield e


for i in list(R):
    for d in R[i]:
        if d["way"] in DROPW:
            d["drop"] = 1
out = []
n = json.load(open("first.json"))
listing = []


def skipway(d):
    return None


for i in range(len(S)):
    if i in SKIP:
        listing.append((i, SKIP[i]))
        continue
    for d in R[i]:
        if d.get("drop"):
            listing.append((i, WHY[DROPW[d["way"]]]))
    D = [e for d in R[i] if not d.get("drop") for e in split(d)]
    if not D:
        continue
    for d in D:
        if "LiDAR shows no deck" in d["flags"]:
            for e in D:
                if (
                    e is not d
                    and e["lid"]
                    and "LiDAR shows no deck" not in e["flags"]
                    and d["kind"] != "rail"
                ):
                    d["lev"] = (
                        sorted(e["lev"])
                        if d["lev"][0] <= d["lev"][2]
                        else sorted(e["lev"])[::-1]
                    )
                    d["flags"].append("level from twin")
                    break
            else:
                hi = [x for x in d["x"] if x[2] in ("road", "rail")]
                if hi and d["kind"] != "path" or hi and d["L"] > 40:
                    q = lambda s: min(d["prof"], key=lambda p: abs(p[0] - s))[2]
                    need = max(
                        q(x[0]) + (7.4 if x[2] == "rail" else 5.3) for x in hi
                    ) + (1.0 if d["kind"] == "path" else 1.8)
                    m = max(need, d["lev"][1])
                    if m > d["lev"][1] + 0.5:
                        d["lev"] = [
                            max(d["lev"][0], m - 0.3),
                            m,
                            max(d["lev"][2], m - 0.3),
                        ]
                        d["flags"].append("height assumed from clearance")
    # a ramp whose centreline lies on its neighbour's deck is the same deck: one deck, wide enough for both
    la0, lo0 = S[i]["c"]
    kx = 111320 * math.cos(math.radians(la0))
    ch = True
    while ch:
        ch = False
        for A in sorted(D, key=lambda d: -d["L"]):
            for B in D:
                if (
                    A is B
                    or A["kind"] != "road"
                    or B["kind"] != "road"
                    or B["L"] > A["L"]
                ):
                    continue
                n_ = [_at(A, A["L"] * k / 60, la0, lo0, kx) for k in range(61)]
                T = []
                for f in (0.2, 0.5, 0.8):
                    q = _at(B, B["L"] * f, la0, lo0, kx)
                    j = min(range(61), key=lambda j: math.dist(q[:2], n_[j][:2]))
                    p = n_[j]
                    T.append(
                        (
                            (q[0] - p[0]) * -p[3] + (q[1] - p[1]) * p[2],
                            abs((q[0] - p[0]) * p[2] + (q[1] - p[1]) * p[3]),
                            q[2] * p[2] + q[3] * p[3],
                        )
                    )
                if (
                    any(abs(t[2]) < 0.97 or t[1] > 6 for t in T)
                    or abs(A["lev"][1] - B["lev"][1]) > 2
                ):
                    continue
                bt = B["t"] if T[1][2] > 0 else [-B["t"][1], -B["t"][0]]
                if not (
                    all(A["t"][0] < t[0] < A["t"][1] for t in T)
                    or all(t[0] + bt[0] < 0 < t[0] + bt[1] for t in T)
                ):
                    continue
                A["t"] = [
                    round(min(A["t"][0], T[1][0] + bt[0]), 2),
                    round(max(A["t"][1], T[1][0] + bt[1]), 2),
                ]
                A["lanes"] += B["lanes"]
                A["name"] = A["name"] or B["name"]
                A["flags"].append("takes in %d" % B["way"])
                D = [d for d in D if d is not B]
                listing.append((i, "%d is on the deck of %d" % (B["way"], A["way"])))
                ch = True
                break
            if ch:
                break
    for d in D:
        d.update(FIX.get(d["way"], {}))
    # overlap between neighbouring decks
    for a in range(len(D)):
        for b in range(a + 1, len(D)):
            A, B = D[a], D[b]
            la0, lo0 = S[i]["c"]
            kx = 111320 * math.cos(math.radians(la0))
            P = lambda d, s: _at(d, s, la0, lo0, kx)
            ovs = []
            for f in (0.04, 0.27, 0.5, 0.73, 0.96):
                pa = P(A, A["L"] * f)
                u = pa[2:]
                best = None
                for k in range(0, 41):
                    q = P(B, B["L"] * k / 40)
                    dx, dy = q[0] - pa[0], q[1] - pa[1]
                    al = dx * u[0] + dy * u[1]
                    if best is None or abs(al) < abs(best[0]):
                        best = (al, -dx * u[1] + dy * u[0], q[2] * u[0] + q[3] * u[1])
                al, t, cs = best
                if abs(al) > B["L"] / 40 + 2 or abs(cs) < 0.97:
                    continue
                sg = 1 if t > 0 else -1
                ea = A["t"][1] if sg > 0 else -A["t"][0]
                bt = B["t"] if cs > 0 else [-B["t"][1], -B["t"][0]]
                eb = -bt[0] if sg > 0 else bt[1]
                ovs.append((ea + eb - abs(t), sg, cs))
            if not ovs or abs((sum(A["lev"]) - sum(B["lev"])) / 3) > 3:
                continue
            ov, sg, cs = max(ovs)
            if ov > -0.2:
                c = ov / 2 + 0.15
                if sg > 0:
                    A["t"][1] -= c
                else:
                    A["t"][0] += c
                k = (0 if cs > 0 else 1) if sg > 0 else (1 if cs > 0 else 0)
                B["t"][k] += c if k == 0 else -c
                A["flags"].append("trim %.1f" % ov)
                A.setdefault("inner", []).append(sg)
                B.setdefault("inner", []).append(1 if k == 1 else -1)
    for d in D:
        if d["kind"] == "path" and d["t"][1] - d["t"][0] < 2.2:
            d["t"] = [-1.8, 1.8]
        if d["t"][1] - d["t"][0] < 3:
            d["flags"].append("NARROW %.1f" % (d["t"][1] - d["t"][0]))
    for d in D:
        if d["lid"] and "LiDAR shows no deck" not in d["flags"] and "noapp" not in d:
            g = lambda s: min(d["prof"], key=lambda p: abs(p[0] - s))[2]
            d["noapp"] = [
                s
                for s, v, q in ((-1, d["lev"][0], -8), (1, d["lev"][2], d["L"] + 8))
                if v - g(q) > 6
            ]
            if not d["noapp"]:
                d.pop("noapp")
        # piers out of the traffic: to the nearer edge of the lane or track they stand in
        bl = [
            (x[0], x[3] * math.sqrt(1 + min(x[1], 2) ** 2) + 0.4)
            for x in d["x"]
            if x[2] in ("road", "rail")
        ]
        c = []
        q = 0
        for v in d["spans"][:-1]:
            q += v
            c.append(q)
        for k_, p in enumerate(c):
            for _ in range(3):
                h = [(b, w) for b, w in bl if abs(p - b) < w - 0.5]
                if not h:
                    break
                b, w = h[0]
                p = b + w if p >= b else b - w
            lo_ = (c[k_ - 1] if k_ else 0) + 6
            hi_ = (c[k_ + 1] if k_ + 1 < len(c) else d["L"]) - 6
            if (
                lo_ < p < hi_
                and abs(p - c[k_]) < 0.3 * d["L"]
                and not any(abs(p - b) < w - 0.5 for b, w in bl)
            ):
                if abs(p - c[k_]) > 0.3:
                    d["flags"].append("pier moved %.1f" % (p - c[k_]))
                c[k_] = p
        e = [0, *c, d["L"]]
        d["spans"] = [round(b - a, 1) for a, b in zip(e, e[1:])]
    out.append((i, n, D))
    n += 1

for i, n, D in out:
    for d in D:
        P_ = []
        s_ = 0
        a0, L_ = d["a0"], d["L"]
        N_ = d["nodes"]
        for j, q in enumerate(N_):
            if (
                P_
                and j < len(N_) - 1
                and math.hypot((q[0] - P_[-1][0]) * 111290, (q[1] - P_[-1][1]) * 70000)
                < 0.5
            ):
                continue
            P_.append(q)
        d["nodes"] = P_
json.dump(
    dict(sites=[(i, n, D) for i, n, D in out], skip=listing), open("merged.json", "w")
)
print(
    len(out),
    "sites",
    sum(len(D) for _, _, D in out),
    "decks, codes",
    out[0][1],
    "to",
    out[-1][1],
)
for i, n, D in out:
    for d in D:
        f = [x for x in d["flags"] if x[:4] in ("trim", "NARR", "take", "heig", "leve")]
        if f:
            print(i, n, d["way"], d["name"], d["t"], [round(v, 1) for v in d["lev"]], f)
