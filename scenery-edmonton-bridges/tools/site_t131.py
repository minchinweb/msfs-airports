"""T131 87 Avenue elevated guideway (Valley Line West, under construction in 2026, modelled finished) with the West Edmonton Mall (P163)
and Misericordia (P164) stations.  Reference: docs/edmonton-bridges/reference/T131-87-avenue/ (HANDOFF-T2.md).

Sourced:
  * plan: the OSM construction ways (geometry.json `osm_added_2026_12_21`); the axis is the mean line of the two tracks, west to east;
    station extents are the OSM platform ways (104 m and 108 m long);
  * form: one constant-depth precast segmental box girder under both tracks, simple spans, 46 Y piers, spans of 36 to 40 m (Parsons,
    Marigold, ReNew Canada); the published photographs show inclined webs, wide wings and Y piers with a tie beam across the arms;
  * stations: side platforms on box beams 1.4 m deep in five spans, longest about 26 m and 24 m (Spannovation); round columns, white
    fascia, curved glazed shell on white ribs with a timber soffit, glazed ground-floor hall (the City's renderings);
  * ground: 2018 LiDAR (elevation/t131-samples.json, `python -I site_t131.py --sample`, needs the gitignored clip);
  * at least 5.5 m over the streets (docs/edmonton-bridges/lrt.md).
Assumed: every other dimension, notably girder 2.4 m deep and 10.4 m wide, the rail level (5.9 m clear under the girder on the line),
4.5 % approach grades, abutments 3.4 m high at the OSM bridge ends with walled fill beyond, pier stations, shell and hall sizes.
S = metres from the west end of the OSM bridge ways, t positive = north.
"""

import json
import math
import sys

from bridgelib import *
from site_t127 import _closest, sweep

CODE, TITLE = "T131", "87 Avenue elevated guideway and stations"
REF = ROOT / "docs/edmonton-bridges/reference/T131-87-avenue"
SAMPLES = REF / "elevation/t131-samples.json"
LAT0, LON0 = 53.5205, -113.6200
DATUM = 670.00
WAYS_A = (674098690, 1194657487, 1165499032)  # north track, each mapped east to west
WAYS_B = (672849773, 1194657488, 1165499031)  # south track, west to east
PLATFORMS = {"WEM": (1383516585, 1383516586), "MIS": (1383516592, 1383516593)}

DEPTH, HALF_W = 2.4, 5.2  # box girder depth and half width of its top slab
RAIL = 0.45  # rail top above the slab
CLEAR = 5.9  # under the girder, on the line
GRADE, END_H = 0.045, 3.4  # approach grade; deck above the ground at the bridge ends
SPAN = 40.0
# piers either side of the crossings: 178 Street, 87 Avenue, the mall's bus and car entrances (read off the 2019 aerial), 170 Street
# with a pier in its median, and 165 Street
STREET_PIERS = (87.0, 125.0, 266.0, 304.0, 614.0, 652.0, 731.0, 769.0, 961.0, 999.0, 1027.0, 1066.0, 1103.0, 1141.0, 1261.0, 1303.5, 1341.0, 1724.0, 1762.0)  # fmt: skip
PLAT_Y = RAIL + 0.35
PLAT_IN, PLAT_OUT = 3.95, 9.0  # platform edges from the axis


def _ways():
    g = json.loads((REF / "geometry.json").read_text(encoding="utf-8"))
    g = g["osm_added_2026_12_21"]
    return g, {w["osm_way"]: w["nodes"] for k in g for w in g[k]}


