# makes scenery-alberta-vfr/tools/bridges/trestles.json from ttrace.json (line), mout4.json (the sim's ground), the LiDAR and the span table below
import json
import math
import sys

import numpy as np
from pyproj import Transformer
import rasterio

T = Transformer.from_crs(4326, 3979, always_xy=True)
U = Transformer.from_crs(3979, 4326, always_xy=True)
B = "https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-mosaic-1m/%s-mosaic-1m-%s.tif"
TR = json.load(open("ttrace.json"))
G = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "mout.json"))
PL = json.load(open("mplan4.json"))
TP = json.load(open("tprof.json"))
bents = lambda L, p=4.6: (lambda n: [L / n] * n)(round(L / p))


def towers(start, end, tw, first="g"):  # tw = [(a,b)] tower legs; g between, w on them
    sp, k, q = [], "", start
    for a, b in tw:
        sp += [a - q, b - a]
        k += "gw"
        q = b
    return start, sp + [end - q], k + "g"


def join(*parts):  # (start, spans, kinds) or timber (a,b)
    sp, k = [], ""
    for p in parts:
        if len(p) == 2:
            x = bents(p[1] - p[0])
            sp += x
            k += "t" * len(x)
        else:
            sp += p[1]
            k += p[2]
    return parts[0][0], sp, k


def kind(t, *idx, c="x"):
    k = list(t[2])
    for i in idx:
        k[i] = c
    return t[0], t[1], "".join(k)


