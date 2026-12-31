"""H37 87 Avenue over Anthony Henday Drive (Alberta 85007-1) and T132, the Valley Line West LRT bridge on its south side (under
construction in 2026, modelled finished).  Reference: docs/edmonton-bridges/reference/H37-henday-87-avenue/ (HANDOFF-T2.md).

Sourced:
  * plan: OSM ways in geometry.json; deck edges, footway, median and pier line checked on the 2018 LiDAR and the 2019 aerial;
  * H37: Alberta Structure-Export.csv: 2005, two spans of 51 and 48.5 m, concrete NU girders, 16 deg skew; deck level from the 2018 LiDAR;
  * T132: project agreement, Schedule 5 Part 4, 4-3.3: south of the road bridge, pier and abutments in line with it, at least 5.7 m
    clear and 0.2 m more than the road bridge, egress both sides.  Girders were set in January 2024 (ReNew Canada).
Assumed: which end has the longer span (the shorter west one puts the pier on the median centre), girder counts and depths, pier
columns, parapets; for T132 the girder type (concrete), deck width and level, walled approach fills at 4 %,
and the 2.3 m shift south of the OSM tracks that the agreement's 10 m between the decks needs.
S = metres along the road bridge from the west end of its OSM ways, t positive = north.  Datum 688.00 m.
"""

import json
import math
import sys

from bridgelib import *
from interchange import DIVE, eased, short_road, short_segs
from site_t127 import _closest

CODE, TITLE = "H37", "87 Avenue over Anthony Henday Drive, with the LRT bridge (T132)"
F = "H37-henday-87-avenue"
REF = ROOT / "docs/edmonton-bridges/reference" / F
SAMPLES = REF / "elevation/h37-samples.json"
LAT0, LON0 = 53.5228, -113.6592
DATUM = 688.00
EB, WB = (22916058, 22916059, 930880521, 458699016), (930880519, 103697918, 103697908)
LRT_A = (1211969669, 1194657608, 672849773)  # west to east
LRT_B = (674098690, 1194657609, 1194657606)  # east to west
SKEW = 0.277  # tan of the skew, from the Henday carriageways
WEST, PIER, EAST = 8.5, 57.0, 108.0  # on the road bridge's axis
T_LO, T_HI = -15.4, 11.7  # deck edges
WALK = -11.9  # inner edge of the footway
SLAB, DEPTH = 0.25, 2.2
LRT_W, LRT_D = 11.8, 2.0
LRT_UP = 0.35  # LRT slab above the road deck line
LRT_SHIFT = (
    -2.3
)  # the OSM tracks, moved south to keep the agreement's 10 m between the decks
APPROACH = 150.0
GRADE = 0.04


class Skew(Axis):
    """Straight axis whose cross-sections lie along the Henday, not square to the deck."""

    def en(self, s, t=0.0):
        return Axis.en(self, s - SKEW * t, t)