def _setup():
    """Frame, axis, station of the bridge's west end, bridge length, street crossings, platform extents."""
    g, W = _ways()
    fr = Frame(LAT0, LON0)

    def join(parts):
        out = []
        for p in parts:
            out += p if not out else p[1:]
        return fr.axis(out)

    A = join([W[i][::-1] for i in WAYS_A])
    B = join([W[i] for i in WAYS_B])
    pts = []
    n = int(A.L // 8)
    for i in range(n + 1):
        a = A.en(A.L * i / n)
        b = B.en(min(max(_closest(B, *a)[0], 0.0), B.L))
        pts.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    ax = Axis(pts)
    o = _closest(ax, *fr.en(*W[WAYS_B[1]][0]))[0]
    L = _closest(ax, *fr.en(*W[WAYS_B[1]][-1]))[0] - o
    plats = {}
    for k, ids in PLATFORMS.items():
        s = [_closest(ax, *fr.en(*p))[0] - o for i in ids for p in W[i]]
        plats[k] = (min(s), max(s))
    cross = []
    for w in g["roads"]:
        q = [_closest(ax, *fr.en(*p)) for p in w["nodes"]]
        for (s0, t0), (s1, t1) in zip(q[:-1], q[1:]):
            if t0 * t1 < 0 and abs(t0) < 60 and abs(t1) < 80:
                s = s0 + (s1 - s0) * t0 / (t0 - t1) - o
                if 5 < s < L - 5:
                    cross.append(s)
    return fr, ax, o, L, sorted(cross), plats


def sample():
    """2018 bare earth every 2 m along the axis, at the axis and 6 m either side."""
    from lidar_pil import Grid

    fr, ax, o, L, cross, plats = _setup()
    dtm = Grid(REF / "elevation/dtm-2018-1m.tif")
    rows = []
    S = -o
    while S <= ax.L - o:
        rows.append([round(S, 1)] + [round(dtm.at(*fr.ll(*ax.en(o + S, t))), 2) for t in (-6, 0, 6)])  # fmt: skip
        S += 2.0
    note = "2018 LiDAR bare earth along the mean line of the two tracks (site_t131): [S m from the west end of the bridge ways, south 6 m, axis, north 6 m]"
    SAMPLES.write_text(json.dumps(dict(note=note, rows=rows), separators=(",", ":")), encoding="utf-8")  # fmt: skip
    print(len(rows), "rows, S %.0f to %.0f" % (rows[0][0], rows[-1][0]))


def _levels(L, plats):
    """Ground (highest of the three samples) and slab top against S, both above the datum."""
    rows = json.loads(SAMPLES.read_text(encoding="utf-8"))["rows"]
    rows = [r for r in rows if all(v == v for v in r)]
    g_hi = profile([(r[0], max(r[1:]) - DATUM) for r in rows])
    g_ax = profile([(r[0], r[2] - DATUM) for r in rows])
    ss = [r[0] for r in rows]
    # free line: the highest ground within 25 m plus clearance and girder, then averaged over 80 m
    need = [max(g_hi(s + d) for d in range(-24, 25, 6)) + CLEAR + DEPTH for s in ss]
    k = 20
    free = [sum(need[max(0, i - k) : i + k + 1]) / len(need[max(0, i - k) : i + k + 1]) for i in range(len(ss))]  # fmt: skip
    w0, e0 = g_ax(0.0) + END_H, g_ax(L) + END_H
    y = [min(f, w0 + GRADE * s, e0 + GRADE * (L - s)) for s, f in zip(ss, free)]
    k = 10
    y = [sum(y[max(0, i - k) : i + k + 1]) / len(y[max(0, i - k) : i + k + 1]) for i in range(len(ss))]  # fmt: skip
    # level platforms: the highest level along each, blended out over 60 m
    for a, b in plats.values():
        top = max(v for s, v in zip(ss, y) if a <= s <= b)
        for i, s in enumerate(ss):
            u = max(a - s, s - b, 0.0) / 60.0
            if u < 1:
                w = 1 - u * u * (3 - 2 * u)
                y[i] += (top - y[i]) * w
    return g_hi, g_ax, profile(list(zip(ss, y)))


def _piers(plats):
    """Pier stations: station bents at five equal spans; on the line the piers beside the streets, then equal spans of about SPAN."""
    ends = sorted(p for a, b in plats.values() for p in (a - 1.0, b + 1.0))
    bents = [a + (b - a) * j / 5 for a, b in zip(ends[::2], ends[1::2]) for j in range(6)]  # fmt: skip
    return bents, sorted(STREET_PIERS + tuple(ends))


def _line_piers(L, bents, marks):
    line = [s for s in marks if min(abs(s - b) for b in bents) > 0.5]
    stops = [0.0] + marks + [L]
    for a, b in zip(stops[:-1], stops[1:]):
        if any(a + 1 < s < b - 1 for s in bents):
            continue  # inside a station
        n = math.ceil((b - a) / SPAN - 0.08)
        line += [a + (b - a) * j / n for j in range(1, n)]
    return sorted(line)


def _girder(m, ax, a, b, y):
    """One simple span of the segmental box: wings, haunches and an inclined-web box."""
    ss = ax.stations(a, b, 10.0)
    sweep(m, ax, ss, lambda s: [(-HALF_W, y(s) - 0.28), (HALF_W, y(s) - 0.28), (HALF_W, y(s)), (-HALF_W, y(s))], CONC)  # fmt: skip
    sweep(m, ax, ss, lambda s: [(-3.0, y(s) - 0.65), (3.0, y(s) - 0.65), (4.9, y(s) - 0.27), (-4.9, y(s) - 0.27)], CONC)  # fmt: skip
    sweep(m, ax, ss, lambda s: [(-2.2, y(s) - DEPTH), (2.2, y(s) - DEPTH), (2.99, y(s) - 0.64), (-2.99, y(s) - 0.64)], [CONCD, CONC, CONC, CONC])  # fmt: skip


def _y_pier(m, ax, s, ytop, g):
    """Shaft, two arms and the tie beam across them; bearings on top."""
    hw = 0.9
    h = ytop - g
    yf = g + 0.42 * h
    q = lambda t0, t1, w=hw: [ax.en(s - w, t0), ax.en(s + w, t0), ax.en(s + w, t1), ax.en(s - w, t1)]  # fmt: skip
    prism(m, q(-1.35, 1.35), g - 1.5, yf, CONC)
    for sg in (-1, 1):
        frustum(m, q(*sorted((0.0, sg * 1.35))), q(*sorted((sg * 1.75, sg * 2.95))), yf, ytop - 0.8, CONC)  # fmt: skip
        ribbon(m, ax, s - 0.5, s + 0.5, sg * 1.6 - 0.45, sg * 1.6 + 0.45, ytop - 0.02, ytop + 0.25, CONCD)  # fmt: skip
    prism(m, q(-3.0, 3.0, hw + 0.02), ytop - 0.82, ytop, CONC)


def _bent(m, ax, s, ytop, g):
    """Station bent: cap beam on two round columns."""
    ribbon(m, ax, s - 0.9, s + 0.9, -8.2, 8.2, ytop - 1.5, ytop, CONC)
    for t in (-6.2, 6.2):
        e, n = ax.en(s, t)
        cyl(m, e, n, 0.8, 0.8, g - 1.5, ytop - 1.45, CONC, n=16)


# half outline of the station shell: offset from the axis, height above the rail
SHELL = [(9.1, -0.9), (9.75, 1.0), (9.85, 2.8), (9.2, 4.6), (7.6, 5.9), (4.5, 6.55), (0.0, 6.8)]  # fmt: skip


def _shell(m, ax, a, b, y, grow, opaque_from, rib_step=5.2):
    """Curved shell in panels on white ribs.  opaque_from: outline panel index from which the roof is solid with a timber soffit."""
    pts = [(t + grow, v) for t, v in SHELL[:-1]] + [SHELL[-1]]
    ss = ax.stations(a, b, 13.0)
    for sg in (-1, 1):
        for i in range(len(pts) - 1):
            (t0, v0), (t1, v1) = pts[i], pts[i + 1]
            solid = i >= opaque_from
            th = 0.35 if solid else 0.12
            ln = math.hypot(t1 - t0, v1 - v0)
            nt, nv = -(v1 - v0) / ln * th, (t1 - t0) / ln * th  # inwards
            if nt * t0 > 0 and nt * (t0 + t1) > 0:
                nt, nv = -nt, -nv
            sweep(
                m,
                ax,
                ss,
                lambda s: [
                    (sg * t0, y(s) + RAIL + v0),
                    (sg * t1, y(s) + RAIL + v1),
                    (sg * (t1 + nt), y(s) + RAIL + v1 + nv),
                    (sg * (t0 + nt), y(s) + RAIL + v0 + nv),
                ],
                [WHITEST, WHITE, TIMBER, WHITE] if solid else GLASS,
            )
    k = max(1, round((b - a) / rib_step))
    for j in range(k + 1):
        s = a + (b - a) * j / k
        for sg in (-1, 1):
            for (t0, v0), (t1, v1) in zip(pts[:-1], pts[1:]):
                beam(m, ax.p3(s, sg * (t0 + 0.06), y(s) + RAIL + v0), ax.p3(s, sg * (t1 + 0.06), y(s) + RAIL + v1 + 0.05), 0.28, 0.3, WHITEST)  # fmt: skip


def _station(m, ax, a, b, y, g, mall):
    """Platforms, fascia, shell, end portals, the ground-floor hall and the street-side screen."""
    for sg in (-1, 1):
        lo, hi = sorted((sg * 5.35, sg * PLAT_OUT))
        ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 1.4, lambda s: y(s) + 0.1, CONC, step=13.0)  # fmt: skip
        lo, hi = sorted((sg * PLAT_IN, sg * PLAT_OUT))
        ribbon(m, ax, a, b, lo, hi, lambda s: y(s) + 0.1, lambda s: y(s) + PLAT_Y, CONC, step=13.0, sw_top=PANEL)  # fmt: skip
        lo, hi = sorted((sg * PLAT_IN, sg * (PLAT_IN + 0.6)))
        ribbon(m, ax, a, b, lo, hi, lambda s: y(s) + PLAT_Y + 0.01, lambda s: y(s) + PLAT_Y + 0.03, YELLOW, step=13.0)  # fmt: skip
        lo, hi = sorted((sg * (PLAT_OUT + 0.02), sg * (PLAT_OUT + 0.35)))
        ribbon(m, ax, a, b, lo, hi, lambda s: y(s) - 1.7, lambda s: y(s) + RAIL - 0.2, WHITEST, step=13.0)  # fmt: skip
    _shell(m, ax, a, b, y, 0.3, 3 if mall else 5)
    # ground-floor hall: glass, white mullions, under the platforms
    ln = b - a
    h0, h1 = (a + 0.10 * ln, a + 0.62 * ln) if mall else (a + 0.48 * ln, a + 0.90 * ln)
    top = y(h0) - 1.45  # just under the platform beams, round the cap ends
    ribbon(m, ax, h0, h1, -8.4, 8.4, g - 0.5, top, GLASS, step=0, sw_top=WHITE)
    k = round((h1 - h0) / 4.5)
    for j in range(k + 1):
        s = h0 + (h1 - h0) * j / k
        for sg in (-1, 1):
            beam(m, ax.p3(s, sg * 8.42, g), ax.p3(s, sg * 8.42, top), 0.22, 0.22, WHITE)
    # screen over the stairs on the 87 Avenue (south) side, standing out from the shell; it reaches lower at the mall
    c0, c1 = (a + 0.40 * ln, a + 0.62 * ln) if mall else (a + 0.55 * ln, a + 0.88 * ln)
    low = -4.6 if mall else -2.6
    prof = [(9.6, low), (11.6, low + 1.2), (12.2, 0.6), (12.0, 3.2), (10.9, 5.2), (9.0, 6.1)]  # fmt: skip
    ss = [c0, (c0 + c1) / 2, c1]
    for (t0, v0), (t1, v1) in zip(prof[:-1], prof[1:]):
        sweep(m, ax, ss, lambda s: [(-t0, y(s) + v0), (-t1, y(s) + v1), (-t1 + 0.15, y(s) + v1), (-t0 + 0.15, y(s) + v0)], PANEL)  # fmt: skip
    for s in ss:
        for (t0, v0), (t1, v1) in zip(prof[:-1], prof[1:]):
            beam(m, ax.p3(s, -t0, y(s) + v0), ax.p3(s, -t1, y(s) + v1), 0.3, 0.3, WHITEST)  # fmt: skip
    for s in (c0, c1):  # closed ends
        for (t0, v0), (t1, v1) in zip(prof[:-1], prof[1:]):
            m.poly([ax.p3(s, -9.3, y(s) + v0), ax.p3(s, -9.3, y(s) + v1), ax.p3(s, -t1, y(s) + v1), ax.p3(s, -t0, y(s) + v0)], GLASS, ax.p3((c0 + c1) / 2, -9.5, y(s)))  # fmt: skip