S = {}
S["fabyan"] = dict(
    code="Z1055",
    title="Fabyan Trestle over the Battle River",
    m="fabyan",
    off=[(0, 7.7), (854, 2)],
    t=kind(
        towers(
            18,
            854,
            [(33.6 + 30.3 * k, 48.7 + 30.3 * k) for k in range(10)]
            + [(368 + 30.3 * k, 383.1 + 30.3 * k) for k in range(16)],
        ),
        20,
    ),
    steel=dict(truss=6.5),
)
S["mintlaw"] = dict(
    code="Z1056",
    pier="timber",
    title="Mintlaw Trestle over the Red Deer River",
    m="mintlaw",
    off=[(80, 1.3), (563, -2.1)],
    bare=1,
    steel=dict(truss=7.5, rail=()),
    t=join(
        (-2, 20.0),
        (
            20,
            [13.8, 22.9, 13.7, 22.9, 13.7, 46, 46] + [13.7, 22.9] * 11,
            "wgwgwxx" + "wg" * 11,
        ),
        (601.6, 617),
    ),
)
S["monarch"] = dict(
    code="Z1057",
    title="Monarch Trestle over the Oldman River",
    m="monarch",
    off=[(0, 4.5), (570, 4.2)],
    t=towers(
        0, 575.5, [(16.2, 31.2)][:0] + [(32 + 32 * k, 47 + 32 * k) for k in range(17)]
    ),
)
S["beaver"] = dict(
    code="Z1058",
    title="Beaver River Trestle, Iron Horse Trail",
    m="beaver",
    off=[(0, 0), (450, 0)],
    trail=1,
    t=join((0, 71), (71, [55], "x"), (126, 447)),
    steel=dict(truss=7.0, track=False),
)
S["carmangay"] = dict(
    code="Z1059",
    title="Carmangay Trestle over the Little Bow River",
    m="carmangay",
    off=[(26, 1.8), (288, 1.4)],
    t=(
        8,
        [21.5, 13.5, 23] + [14, 23.3] * 5 + [14, 21, 4, 22.5],
        "gwg" + "wg" * 5 + "wgwg",
    ),
)
W = [
    (19.7, 38),
    (72.7, 91),
    (121, 139.3),
    (166, 184.3),
    (214.2, 232.5),
    (263.2, 281.5),
    (311.7, 330),
    (359.7, 378),
    (408.9, 427.2),
    (457.2, 475.5),
    (507.7, 526),
    (571.7, 590),
    (638.7, 657),
    (682.7, 701),
    (723, 727),
]
S["wapiti"] = dict(
    code="Z1060",
    title="Wapiti River railway bridge",
    m="wapiti",
    off=[(0, 0.3), (63, -0.4), (252, -1.6), (441, -3), (693, -4.9)],
    sw="BRICKD",
    steel=dict(truss=5.5, depth=2.4),
    t=kind(towers(-10, 748, W), 22, 24),
)
S["manning"] = dict(
    code="Z1061",
    title="Meikle River trestle, Manning Subdivision",
    m="manning",
    off=[(0, 2.8), (640, -1)],
    t=kind(
        towers(
            0,
            640,
            [(16 + 30.5 * k, 30 + 30.5 * k) for k in range(11)]
            + [(377 + 30.5 * k, 391 + 30.5 * k) for k in range(8)],
        ),
        22,
    ),
    steel=dict(truss=6.0),
)
S["peace"] = dict(
    code="Z1062",
    title="Peace River railway bridge",
    m="peace",
    off=[(44, -4), (489, -3.1)],
    steel=dict(truss=9.5),
    t=(4, [21.3, 21.3, 24.4] + [61] * 7 + [24.4], "gggxxxhxxxg"),
)
A = 145.5
S["gcache_a"] = dict(
    code="Z1063",
    pier="timber",
    title="Smoky River railway bridge, Grande Cache",
    m="smoky_river_gc",
    off=[(0, 6), (140, 5.1), (266, 3), (400, 3), (462, 2), (500, 1.5)],
    sw="BRICKD",
    steel=dict(truss=5.0, depth=2.2),
    t=join(
        (0, A),
        kind(
            (
                0,
                towers(
                    0,
                    356,
                    [
                        (23, 27),
                        (49, 67),
                        (99, 117),
                        (156, 174),
                        (225, 243),
                        (273, 291),
                        (321, 325),
                    ],
                )[1],
                "gwgwgwgwgwgwgwg",
            ),
            6,
            8,
        ),
    ),
)
S["gcache_b"] = dict(
    code="Z1064",
    title="Smoky River railway bridge, north of Grande Cache",
    m="smoky_river_north",
    off=[
        (-140, -1),
        (-70, 1),
        (-14, 0.5),
        (14, -2.5),
        (28, -3.5),
        (42, -5),
        (140, -15.5),
        (154, -17),
        (200, -18),
        (250, -17.5),
        (322, -13),
        (400, -7),
        (448, -4),
        (462, -1.8),
        (490, -2.5),
        (600, -1.5),
    ],
    sw="BRICKD",
    steel=dict(truss=5.5, depth=2.2),
    t=kind(
        towers(
            1,
            463,
            [
                (37, 55),
                (87, 105),
                (140, 158),
                (202, 220),
                (267, 285),
                (331, 349),
                (382, 400),
                (425, 440),
            ],
        ),
        6,
        8,
        10,
    ),
)
S["reddeer3h"] = dict(
    code="Z1065",
    pier="timber",
    title="Ardley Trestle over the Red Deer River",
    m="ardley",
    off=[(37, -0.6), (405, -2.6)],
    steel=dict(truss=7.5),
    t=join(
        (5, 88),
        (88, [9, 15, 19, 16, 63, 15.5, 54.5, 15.5, 53, 16, 8.5], "gwgwxwxwxwg"),
        (373, 461),
    ),
)
S["smoky"] = dict(
    code="Z1066",
    title="Little Smoky River trestle",
    m="little_smoky",
    off=[(0, -4), (300, -4)],
    bare=1,
    steel=dict(rail=(), depth=2.2),
    t=join((-3, 168), (168, [7, 30, 15], "wgw"), (220, 296)),
)
S["maskuta"] = dict(
    code="Z1067",
    title="Maskuta Creek (Prairie Creek) trestle",
    m="maskuta",
    off=[(41, 1.6), (226, 1.5)],
    t=(8, [21.3, 15.2] * 6 + [21.3], "gw" * 6 + "g"),
)
S["taunton"] = dict(
    code="Z1068",
    title="Taunton Trestle",
    m="taunton",
    off=[(0, 2), (170, 2)],
    trail=1,
    t=join((0, 172)),
)
S["heart"] = dict(
    code="Z1069",
    title="Heart River trestle, Peace River",
    m="heart",
    off=[(15, -0.5), (163, -1.4)],
    bank0=20,
    t=(2, [13.7] * 8 + [35] + [13.7, 13.7, 12], "gwgwgwgwxwgg"),
    steel=dict(truss=6.0),
)
AREA = "trestle"