def _mean(fr, a, b):
    """Mean line of two roughly parallel polylines running the same way."""
    A, B = fr.axis(a), fr.axis(b)
    pts = []
    n = int(A.L // 6)
    for i in range(n + 1):
        p = A.en(A.L * i / n)
        q = B.en(min(max(_closest(B, *p)[0], 0.0), B.L))
        c = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        # the nearest point jumps where the mapped lines bend: keep only points at least 4 m further along
        _e, _n, de, dn = A.at(A.L * i / n)
        if not pts or (c[0] - pts[-1][0]) * de + (c[1] - pts[-1][1]) * dn > 4.0:
            pts.append(c)
    return Axis(pts)


def _shift(ax, t):
    """The axis moved sideways, resampled about every 6 m."""
    n = int(ax.L // 6)
    return Axis([ax.en(ax.L * i / n, t) for i in range(n + 1)])


def _join(ways, rev=False):
    out = []
    for w in ways:
        p = find_way(F, w)
        out += p if not out else p[1:]
    return out[::-1] if rev else out


def _setup():
    fr = Frame(LAT0, LON0)
    eb, wb = find_way(F, EB[1]), find_way(F, WB[1])[::-1]
    mid = [tuple((fr.en(*p)[i] + fr.en(*q)[i]) / 2 for i in (0, 1)) for p, q in zip(eb, wb)]  # fmt: skip
    br = Skew(mid)
    road = _mean(fr, _join(EB), _join(WB, True))
    lrt = _mean(fr, _join(LRT_A), _join(LRT_B, True))
    lrt = _shift(lrt, LRT_SHIFT)
    a, b = find_way(F, LRT_A[1]), find_way(F, LRT_B[1])[::-1]
    lb = Axis([tuple((fr.en(*p)[i] + fr.en(*q)[i]) / 2 for i in (0, 1)) for p, q in zip(a, b)])  # fmt: skip
    lb = Skew([lb.en(0.0, LRT_SHIFT), lb.en(lb.L, LRT_SHIFT)])

    def on_lrt(S):
        """Station on the LRT bridge axis of the line through S on the road bridge, parallel to the Henday."""
        e0, n0 = br.en(S, 0.0)
        e1, n1 = br.en(S, -60.0)
        x, z, de, dn = lb.at(0.0)
        den = (e1 - e0) * dn - (n1 - n0) * de
        u = ((x - e0) * dn - (z - n0) * de) / den
        return (e0 + u * (e1 - e0) - x) * de + (n0 + u * (n1 - n0) - z) * dn

    return fr, br, road, lrt, lb, [on_lrt(S) for S in (WEST, PIER, EAST)]


def ydeck(S):
    """Road deck top against S: parabola through the 2018 first returns on the travel lanes."""
    return 9.28 - 0.45 * ((S - 57.0) / 55.0) ** 2


def sample():
    """2018 LiDAR along the road and LRT axes and at the piers (needs the gitignored clips)."""
    from lidar_pil import Grid

    dtm, dsm = (Grid(REF / ("elevation/%s-2018-1m.tif" % k)) for k in ("dtm", "dsm"))
    fr, br, road, lrt, lb, st = _setup()
    at = lambda g, ax, s, t: g.at(*fr.ll(*ax.en(s, t))) - DATUM
    out = {}
    for name, ax, inner, outer in (("road", road, (-6, 0, 6), (24, 30, 36)), ("lrt", lrt, (-5, 0, 5), (12, 16, 20))):  # fmt: skip
        rows = []
        for i in range(int(ax.L / 4) + 1):
            s = 4.0 * i
            mid = [at(dtm, ax, s, t) for t in inner]
            side = [min(at(dtm, ax, s, sg * t) for t in outer) for sg in (1, -1)]
            rows.append([s] + [round(v, 2) for v in (max(mid), min(mid), side[0], side[1])])  # fmt: skip
        out[name] = [r for r in rows if all(v == v for v in r)]
    out["under"] = [[s, t, round(at(dtm, br, s, t), 2)] for s in range(28, 104, 4) for t in (-36, -30, -24, -15, -8, 0, 8, 12)]  # fmt: skip
    out["deck"] = [[s, round(at(dsm, br, s, t), 2)] for s in range(12, 108, 6) for t in (-6, 6)]  # fmt: skip
    out["note"] = "2018 LiDAR, metres above 688.00: road and lrt rows are [station, highest and lowest bare earth on the formation, lowest bare earth to the north and south]; under = bare earth [S, t, y]; deck = first returns [S, y]"  # fmt: skip
    SAMPLES.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in out.items()})


def _girders(m, ax, a, b, y, lo, hi, n, depth):
    """Concrete I girders: web, bulb and top flange."""
    for i in range(n):
        t = lo + (hi - lo) * i / (n - 1)
        for hw, y0, y1 in ((0.45, depth, depth - 0.3), (0.12, depth - 0.29, 0.14), (0.6, 0.15, -0.02)):  # fmt: skip
            ribbon(m, ax, a, b, t - hw, t + hw, lambda s: y(s) - SLAB - y0, lambda s: y(s) - SLAB - y1, CONC, step=0, sw_bot=CONCD)  # fmt: skip


def _pier(m, ax, s, ycap, ground, half, cols, t0=0.0):
    ribbon(m, ax, s - 0.9, s + 0.9, t0 - half, t0 + half, ycap - 1.5, ycap, CONC, step=0)  # fmt: skip
    for i in range(cols):
        t = t0 - half + 1.6 + (2 * half - 3.2) * i / (cols - 1)
        e, n = ax.en(s, t)
        cyl(m, e, n, 0.6, 0.6, ground - 1.0, ycap - 1.45, CONC, n=16)


