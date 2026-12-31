"""B378 Cement Plant: the Lehigh Hanson (formerly Inland Cement) works in northwest Edmonton, VFR checkpoint VCCMT.

Sourced (docs/edmonton-bridges/reference/B378-cement-plant NOTES.md, geometry.json):
  * plan and heights: 2018 LiDAR (first returns less bare earth), read in the plant's own grid, U along the kiln hall (20.5 deg north of
    east, the direction of most OSM wall lines) and V to its left; the 2019 aerial leans at height, so it is used only to tell what
    each part is;
  * each height is read from the clip by sample() and kept in elevation/b378-samples.json.
Assumed (flagged): colours (dusty light concrete and grey sheeting from the aerial), roof pitch on the gabled halls between the LiDAR
eave and ridge levels, gallery depth, trestle spacing, stack taper, the silos under the west annex and the
framing pattern on the preheater tower (its form is from one 2014 photograph, street/), no lights.
"""

import json
import math
import sys

from bridgelib import *

CODE, TITLE = "B378", "Cement Plant"
F = "B378-cement-plant"
LAT0, LON0 = 53.5800, -113.6010
DATUM = 680.30  # median bare earth over the works
ANGLE = math.radians(20.5)
MODEL = "br_b378_cement_plant"
ELEV = ROOT / "docs/edmonton-bridges/reference" / F / "elevation"
SAMPLES = ELEV / "b378-samples.json"