def lid(tile, k, ll):
    XY = np.array([T.transform(b, a) for a, b in ll])
    f = rasterio.open(B % (tile, k))
    w = (
        rasterio.windows.from_bounds(*(XY.min(0) - 6), *(XY.max(0) + 6), f.transform)
        .round_offsets()
        .round_lengths()
    )
    A = f.read(1, window=w, boundless=True, fill_value=f.nodata).astype(float)
    A[A == f.nodata] = np.nan
    i, j = ~f.window_transform(w) * (XY[:, 0], XY[:, 1])
    return A[j.astype(int), i.astype(int)]


out = []
for n, r in S.items():
    keys = ["gcache_a2", "gcache_a"] if n == "gcache_a" else [n]
    if any(k not in G for k in keys):
        print("no ground yet", n)
        continue
    o = TR[n]
    L = o["L"]
    P = np.array(o["pts"])
    s = P[:, 0]
    off = np.interp(s, *zip(*r["off"]))
    e = P[:, 1] - P[:, 4] * off
    nn = P[:, 2] + P[:, 3] * off
    kx = 111320 * math.cos(math.radians(o["lat"]))
    ll = [(o["lat"] + b / 111300, o["lon"] + a / kx) for a, b in zip(e, nn)]
    # the sim's ground, by station on this line
    sg = []
    for i, k in enumerate(keys):
        base = 0 if i == 0 else A
        last = None  # a reading equal to the one before is stale (the sim had not updated yet): left out
        for row, z in zip(PL[k]["segs"][0]["rows"], G[k]["0"]):
            if z == last:
                continue
            last = z
            q = row[0] + base
            if len(keys) > 1 and ((i == 0 and q > A) or (i == 1 and q <= A)):
                continue
            sg.append((q, z))
    if n == "gcache_a":
        pass
    qs, zs = map(np.array, zip(*sorted(sg)))
    sim = lambda q: float(np.interp(q, qs, zs))
    a0, sp, ks = r["t"]
    b0 = a0 + sum(sp)
    tile = TP[keys[0]].get("tile") if "dtm30" not in TP[keys[0]] else None
    fs = np.arange(-160, L + 161, 4.0)
    P4 = [
        (
            float(np.interp(q, s, [x[0] for x in ll])),
            float(np.interp(q, s, [x[1] for x in ll])),
        )
        for q in fs
    ]
    if tile:
        top = lid(tile, "dsm", P4)
        gnd = lid(tile, "dtm", P4)
        inn = (fs > a0 + 8) & (fs < b0 - 8) & np.isfinite(top)
        x, z = fs[inn], top[inn]
        deg = 1
        ref = np.median(z)
        m = abs(z - ref) < (7 if n != "gcache_a" else 9)
        if n == "gcache_b":
            m = abs(z - 670.4) < 0.6
        for _ in range(8):
            c = np.polyfit(
                x[m], z[m], 2 if n in ("mintlaw", "carmangay", "smoky", "wapiti") else 1
            )
            d = z - np.polyval(c, x)
            m = abs(d) < max(0.5, 1.5 * np.std(d[m]))
        fit = lambda q: float(np.polyval(c, q)) - (0.3 if not r.get("bare") else 0)
        note = "LiDAR %d of %d pts, spread %.2f" % (m.sum(), len(m), np.std(d[m]))
        g2 = [
            (float(q), round(float(min(v, sim(q)) if v == v else sim(q)), 2))
            for q, v in zip(fs, gnd)
        ]
    else:
        za = np.median([sim(q) for q in (a0 - 60, a0 - 45, a0 - 30)])
        zb = np.median([sim(q) for q in (b0 + 30, b0 + 45, b0 + 60)])
        fit = lambda q: za + (zb - za) * (q - a0 + 45) / (b0 - a0 + 90)
        note = "level from the sim: %.1f to %.1f" % (za, zb)
        g2 = [(float(q), round(sim(q), 2)) for q in qs]

    # banks
    def bank(at, sg):
        q = 0
        while q < 140:
            q += 5
            if fit(at) + 0 - sim(at + sg * q) < 0.7 and q >= 10:
                break
        return q

    cut = r.get("bare")
    ba, bb = (0, 0) if cut else (bank(a0, -1), bank(b0, 1))
    lo, hi = a0 - ba, b0 + bb
    if "bank0" in r:
        ba = r["bank0"]
        lo = a0 - ba
    lev = [
        (lo, sim(lo) + 0.12),
        (a0 - min(ba, 8) if ba > 10 else a0, fit(a0)),
        (a0, fit(a0)),
        (b0, fit(b0)),
        (b0 + (8 if bb > 10 else 0), fit(b0)),
        (hi, sim(hi) + 0.12),
    ]
    if cut:
        lev = [(a0, fit(a0)), (b0, fit(b0))]
    lev = [
        (round(float(q), 2), round(float(v), 2))
        for i, (q, v) in enumerate(lev)
        if i == 0 or q > lev[i - 1][0]
    ]
    st = float(-160) - 0
    shift = lambda t: [
        (round(q - st, 2), v) for q, v in t
    ]  # station 0 = the start of `line`
    cr = lambda k: k
    kinds = ks if cut else "f" + ks + "f"
    spans = list(sp) if cut else [ba] + list(sp) + [bb]
    # the line's own length runs from its first point, along the moved line
    d = np.r_[0, np.cumsum(np.hypot(np.diff(e), np.diff(nn)))]
    rs = lambda q: float(np.interp(q, s, d))
    al = min(v for q, v in g2 if a0 <= q <= b0)
    row = dict(
        code=r["code"],
        title=r["title"],
        model="br_%s_%s" % (r["code"].lower(), r["m"]),
        centre=[
            round(float(np.interp((a0 + b0) / 2, s, [x[i] for x in ll])), 7)
            for i in (0, 1)
        ],
        alt=round(al - 1, 1),
        line=[[round(x[0], 7), round(x[1], 7)] for x in ll],
        start=round(rs(lo), 2),
        spans=[
            round(rs(q1) - rs(q0), 3)
            for q0, q1 in zip(
                np.r_[lo, lo + np.cumsum(spans)][:-1], lo + np.cumsum(spans)
            )
        ],
        kinds=kinds,
        level=[(round(rs(q), 2), v) for q, v in lev],
        ground=[(round(rs(q), 2), v) for q, v in g2],
    )
    for k in ("bare", "sw", "steel", "pier"):
        if k in r:
            row[k] = r[k]
    if r.get("trail"):
        row["bare"] = 1
        row["trail"] = 1
    out.append(row)
    hts = [fit(q) - v for q, v in g2 if a0 < q < b0]
    print(
        f"{r['code']} {n}: {sum(sp):.0f} m, {len(sp)} spans, up to {max(hts):.0f} m high; {note}; deck {fit(a0):.1f}..{fit(b0):.1f}; sim at ends {sim(a0-8):.1f} {sim(b0+8):.1f}; banks {ba} {bb}; towers {ks.count('w')}"
    )
json.dump(
    out,
    open("D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/trestles.json", "w"),
    indent=None,
    separators=(",", ":"),
)