def _road_bridge(m, br, road, smp):
    y = ydeck
    ground = min(v for s, t, v in smp["under"] if abs(s - PIER) < 6 and t > -16)
    ribbon(m, br, WEST - 0.6, EAST + 0.6, T_LO, T_HI, lambda s: y(s) - SLAB, y, CONC, step=10.0, sw_top=ASPHALT, sw_bot=CONCD)  # fmt: skip
    for a, b in ((WEST, PIER - 0.04), (PIER + 0.04, EAST)):
        _girders(m, br, a, b, y, T_LO + 1.3, T_HI - 1.3, 10, DEPTH)
    # raised median, footway, barriers and the footway railing
    ribbon(m, br, WEST - 0.6, EAST + 0.6, -2.6, 2.6, y, lambda s: y(s) + 0.18, CONC, step=10.0)  # fmt: skip
    ribbon(m, br, WEST - 0.6, EAST + 0.6, T_LO + 0.01, WALK, y, lambda s: y(s) + 0.2, CONC, step=10.0)  # fmt: skip
    for t in (WALK + 0.2, T_HI - 0.25):
        ribbon(m, br, WEST - 0.6, EAST + 0.6, t - 0.22, t + 0.22, lambda s: y(s) + 0.01, lambda s: y(s) + 0.85, CONC, step=10.0)  # fmt: skip
    railing(m, br, WEST - 0.6, EAST + 0.6, T_LO + 0.2, lambda s: y(s) + 0.2, h=1.3, post_step=2.5, sw_post=RAILSTEEL, rails=3, step=10.0, post_w=0.08)  # fmt: skip
    # lines
    lanes = ((-10.9, -3.0), (3.0, 10.9))
    for lo, hi in lanes:
        lane_dashes(m, br, WEST, EAST, lo, hi, 2, y)
        for t in (lo, hi):
            sw = YELLOWR if abs(t) < 4 else WHITE
            ribbon(m, br, WEST - 0.6, EAST + 0.6, t - 0.08, t + 0.08, y, lambda s: y(s) + 0.02, sw, step=10.0, caps=False)  # fmt: skip
    _pier(m, br, PIER, y(PIER) - SLAB - DEPTH - 0.05, ground, 12.6, 6, (T_LO + T_HI) / 2)  # fmt: skip
    for s0, s1 in ((WEST - 1.6, WEST - 0.6), (EAST + 0.6, EAST + 1.6)):  # abutments
        ribbon(m, br, s0, s1, T_LO, T_HI, ground - 1.0, lambda s: y(s) - 0.12, CONC, step=0)  # fmt: skip
    for s, sg in ((WEST, -1), (EAST, 1)):  # bearing seats
        a, b = sorted((s - sg * 0.6, s + sg * 0.62))
        ribbon(m, br, a, b, T_LO + 0.1, T_HI - 0.1, ground - 0.9, y(s) - SLAB - DEPTH - 0.03, CONC, step=0)  # fmt: skip
        a, b = sorted((s + sg * 1.6, s + sg * 9.0))  # approach slab, skewed end
        ribbon(m, br, a, b, T_LO, T_HI, lambda q: y(q) - 0.5, lambda q: y(q) - 0.02, CONC, step=0, sw_top=ASPHALT)  # fmt: skip
    # approach roads, square-ended, starting under the slab
    rows = smp["road"]
    o = _closest(road, *br.en(0.0))[0]
    crown = profile([(r[0], r[1] - 0.1) for r in rows])
    gl, gr = (profile([(r[0], r[k]) for r in rows]) for k in (3, 4))

    def yr(s):
        S = s - o
        d = max(WEST - S, S - EAST, 0.0)
        u = min(1.0, d / 40.0)
        end = y(WEST if S < 57 else EAST) - 0.15
        # the deck's own fall for the first metres, then the surveyed road
        near = y(S) - 0.15 if d < 14 else end - 0.12
        return near * (1 - u) + (crown(s)) * u

    tc = (T_LO + T_HI) / 2
    shifted = _shift(road, tc)
    k = shifted.L / road.L
    lo, hi = rows[0][0] + 1, rows[-1][0] - 1
    w = lambda s: T_HI - T_LO
    f = lambda g: lambda s: g(s / k)
    for a, b, fade in ((max(lo, o + WEST - APPROACH), o + WEST - 3.0, (60.0, 0.0)), (o + EAST + 3.0, min(hi, o + EAST + APPROACH), (0.0, 60.0))):  # fmt: skip
        if b - a > 20:
            bare, dk = profile(
                [(q * k, crown(q) + 0.1) for q in road.stations(a, b, 5.0)]
            ), (fade[0] == 0.0, fade[1] == 0.0)
            ((a, b, dv, dk),) = short_segs([(a * k, b * k, None, dk)], f(yr), bare)
            short_road(
                m,
                shifted,
                a,
                b,
                f(yr),
                w,
                bare,
                dv,
                dk,
                lambda s, sg, w_: 9.0 if sg < 0 else 40.0,
                2.0,
                GRASS,
            )
            # raised median and lane lines, short of the length where the road sinks into the ground
            yk = eased(f(yr), bare, a, b, dk)
            p, q = a + DIVE * dv[0], b - DIVE * dv[1]
            ribbon(m, shifted, p, q, -2.6 - tc, 2.6 - tc, lambda s: yk(s) - 0.05, lambda s: yk(s) + 0.18, CONC, step=10.0)  # fmt: skip
            for la, lb_ in lanes:
                lane_dashes(m, shifted, p, q, la - tc, lb_ - tc, 2, yk)