# name: (u0, u1, v0, v1, wall, roof, kind).  kind: "flat", "gu" / "gv" = gable with its ridge along U / V
BOXES = {
    "kiln_hall": (-101, 95, 10, 46, LROOF, CONC, "gu"),
    "kiln_hall_south": (-37, 30, -20, 9.5, LROOF, CONC, "flat"),
    "coal_mill": (50, 68, -25, 5, CONC, LROOF, "flat"),
    "west_annex": (-112, -80, -20, 0, LROOF, CONC, "flat"),
    "clinker_hall": (-36, 46, 111, 133, LROOF, CONC, "flat"),
    "clinker_monitor": (-34, 44, 119, 125, GREY, LROOF, "flat"),
    "clinker_east": (46, 76, 122, 141, LROOF, CONC, "flat"),
    "preheater_low": (-69, -37, 111, 134, CONC, CONCD, "flat"),
    "preheater_top": (-62, -44, 112, 130, CONC, CONCD, "flat"),
    "raw_filter_n": (-113, -80, 122, 143, LROOF, CONC, "flat"),
    "kiln_filter": (-116, -90, 101, 114, LROOF, CONC, "flat"),
    "kiln_filter_fans": (-90, -73, 99, 120, GREY, LROOF, "flat"),
    "cooler_filter": (-113, -90, 81, 89, LROOF, CONC, "flat"),
    "cooler_fans": (-90, -73, 81, 89, GREY, LROOF, "flat"),
    "raw_mill": (-96, -82, 180, 200, CONC, LROOF, "flat"),
    "raw_mill_tower": (-81.5, -62, 187, 200, LROOF, CONC, "flat"),
    "raw_mill_shed": (-85, -48, 200.5, 211, LROOF, CONC, "flat"),
    "west_tower": (-137, -131, 177, 189, CONC, LROOF, "flat"),
    "west_shed": (-156, -140, 160, 173, LROOF, CONC, "flat"),
    "west_shed_tower": (-139.5, -134, 161, 172, LROOF, CONC, "flat"),
    "silo_tower": (112, 132, 136, 151, LROOF, CONC, "flat"),
    "finish_mill": (136, 168, 1, 41, LROOF, CONC, "flat"),
    "finish_mill_low": (96, 130, 2, 18, LROOF, CONC, "flat"),
    "rail_tower": (200, 208, 137, 150, LROOF, CONC, "flat"),
    "bulk_north": (188, 199.5, 60, 92, CONC, LROOF, "flat"),
    "bulk_east": (200, 209, 58, 86, LROOF, CONC, "flat"),
    "crusher": (-228, -185, 119, 130, LROOF, CONC, "flat"),
    "transfer_tower": (-219, -207, 22, 34, LROOF, CONC, "flat"),
    "store_mid": (-204, -165, -50, 5, LROOF, CONC, "gv"),
    "store_north": (-190, -165, 5.5, 37, LROOF, CONC, "gv"),
    "store_south": (-236, -110, -87, -51, LROOF, CONC, "gu"),
    "long_shed": (-54, 84, -80, -54, LROOF, CONC, "gu"),
    "packing": (119, 167, -77, -54, LROOF, CONC, "flat"),
    "packing_north": (119, 152, -53.5, -43, LROOF, CONC, "flat"),
    "rail_shed_n": (76, 93, 152, 164, LROOF, CONC, "flat"),
    "shop_1": (-212, -181, 196, 210, LROOF, CONC, "gu"),
    "shop_2": (-212, -181, 174, 188, LROOF, CONC, "gu"),
    "shop_white": (-233, -222, 173, 197, WHITEST, WHITEST, "flat"),
    "shop_3": (-271, -245, 131, 148, LROOF, CONC, "flat"),
}
# name: (u, v, radius, top percentile, sides)
SILOS = {
    "clinker_silo_1": (105, 111, 15.0, 24),
    "clinker_silo_2": (105, 76, 15.0, 24),
    "cement_silo_1": (152.5, 111, 15.0, 24),
    "cement_silo_2": (152.5, 79, 15.0, 24),
    "raw_silo_1": (-63.5, 146, 8.0, 16),
    "raw_silo_2": (-49.5, 146, 8.0, 16),
    "dust_silo": (-28, 139, 7.0, 14),
    "west_silo": (-146, 185, 7.0, 14),
    "small_silo": (-124, 132, 5.5, 12),
    "load_1": (246.5, -36, 6.5, 14),
    "load_2": (260, -36, 7.5, 14),
    "load_3": (246.5, -51, 6.5, 14),
    "load_4": (260, -51, 7.5, 14),
    "load_5": (246.5, -67, 6.5, 14),
    "load_6": (260, -67, 7.5, 14),
}
STACKS = {"stack_1": (-128, 106), "stack_2": (-128, 83.5)}
DOME = (-298, 30, 47.0)
# galleries on top of silos: name: (u0, u1, v0, v1)
TOPS = {
    "clinker_gallery": (100.5, 109.5, 63, 123),
    "cement_gallery": (149, 157, 44, 123),
    "load_gallery": (244, 249, -73, -31),
    "load_head": (249.5, 254, -36, -29),
}
# conveyor galleries: name: ((u, v) from, (u, v) to, width)
CONVEYORS = {
    "clinker_in": ((38, 92), (100, 92), 3.6),
    "silo_link": ((110, 111), (148.5, 111), 5.0),
    "mill_to_silo": ((94, 47), (148.5, 47), 3.6),
    "tower_to_mill": ((122, 135.5), (122, 19), 4.0),
    "rail_belt": ((133, 143), (199.5, 143), 3.0),
    "bulk_belt": ((204, 136.5), (204, 87), 3.0),
    "crusher_belt_1": ((-212, 118.5), (-212, 34.5), 4.0),
    "crusher_belt_2": ((-197, 118.5), (-190, 37.5), 4.0),
    "crusher_belt_3": ((-226, 118.5), (-262, 72), 4.0),
    "dome_belt": ((-219.5, 28), (-262, 30), 4.0),
    "mill_feed": ((-86, 179), (-69, 154), 4.0),
    "load_belt": ((168.5, -2), (243, -27), 2.6),
    "hall_belt": ((-69, 80), (-65, 46.5), 8.0),
    "kiln_belt": ((-184, 124), (-114, 128), 3.0),
}


def en(u, v):
    c, s = math.cos(ANGLE), math.sin(ANGLE)
    return (u * c - v * s, u * s + v * c)