def build():
    fr, ax, o, L, cross, plats = _setup()
    g_hi, g_ax, yS = _levels(L, plats)
    bents, marks = _piers(plats)
    line = _line_piers(L, bents, marks)
    y = lambda s: yS(s - o)
    m = BMesh()
    # girders, one simple span at a time, 6 cm joints
    stops = sorted([0.0] + line + bents + [L])
    for a, b in zip(stops[:-1], stops[1:]):
        _girder(m, ax, o + a + 0.03, o + b - 0.03, y)
    for s in line:
        _y_pier(m, ax, o + s, yS(s) - DEPTH - 0.25, g_ax(s))
    for s in bents:
        _bent(m, ax, o + s, yS(s) - DEPTH - 0.02, g_ax(s))
    # abutments and walled fill beyond, down to 0.3 m above the ground
    ends = []
    for S0, sg in ((0.0, -1), (L, 1)):
        S = S0
        while yS(S) - g_ax(S) > 0.3 and 2 < o + S < ax.L - 2:
            S += 2.0 * sg
        ends.append(S)
        a, b = sorted((o + S0, o + S))
        ribbon(m, ax, a, b, -HALF_W + 0.2, HALF_W - 0.2, lambda s: min(g_ax(s - o), y(s)) - 1.0, lambda s: y(s) - 0.02, PIERBEIGE, step=10.0, sw_top=BALLAST)  # fmt: skip
    a, b = o + ends[0], o + ends[1]
    # tracks
    for tc in (-2.35, 2.35):
        ribbon(m, ax, a, b, tc - 1.2, tc + 1.2, lambda s: y(s) - 0.01, lambda s: y(s) + 0.2, CONCD, step=20.0, caps=False)  # fmt: skip
        for r in (-0.72, 0.72):
            ribbon(m, ax, a, b, tc + r - 0.04, tc + r + 0.04, lambda s: y(s) + 0.15, lambda s: y(s) + RAIL, RAILSTEEL, step=20.0, caps=False)  # fmt: skip
    # kerbs and railings outside the stations
    st = sorted(plats.values())
    runs = [(ends[0], st[0][0]), (st[0][1], st[1][0]), (st[1][1], ends[1])]
    for p, q in runs:
        for sg in (-1, 1):
            t = sg * (HALF_W - 0.18)
            ribbon(m, ax, o + p, o + q, t - 0.17, t + 0.17, lambda s: y(s) - 0.05, lambda s: y(s) + 0.35, CONC, step=20.0)  # fmt: skip
            railing(m, ax, o + p, o + q, t, lambda s: y(s) + 0.33, h=0.95, post_step=4.0, sw_post=RAILSTEEL, rails=2, step=20.0, post_w=0.08)  # fmt: skip
    # centre catenary poles over the piers, with contact wires
    poles = [s for s in line] + [a for a, _ in st] + [b for _, b in st]
    poles += [S0 + sg * d for S0, sg, e in ((0, -1, ends[0]), (L, 1, ends[1])) for d in (4, 40, 80, 120) if d < abs(e - S0)]  # fmt: skip
    poles.sort()
    inside = lambda s: any(a - 0.5 <= s <= b + 0.5 for a, b in st)
    for s in poles:
        if not inside(s):
            beam(
                m,
                ax.p3(o + s, 0, yS(s)),
                ax.p3(o + s, 0, yS(s) + 7.2),
                0.28,
                0.28,
                GREY,
            )
            beam(m, ax.p3(o + s, -2.35, yS(s) + 6.4), ax.p3(o + s, 2.35, yS(s) + 6.4), 0.12, 0.12, GREY)  # fmt: skip
    for p, q in zip(poles[:-1], poles[1:]):
        for t in (-2.35, 2.35):
            beam(m, ax.p3(o + p, t, yS(p) + RAIL + 5.3), ax.p3(o + q, t, yS(q) + RAIL + 5.3), 0.04, 0.04, LAMP)  # fmt: skip
    for k, (p, q) in plats.items():
        _station(m, ax, o + p, o + q, y, min(g_ax(p + (q - p) * j / 8) for j in range(9)), k == "WEM")  # fmt: skip
    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[("br_t131_87_avenue", m)],
        frame=fr,
        axis=ax,
        stations=tuple(ends),
    )