def _lrt_levels(br, st, smp, lrt, lb):
    """Slab top over the LRT axis: the road deck's curve plus LRT_UP on the bridge, then falling at GRADE to the ground."""
    rows = smp["lrt"]
    o = _closest(lrt, *lb.at(0.0)[:2])[0]
    g_lo = profile([(r[0], r[2]) for r in rows])
    g_hi = profile([(r[0], r[1]) for r in rows])
    sw, _, se = st

    def y(s):
        d = max(o + sw - s, s - o - se, 0.0)
        S = min(max(s - o - sw, 0.0), se - sw)
        base = ydeck(WEST + S * (EAST - WEST) / (se - sw)) + LRT_UP
        v = min(d, 30.0)
        return base - GRADE * (v * v / 60.0 + max(0.0, d - 30.0))

    return o, y, g_lo, g_hi, rows[0][0], rows[-1][0]


def _lrt_bridge(m, br, lrt, lb, st, smp):
    o, y, g_lo, g_hi, s_min, s_max = _lrt_levels(br, st, smp, lrt, lb)
    yb = lambda s: y(o + s)
    a0, p0, b0 = st
    ground = min(v for s, t, v in smp["under"] if abs(s - PIER) < 6 and t <= -24)
    w = LRT_W / 2
    ribbon(m, lb, a0 - 0.6, b0 + 0.6, -w, w, lambda s: yb(s) - SLAB, yb, CONC, step=10.0, sw_bot=CONCD)  # fmt: skip
    for a, b in ((a0, p0 - 0.04), (p0 + 0.04, b0)):
        _girders(m, lb, a, b, yb, -w + 1.2, w - 1.2, 5, LRT_D)
    _pier(m, lb, p0, yb(p0) - SLAB - LRT_D - 0.05, ground, 5.4, 3)
    # abutments and walled fill to the ground
    ends = []
    for s, sg in ((a0, -1), (b0, 1)):
        a, b = sorted((s + sg * 0.6, s + sg * 1.8))
        ribbon(m, lb, a, b, -w, w, ground - 1.0, lambda q: yb(q) - 0.05, CONC, step=0)
        a, b = sorted((s - sg * 0.6, s + sg * 0.62))
        ribbon(m, lb, a, b, -w + 0.1, w - 0.1, ground - 0.9, yb(s) - SLAB - LRT_D - 0.03, CONC, step=0)  # fmt: skip
        q = o + s
        while y(q) - g_hi(q) > 0.3 and s_min + 3 < q < s_max - 3:
            q += 2.0 * sg
        ends.append(q)
        a, b = sorted((o + s + sg * 3.4, q))
        ribbon(m, lrt, a, b, -w + 0.1, w - 0.1, lambda r: min(g_lo(r), y(r)) - 1.0, lambda r: y(r) - 0.02, PIERBEIGE, step=8.0, sw_top=BALLAST)  # fmt: skip
        a, b = sorted((s + sg * 1.7, s + sg * 6.0))  # closes the skewed corner
        ribbon(m, lb, a, b, -w + 0.12, w - 0.12, ground, lambda r: yb(r) - 0.06, PIERBEIGE, step=0, sw_top=BALLAST)  # fmt: skip
    e0, e1 = ends
    for tc in (-2.6, 2.6):  # the OSM tracks are 5.2 to 5.8 m apart here
        ribbon(m, lrt, e0, e1, tc - 1.2, tc + 1.2, lambda s: y(s) - 0.01, lambda s: y(s) + 0.2, CONCD, step=8.0, caps=False)  # fmt: skip
        for r in (-0.72, 0.72):
            ribbon(m, lrt, e0, e1, tc + r - 0.04, tc + r + 0.04, lambda s: y(s) + 0.15, lambda s: y(s) + 0.45, RAILSTEEL, step=8.0, caps=False)  # fmt: skip
    for sg in (-1, 1):
        t = sg * (w - 0.18)
        ribbon(m, lrt, e0, e1, t - 0.17, t + 0.17, lambda s: y(s) - 0.05, lambda s: y(s) + 0.35, CONC, step=8.0)  # fmt: skip
        railing(m, lrt, e0, e1, t, lambda s: y(s) + 0.33, h=0.95, post_step=3.0, sw_post=RAILSTEEL, rails=2, step=8.0, post_w=0.08)  # fmt: skip
    n = max(2, round((e1 - e0) / 38.0))
    poles = [e0 + 3 + (e1 - e0 - 6) * i / n for i in range(n + 1)]
    for s in poles:
        beam(m, lrt.p3(s, 0, y(s)), lrt.p3(s, 0, y(s) + 7.2), 0.28, 0.28, GREY)
        beam(m, lrt.p3(s, -2.6, y(s) + 6.4), lrt.p3(s, 2.6, y(s) + 6.4), 0.12, 0.12, GREY)  # fmt: skip
    for p, q in zip(poles[:-1], poles[1:]):
        for t in (-2.6, 2.6):
            beam(m, lrt.p3(p, t, y(p) + 5.75), lrt.p3(q, t, y(q) + 5.75), 0.04, 0.04, LAMP)  # fmt: skip
    return e0 - o, e1 - o