def sample():
    from lidar_pil import Grid
    import numpy as np

    dsm, dtm = Grid(ELEV / "dsm-2018-1m.tif"), Grid(ELEV / "dtm-2018-1m.tif")
    fr = Frame(LAT0, LON0)
    at = lambda g, u, v: g.at(*fr.ll(*en(u, v))) - DATUM

    def stats(pts):
        z = np.array([at(dsm, *p) for p in pts])
        g = np.array([at(dtm, *p) for p in pts])
        q = np.nanpercentile(z, [15, 50, 70, 90, 97])
        return [round(float(x), 2) for x in q] + [round(float(np.nanmin(g)), 2)]

    out = {}
    for n, (u0, u1, v0, v1, *_r) in list(BOXES.items()) + [
        (k, v) for k, v in TOPS.items()
    ]:
        us, vs = np.arange(u0 + 1.5, u1 - 1, 1.5), np.arange(v0 + 1.5, v1 - 1, 1.5)
        out[n] = stats([(u, v) for u in us for v in vs])
    for n, (u, v, r, _k) in SILOS.items():
        P = [
            (u + q * math.cos(a), v + q * math.sin(a))
            for q in (r * 0.55, r * 0.8)
            for a in np.arange(0, 6.28, 0.2)
        ]
        out[n] = stats(P)
    for n, (u, v) in STACKS.items():
        P = [
            (u + a, v + b) for a in np.arange(-4, 4.1, 1) for b in np.arange(-4, 4.1, 1)
        ]
        out[n] = [round(float(np.nanmax([at(dsm, *p) for p in P])), 2)] + stats(P)[-1:]
    u, v, r = DOME
    out["dome"] = [
        round(
            float(
                np.nanmedian(
                    [
                        at(dsm, u + q * r * math.cos(a), v + q * r * math.sin(a))
                        for a in np.arange(0.3, 6.28, 0.15)
                    ]
                )
            ),
            2,
        )
        for q in (0.0, 0.2, 0.4, 0.6, 0.8, 0.95)
    ] + [round(at(dtm, u - r - 6, v), 2)]
    for n, (a, b, w) in CONVEYORS.items():
        L = math.dist(a, b)
        d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        S, Z = [], []
        for s in np.arange(4, L - 3, 2.0):
            z = max(
                at(dsm, a[0] + d[0] * s - d[1] * t, a[1] + d[1] * s + d[0] * t)
                for t in (-1, 0, 1)
            )
            g = at(dtm, a[0] + d[0] * s, a[1] + d[1] * s)
            if z - g > 2.0:
                S.append(s)
                Z.append(z)
        k = np.ones(len(S), bool)
        S, Z = np.array(S), np.array(Z)
        for _ in range(4):
            co = np.polyfit(S[k], Z[k], 1)
            k = np.abs(Z - np.polyval(co, S)) < max(
                1.0, 2 * np.std((Z - np.polyval(co, S))[k])
            )
        out[n] = [
            round(float(np.polyval(co, 0)), 2),
            round(float(np.polyval(co, L)), 2),
            round(at(dtm, *a), 2),
            round(at(dtm, *b), 2),
            len(S),
        ]
    SAMPLES.write_text(json.dumps(out, indent=0), encoding="utf-8")
    for k, v in out.items():
        print(k, v)


def rect(u0, u1, v0, v1):
    return [en(u0, v0), en(u1, v0), en(u1, v1), en(u0, v1)]


def gable(m, u0, u1, v0, v1, along_u, y0, ye, yr, wall, roof):
    """Hall with walls to ye and a ridge at yr, along U or V."""
    um, vm = (u0 + u1) / 2, (v0 + v1) / 2
    P = lambda u, v, y: (en(u, v)[0], y, en(u, v)[1])
    c = P(um, vm, ye - 5.0)
    R = rect(
        u0, u1, v0, v1
    )  # walls only: a flat top under so shallow a roof would z-fight with it far out
    for a, b in zip(R, R[1:] + R[:1]):
        m.poly(
            [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], ye, b[1]), (a[0], ye, a[1])],
            wall,
            c,
        )
    if along_u:
        sides = [((u0, v0), (u1, v0)), ((u1, v1), (u0, v1))]
        ridge = ((u0, vm), (u1, vm))
        ends = [((u0, v0), (u0, v1), (u0, vm)), ((u1, v0), (u1, v1), (u1, vm))]
    else:
        sides = [((u0, v0), (u0, v1)), ((u1, v1), (u1, v0))]
        ridge = ((um, v0), (um, v1))
        ends = [((u0, v0), (u1, v0), (um, v0)), ((u0, v1), (u1, v1), (um, v1))]
    for (a, b), (r0, r1) in zip(sides, (ridge, ridge[::-1])):
        m.poly([P(*a, ye), P(*b, ye), P(*r1, yr), P(*r0, yr)], roof, c)
    for a, b, r in ends:
        m.poly([P(*a, ye), P(*b, ye), P(*r, yr)], wall, c)


def ringed(m, u, v, r, y0, y1, n, sw, top):
    cx, cz = en(u, v)
    frustum(m, circle(cx, cz, r, n), circle(cx, cz, r, n), y0, y1, sw, top)