def check():
    fr, ax, o, L, cross, plats = _setup()
    g_hi, g_ax, y = _levels(L, plats)
    bents, marks = _piers(plats)
    line = _line_piers(L, bents, marks)
    print("L %.1f, platforms %s" % (L, {k: tuple(round(v) for v in p) for k, p in plats.items()}))  # fmt: skip
    print("Y piers %d, station bents %d" % (len(line), len(bents)))
    stops = sorted([0.0] + line + bents + [L])
    sp = [b - a for a, b in zip(stops[:-1], stops[1:])]
    print("spans %d, %.1f to %.1f m" % (len(sp), min(sp), max(sp)))
    for c in cross:
        clr = min(y(c + d) - DEPTH - g_hi(c + d) for d in range(-10, 11, 2))
        print("street S %.0f clearance %.2f, nearest pier %.1f m" % (c, clr, min(abs(c - s) for s in line + bents)))  # fmt: skip
    ss = range(0, int(L) + 1, 4)
    print("deck above ground %.1f to %.1f m; deck %.1f to %.1f" % (min(y(s) - g_ax(s) for s in ss), max(y(s) - g_ax(s) for s in ss), DATUM + min(map(y, ss)), DATUM + max(map(y, ss))))  # fmt: skip
    print("steepest grade %.1f %%" % max(abs(y(s + 20) - y(s)) * 5 for s in ss))
    for k, (a, b) in plats.items():
        v = [y(a + (b - a) * j / 10) for j in range(11)]
        print(k, "platform level range %.2f m" % (max(v) - min(v)))


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
    if "--check" in sys.argv:
        check()