def build():
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    fr, br, road, lrt, lb, st = _setup()
    m = BMesh()
    _road_bridge(m, br, road, smp)
    _lrt_bridge(m, br, lrt, lb, st, smp)
    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[("br_h37_henday_87_avenue", m)],
        frame=fr,
        axis=Axis(br.p),
    )


def check():
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    fr, br, road, lrt, lb, st = _setup()
    o, y, g_lo, g_hi, s0, s1 = _lrt_levels(br, st, smp, lrt, lb)
    d = [v - ydeck(s) for s, v in smp["deck"]]
    d.sort()
    print("road deck: first returns minus model, median %.2f, from %.2f to %.2f" % (d[len(d) // 2], d[0], d[-1]))  # fmt: skip
    r = min((ydeck(s) - SLAB - DEPTH - v, s, t) for s, t, v in smp["under"] if -16 < t)
    print("road bridge least clearance %.2f at S %d t %d" % r)
    k = (EAST - WEST) / (st[2] - st[0])
    r = min((y(o + st[0] + (s - WEST) / k) - SLAB - LRT_D - v, s, t) for s, t, v in smp["under"] if t <= -24)  # fmt: skip
    print("LRT least clearance %.2f at S %d t %d" % r)
    print("LRT spans %.1f and %.1f" % (st[1] - st[0], st[2] - st[1]))
    t = [_closest(Axis(br.p), *lb.en(s, 0))[1] for s in st]
    print("gap between decks %.1f to %.1f m" % (min(T_LO - v - LRT_W / 2 for v in t), max(T_LO - v - LRT_W / 2 for v in t)))  # fmt: skip
    print("LRT rows %.0f..%.0f, bridge at %.0f" % (s0, s1, o))
    print("height over ground W:", [(int(o + st[0] - s), round(y(o + st[0] - s) - g_hi(o + st[0] - s), 1)) for s in range(0, 200, 25) if o + st[0] - s > s0])  # fmt: skip
    print("height over ground E:", [(int(o + st[2] + s), round(y(o + st[2] + s) - g_hi(o + st[2] + s), 1)) for s in range(0, 250, 25) if o + st[2] + s < s1])  # fmt: skip


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
    if "--check" in sys.argv:
        check()