def conveyor(m, a, b, w, ya, yb, ga, gb):
    """Enclosed gallery 2.6 m deep whose roof runs from ya to yb, on trestles."""
    (e0, n0), (e1, n1) = en(*a), en(*b)
    beam(m, (e0, ya - 1.3, n0), (e1, yb - 1.3, n1), w, 2.6, METAL)
    L = math.dist(a, b)
    k = max(1, round(L / 22.0))
    for i in range(1, k):
        f = i / k
        e, n, y, g = (
            e0 + f * (e1 - e0),
            n0 + f * (n1 - n0),
            ya + f * (yb - ya),
            ga + f * (gb - ga),
        )
        if y - 2.6 - g < 3.0:
            continue
        ox, oz = -(n1 - n0) / L * (w / 2 - 0.3), (e1 - e0) / L * (w / 2 - 0.3)
        for sg in (-1, 1):
            beam(
                m,
                (e + sg * ox * 1.5, g - 1.0, n + sg * oz * 1.5),
                (e + sg * ox, y - 2.6, n + sg * oz),
                0.5,
                0.5,
                GREY,
            )


def _tower(m, s):
    """Preheater tower, from the 2014 photo: a plain concrete shaft, open steel framing on its west end and north-east corner, and the
    top cyclone with its duct standing in a notch of the roof.  Levels from the LiDAR.
    """
    u0, u1, v0, v1, *_ = BOXES["preheater_low"]
    low, top = s["preheater_low"][1], s["preheater_top"][3]
    ub, uc = (
        u0 + 7.0,
        u0 + 15.5,
    )  # west edge of the shaft; east edge of its taller west part
    high = low + 7.0
    prism(m, rect(ub, uc, v0, v1 - 5.0), -1.5, high, PIERBEIGE, CONCD)
    prism(m, rect(uc, u1, v0 + 0.05, v1 - 5.05), -1.5, low, PIERBEIGE, CONCD)
    P = lambda u, v, y: (en(u, v)[0], y, en(u, v)[1])
    for a0, a1, b0, b1, h in (
        (u0, ub - 0.3, v0 + 1.0, v1 - 6.0, high + 3.0),
        (ub, u1, v1 - 4.6, v1, low - 2.0),
    ):
        posts = [(a, b) for a in (a0, a1) for b in (b0, (b0 + b1) / 2, b1)]
        for a, b in posts:
            beam(m, P(a, b, -1.0), P(a, b, h), 0.5, 0.5, GREY)
        y, k = 8.0, 0
        while y < h + 0.1:
            prism(m, rect(a0 - 0.4, a1 + 0.4, b0 - 0.4, b1 + 0.4), y - 0.35, y, GREY)
            for b in (b0, b1):  # one diagonal a storey, alternating
                p, q = (a0, a1) if k % 2 else (a1, a0)
                beam(m, P(p, b, y - 8.0), P(q, b, y - 0.4), 0.3, 0.3, GREY)
            y, k = y + 8.0, k + 1
    cu, cv = uc + 6.0, (v0 + v1) / 2 - 3.0
    cx, cz = en(cu, cv)
    cyl(m, cx, cz, 4.2, 4.2, low - 0.5, top - 5.0, METAL, n=16)
    frustum(
        m,
        circle(cx, cz, 4.2, 16),
        circle(cx, cz, 1.6, 16),
        top - 5.05,
        top - 2.5,
        METAL,
    )
    duct = [
        (cu, top - 3.0),
        (cu - 1.5, top - 0.8),
        (cu - 4.0, top),
        (cu - 6.5, top - 1.2),
        (cu - 8.0, top - 4.0),
        (cu - 8.5, high - 0.5),
    ]
    for (a, ya), (b, yb) in zip(duct, duct[1:]):
        beam(m, P(a, cv, ya), P(b, cv, yb), 2.4, 2.4, LROOF)


def _annex(m, s):
    """Silo block at the west end of the kiln hall, from the same photo: a row of low silos carrying a sheeted house with a domed silo."""
    u0, u1, v0, v1, *_ = BOXES["west_annex"]
    _p15, roof, _p70, _p90, top, g = s["west_annex"]
    base = roof - 9.0
    for v in (v0 + 5.0, v1 - 5.0):
        for i in range(4):
            cx, cz = en(u0 + 4.5 + i * (u1 - u0 - 9.0) / 3, v)
            cyl(m, cx, cz, 4.4, 4.4, g - 1.5, base + 0.1, CONC, n=14)
    prism(m, rect(u0, u1, v0, v1), base, roof, PIERBEIGE, CONCD)
    prism(
        m, rect(u0 - 0.3, u1 + 0.3, v0 - 0.3, v1 + 0.3), roof - 3.0, roof - 0.3, METAL
    )
    cx, cz = en((u0 + u1) / 2 + 3.0, (v0 + v1) / 2)
    cyl(m, cx, cz, 5.5, 5.5, roof - 0.5, top - 2.2, LROOF, n=18)
    frustum(
        m, circle(cx, cz, 5.5, 18), circle(cx, cz, 3.6, 18), top - 2.2, top - 0.7, LROOF
    )
    frustum(m, circle(cx, cz, 3.6, 18), circle(cx, cz, 0.8, 18), top - 0.7, top, LROOF)


def build():
    s = json.loads(SAMPLES.read_text(encoding="utf-8"))
    m = BMesh()
    for name, (u0, u1, v0, v1, wall, roof, kind) in BOXES.items():
        p15, p50, p70, p90, p97, g = s[name]
        y0 = g - 1.5
        if name == "clinker_monitor":
            y0 = s["clinker_hall"][1] - 1.0
        if name in ("preheater_low", "preheater_top", "west_annex"):
            continue  # _tower, _annex
        if kind == "flat":
            top = p50
            prism(m, rect(u0, u1, v0, v1), y0, top, wall, roof)
        else:
            gable(
                m,
                u0,
                u1,
                v0,
                v1,
                kind == "gu",
                y0,
                p15,
                max(p97, p15 + 0.5),
                wall,
                roof,
            )
    _tower(m, s)
    _annex(m, s)
    for name, (u, v, r, n) in SILOS.items():
        q = s[name]
        big = r > 10
        wall_top = q[0] if big else q[1]
        ringed(m, u, v, r, q[5] - 1.5, wall_top, n, CONC, CONCD)
        if big:  # shallow cone under the gallery
            cx, cz = en(u, v)
            frustum(
                m,
                circle(cx, cz, r - 0.4, n),
                circle(cx, cz, 4.0, n),
                wall_top - 0.05,
                wall_top + 5.0,
                CONCD,
            )
    for name, (u0, u1, v0, v1) in TOPS.items():
        base = {
            "clinker_gallery": "clinker_silo_1",
            "cement_gallery": "cement_silo_1",
        }.get(name, "load_1")
        y0 = s[base][0] - 1.0
        prism(m, rect(u0, u1, v0, v1), y0, s[name][1], METAL, LROOF)
        if (
            name == "cement_gallery"
        ):  # the south end stands on two legs in front of the finish mill
            for v in (46.0, 60.0):
                for u in (u0 + 1.0, u1 - 1.0):
                    e, n = en(u, v)
                    beam(m, (e, -1.0, n), (e, y0 + 0.5, n), 0.9, 0.9, CONC)
    for name, (u, v) in STACKS.items():
        top, g = s[name]
        cx, cz = en(u, v)
        frustum(
            m,
            circle(cx, cz, 2.2, 14),
            circle(cx, cz, 1.8, 14),
            g - 1.0,
            top,
            PIERBEIGE,
            DGREY,
        )
        for y in (top - 4.5, 26.0):  # platforms
            cyl(m, cx, cz, 2.9, 2.9, y - 0.3, y, GREY, n=14)
    # storage dome: ring wall, then the LiDAR profile
    u, v, r = DOME
    *h, g = s["dome"]
    cx, cz = en(u, v)
    prof = [(r, h[5])] + [
        (q * r, y) for q, y in ((0.8, h[4]), (0.6, h[3]), (0.4, h[2]), (0.2, h[1]))
    ]
    ringed(m, u, v, r, g - 2.0, h[5], 28, METAL, WHITEST)
    for (ra, ya), (rb, yb) in zip(prof, prof[1:]):
        A, B = circle(cx, cz, ra, 28), circle(cx, cz, rb, 28)
        for i in range(28):
            k = (i + 1) % 28
            m.poly(
                [
                    (A[i][0], ya, A[i][1]),
                    (A[k][0], ya, A[k][1]),
                    (B[k][0], yb, B[k][1]),
                    (B[i][0], yb, B[i][1]),
                ],
                WHITEST,
                (cx, 0.0, cz),
            )
    ra, ya = prof[-1]
    A = circle(cx, cz, ra, 28)
    for i in range(28):
        k = (i + 1) % 28
        m.poly(
            [(A[i][0], ya, A[i][1]), (A[k][0], ya, A[k][1]), (cx, h[0], cz)],
            WHITEST,
            (cx, 0.0, cz),
        )
    for name, (a, b, w) in CONVEYORS.items():
        ya, yb, ga, gb, _n = s[name]
        conveyor(m, a, b, w, ya, yb, ga, gb)
    fr = Frame(LAT0, LON0)
    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[(MODEL, m)],
        frame=fr,
        views=[("a", 150.0, 8.0), ("b", 200.0, 30.0), ("c", 330.0, 35.0)],
        preview=dict(span=720.0, water=False),
    )


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
