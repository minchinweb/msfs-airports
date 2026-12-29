"""Capital Line stations with their own designs: Coliseum (P139), Stadium (P140), Belvedere (P138), Clareview (P137) in the northeast, and
Twin Brooks (P177) and Heritage Valley North (P178) on the south extension (at the end of this file).

Sourced: roof outlines, ridge and eave heights from the 2018 LiDAR first returns (sections every 6 m); lengths from the 2019 aerial and
OpenStreetMap; form and colours from street photographs (docs/edmonton-bridges/reference/LRT-STATIONS.md).
Stadium was rebuilt after the 2018 LiDAR and the 2019 aerial: its frames, roofs and their heights are scaled from 2020s photographs.
Assumed: window bays, columns, glass, everything under the roofs, and the heights of the Coliseum entrance buildings.
s, t as in lrtlib; heights `y` are metres above the site datum.
"""

from types import SimpleNamespace

from bridgelib import triangulate
from lrtlib import *
from lrtlib import _G, _T, CS


def panel(m, ax, us, a, b, sw, under, th=0.18):
    """A flat strip from offset/height a to b swept along the axis: `sw` on its outer face, `under` inside; th > 0 lies to the right of a-b."""
    ln = math.hypot(b[0] - a[0], b[1] - a[1])
    n = ((b[1] - a[1]) / ln * th, -(b[0] - a[0]) / ln * th)
    ring = [a, b, (b[0] + n[0], b[1] + n[1]), (a[0] + n[0], a[1] + n[1]), a]
    loft(m, ax, us, lambda k: ring, [sw, sw, under, sw])


def roof(lod, ax, us, pts, sw, under, th=0.18):
    """Roof through the outline pts (left to right in t, going up from the right edge), in all three LODs."""
    for L in lod[:2]:
        for a, b in zip(pts, pts[1:]):
            panel(L, ax, us, a, b, sw, under, th)
    for a, b in zip(pts, pts[1:]):
        flat(lod[2], [ax.p3(us[0], *a), ax.p3(us[-1], *a), ax.p3(us[-1], *b), ax.p3(us[0], *b)], sw)  # fmt: skip


def box(ms, ax, s0, s1, t0, t1, y0, y1, sw, top=None):
    for m in ms:
        ribbon(
            m, ax, s0, s1, t0, t1, y0, y1, sw, step=0, sw_top=sw if top is None else top
        )


def glazed(lod, ax, us, t, y0, y1, sw, frame, bay=3.0, rows=(), w=0.14):
    """Glass wall at offset t with mullions every `bay` metres and transoms at the heights `rows`."""
    for a, b in zip(us, us[1:]):
        for m in lod[:2]:
            lamina(
                m,
                [ax.p3(a, t, y0), ax.p3(b, t, y0), ax.p3(b, t, y1), ax.p3(a, t, y1)],
                sw,
            )
    for s in grid(us[0], us[-1], bay):
        beam(lod[0], ax.p3(s, t, y0), ax.p3(s, t, y1), w, w, frame)
    for y in (y0, y1, *rows):
        for a, b in zip(us, us[1:]):
            beam(lod[0], ax.p3(a, t, y), ax.p3(b, t, y), w, w, frame)


def gable(ms, ax, s, pts, sw):
    """End wall: a polygon of (t, y) at station s, seen from both sides."""
    for m in ms:
        for tri in triangulate(pts):
            q = [pts[i] if isinstance(i, int) else i for i in tri]
            lamina(m, [ax.p3(s, *p) for p in q], sw)


def across(ms, ax, s0, s1, pts, sw, tops):
    """A block with the outline pts = [(t, y), ...] (anticlockwise), from s0 to s1; `tops` = swatch per edge."""
    c = ax.p3((s0 + s1) / 2, sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))  # fmt: skip
    for m in ms:
        for (a, b), k in zip(zip(pts, pts[1:] + pts[:1]), tops):
            m.poly([ax.p3(s0, *a), ax.p3(s1, *a), ax.p3(s1, *b), ax.p3(s0, *b)], k, c)
        for s in (s0, s1):
            m.poly([ax.p3(s, *p) for p in pts], sw, c)


def site(code, title, rid, s0, s1, datum, build):
    lat0, lon0 = centre(rid, s0, min(s1, 1e9))
    fr = Frame(lat0, lon0)
    ln = Line(rid, fr, datum)
    lod = lodset()
    build(lod, ln, fr)
    return dict(code=code, title=title, lat0=lat0, lon0=lon0, alt=float(datum), parts=[part("br_%s_stop" % code.lower(), lod)], frame=fr, axis=ln.ax)  # fmt: skip


# ------------------------------------------------------------------------------------------------ P139 Coliseum

BRICK_BUILDING = [(53.57085, -113.457369), (53.570795, -113.457432), (53.570816, -113.457659), (53.570795, -113.457757), (53.57081, -113.457765), (53.570873, -113.457689), (53.570871, -113.457457)]  # fmt: skip
WEST_ENTRANCE = [(53.57101, -113.458659), (53.571054, -113.458555), (53.571082, -113.458558), (53.571074, -113.45845), (53.57096, -113.458576), (53.570933, -113.458597), (53.570931, -113.458745)]  # fmt: skip


def coliseum():
    """On the 118 Avenue bridge (T130): two blue barrel vaults over the tracks, a glazed one between, white walls with long windows."""
    D, B = 660, 0.4  # the LiDAR's ground at the platform, 660.4

    def build(lod, ln, fr):
        ax = (
            ln.ax
        )  # straight here, and carried on past the end of route 44 over the bridge
        st = SimpleNamespace(valley=False, ax=ax, Y=lambda s: 661.38 - D)
        platform(lod, st, 1736.0, 1872.0, 1.6, 8.75, (1.6, 8.75), canopy=0)
        us = [1757.0, 1784.0, 1811.0]
        left = [(-3.1, B + 5.5), (-2.6, B + 6.7), (-1.5, B + 7.6), (0.0, B + 8.05), (1.5, B + 7.95), (2.7, B + 7.4), (3.3, B + 6.7)]  # fmt: skip
        mid = [(3.3, B + 6.7), (4.1, B + 7.3), (5.15, B + 7.55), (6.2, B + 7.3), (7.0, B + 6.7)]  # fmt: skip
        right = [(10.3 - t, y) for t, y in left[::-1]]
        # weathered: faded sheets among the blue ones, 3 to 6 m wide
        us_ = [
            1757.0,
            1761.5,
            1764.5,
            1770.5,
            1774.0,
            1780.0,
            1784.0,
            1787.0,
            1793.0,
            1796.5,
            1801.0,
            1805.5,
            1811.0,
        ]
        for i, (a, b) in enumerate(zip(us_, us_[1:])):
            roof(lod, ax, [a, b], left, STNBLUED if i % 2 else STNBLUE, WHITE)
            roof(lod, ax, [a, b], right, STNBLUED if i % 3 == 1 else STNBLUE, WHITE)
        roof(lod, ax, us, mid, GLASS, GLASS)
        for t, g in ((-2.9, -1), (13.2, 1)):
            t0, t1 = sorted((t, t - g * 0.2))
            box(lod[:2], ax, 1757, 1811, t0, t1, B - 0.6, B + 2.1, WHITE)
            box(lod, ax, 1757, 1811, t0, t1, B + 4.2, B + 5.55, WHITE)
            for i in range(6):  # six bays: a window 7.4 m long between white piers
                a = 1757 + 9 * i
                for m in lod[:2]:
                    ribbon(m, ax, a, a + 0.8, t0, t1, B + 2.1, B + 4.2, WHITE, step=0)
                    ribbon(
                        m, ax, a + 8.2, a + 9, t0, t1, B + 2.1, B + 4.2, WHITE, step=0
                    )
                glazed(lod, ax, [a + 0.8, a + 8.2], t - g * 0.1, B + 2.1, B + 4.2, GLASS, DGREY, bay=1.85, w=0.08)  # fmt: skip
            for s in grid(1757.4, 1810.6, 1.5):  # ribs of the fascia
                beam(lod[0], ax.p3(s, t + g * 0.05, B + 4.25), ax.p3(s, t + g * 0.05, B + 5.5), 0.16, 0.12, WHITEST)  # fmt: skip
        for s in (1757.05, 1810.95):
            for arc in (left, right):
                gable(lod[:2], ax, s, arc + [(arc[-1][0], B + 5.6), (arc[0][0], B + 5.6)] if arc is left else [(arc[0][0], B + 5.6)] + arc + [(arc[-1][0], B + 5.55)], GLASS)  # fmt: skip
                for a, b in zip(arc, arc[1:]):
                    beam(lod[0], ax.p3(s, *a), ax.p3(s, *b), 0.35, 0.3, STNBLUE)
            box(lod[:2], ax, s - 0.2, s + 0.2, -2.9, 13.2, B + 4.7, B + 5.6, STNBLUE)
        for s in grid(1761.5, 1806.5, 9.0):
            for t in (3.3, 7.0):
                beam(lod[0], ax.p3(s, t, 2.3), ax.p3(s, t, B + 6.7), 0.4, 0.4, STNBLUE)
        # white windbreak walls beside the open platform ends
        for t in (-2.35, 12.4):
            for a, b in ((1736, 1757), (1811, 1872)):
                box(lod[:2], ax, a, b, t, t + 0.2, B - 0.6, B + 1.55, WHITE)
        # glazed barrel shelters on the open ends, and the stair blocks beside them
        P = 661.38 - D + 0.95
        for a, b in ((1737.5, 1751.0), (1831.0, 1853.0)):
            arc = [(3.3, B + 3.4), (3.7, B + 4.3), (4.5, B + 4.85), (5.7, B + 4.85), (6.5, B + 4.3), (6.9, B + 3.4)]  # fmt: skip
            roof(lod, ax, [a, b], arc, GLASSLT, GLASSLT, th=0.08)
            for s in grid(a, b, 1.7):
                for p, q in zip(arc, arc[1:]):
                    beam(lod[0], ax.p3(s, p[0], p[1] + 0.03), ax.p3(s, q[0], q[1] + 0.03), 0.12, 0.12, DGREY)  # fmt: skip
            for t in (3.3, 6.9):
                box(lod[:2], ax, a, b, t - 0.08, t + 0.08, P, P + 0.8, STNBLUE)
                glazed(lod, ax, [a, b], t, P + 0.8, B + 3.4, GLASSLT, DGREY, bay=1.7, w=0.1)  # fmt: skip
        box(lod[:2], ax, 1752.2, 1756.0, 3.3, 6.9, P, P + 3.0, CONC, STNBLUE)
        for ring, h, sw, top in ((BRICK_BUILDING, 5.0, BRICKD, DGREY), (WEST_ENTRANCE, 4.6, CONC, METAL)):  # fmt: skip
            q = [fr.en(*p) for p in ring]
            if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1])) < 0:
                q.reverse()
            mid = tuple(sum(p[i] for p in q) / len(q) for i in (0, 1))
            for m in lod:
                for a, b in zip(
                    q, q[1:] + q[:1]
                ):  # walls face right of an anticlockwise outline
                    o = (
                        (a[0] + b[0]) / 2 - (b[1] - a[1]),
                        B,
                        (a[1] + b[1]) / 2 + (b[0] - a[0]),
                    )
                    m.poly([(a[0], B - 2.0, a[1]), (b[0], B - 2.0, b[1]), (b[0], B + h, b[1]), (a[0], B + h, a[1])], sw, o)  # fmt: skip
                for tri in triangulate(q):
                    m.poly([(q[i][0], B + h, q[i][1]) for i in tri], top, (*mid[:1], B, mid[1]))  # fmt: skip

    return site("P139", "Coliseum station", 44, 1736.0, 1872.0, D, build)


# ------------------------------------------------------------------------------------------------ P140 Stadium


def stadium():
    """Rebuilt station: a row of dark steel frames over both tracks and platforms, flat roofs with timber soffits, glass screens."""

    def build(lod, ln, fr):
        ax = ln.ax
        gp = ln.gap(1384.0)
        P = lambda s: ln.Y(s) + 0.95
        plats = ((1.6, gp - 1.6, (1.6, gp - 1.6)), (-7.6, -1.6, (-1.6,)))
        for t0, t1, edges in plats:
            platform(lod, ln, 1321.5, 1446.0, t0, t1, edges, canopy=0)
        for (t0, t1), (a, b) in (((1.1, gp - 1.1), (1334.0, 1438.0)), ((-8.0, -1.3), (1340.0, 1430.0))):  # fmt: skip
            us = grid(a, b, 26.0)
            for L in lod[:2]:
                loft(L, ax, us, lambda k: [(t0, P(us[k]) + 3.35), (t0, P(us[k]) + 4.15), (t1, P(us[k]) + 4.15), (t1, P(us[k]) + 3.35), (t0, P(us[k]) + 3.35)], [LAMP, METAL, LAMP, TIMBER])  # fmt: skip
            y = P((a + b) / 2) + 4.15
            flat(lod[2], [ax.p3(a, t0, y), ax.p3(b, t0, y), ax.p3(b, t1, y), ax.p3(a, t1, y)], METAL)  # fmt: skip
            tc = (t0 + t1) / 2 if t0 > 0 else t0 + 1.2
            n = 0
            for p, q in zip(grid(a + 3, b - 3, 7.0), grid(a + 3, b - 3, 7.0)[1:]):
                beam(
                    lod[0],
                    ax.p3(p, tc, P(p)),
                    ax.p3(p, tc, P(p) + 3.4),
                    0.25,
                    0.25,
                    LAMP,
                )
                for m in lod[:2]:
                    if (
                        n % 4 == 3
                    ):  # solid panels: stair and lift heads, electrical rooms
                        ribbon(m, ax, p + 0.8, q - 0.8, tc - 1.3, tc + 1.3, P(p), P(p) + 3.36, LAMP, step=0)  # fmt: skip
                    else:
                        lamina(m, [ax.p3(p + 0.6, tc, P(p) + 0.1), ax.p3(q - 0.6, tc, P(q) + 0.1), ax.p3(q - 0.6, tc, P(q) + 2.7), ax.p3(p + 0.6, tc, P(p) + 2.7)], GLASSLT)  # fmt: skip
                n += 1
        # the frames: posts outside the platforms and tracks, and a deep beam across; the contact wires hang from them
        for s in grid(1318.0, 1450.0, 13.2):
            y = ln.Y(s)
            for t in (-8.7, gp + 2.9):
                for L in lod:
                    beam(L, ax.p3(s, t, y - 1.2), ax.p3(s, t, y + 8.4), 0.6, 0.5, LAMP)
            for L in lod:
                beam(L, ax.p3(s, -9.0, y + 7.95), ax.p3(s, gp + 3.2, y + 7.95), 0.45, 0.9, LAMP)  # fmt: skip
            for t in (0.0, gp):
                beam(
                    lod[0],
                    ax.p3(s, t, y + 6.7),
                    ax.p3(s, t, y + 7.55),
                    0.12,
                    0.12,
                    LAMP,
                )
        for a, b in (
            (1352.0, 1372.0),
            (1398.0, 1410.0),
        ):  # ochre screens above the west roof
            box(lod[:2], ax, a, b, -7.6, -7.4, P(a) + 4.1, P(a) + 5.9, MUSTARD)
        for s0, s1 in (
            (1312.0, 1321.4),
            (1446.1, 1455.0),
        ):  # ramps down from the platform ends, with railings
            up = s1 < 1400
            for t0, t1, _e in plats:
                h = lambda s: ln.Y(s) + 0.2 + 0.75 * ((s - s0) if up else (s1 - s)) / (s1 - s0)  # fmt: skip
                a, b = (t0 + 1.0, t1 - 1.0)
                for m in lod[:2]:
                    ribbon(
                        m, ax, s0, s1, a, b, lambda s: ln.Y(s) - 0.8, h, CONC, step=0
                    )
                for t in (a + 0.1, b - 0.1):
                    pipe_rail(lod[0], ax, s0, s1, t, h)

    return site("P140", "Stadium station", 41, 1321.0, 1446.0, 662, build)


# ------------------------------------------------------------------------------------------------ P138 Belvedere


def belvedere():
    """A long glass hall under stepped pale green roofs, a brick head house, and a glazed walkway over the CN tracks."""
    D, B = 656, 0.3

    def build(lod, ln, fr):
        ax = ln.ax
        P = lambda s: ln.Y(s) + 0.95
        gp = ln.gap(690.0)
        platform(lod, ln, 632.0, 757.0, 1.6, gp - 1.6, (1.6, gp - 1.6), canopy=0)
        us = [632.0, 665.0, 698.0, 731.0]
        c = 5.65
        roof(lod, ax, us, [(-3.0, B + 5.5), (1.3, B + 7.5)], STNGREEN, PANEL)
        roof(
            lod,
            ax,
            us,
            [(c * 2 - 1.3, B + 7.5), (c * 2 + 3.0, B + 5.5)],
            STNGREEN,
            PANEL,
        )
        roof(lod, ax, us, [(0.6, B + 8.75), (c, B + 10.85), (2 * c - 0.6, B + 8.75)], STNGREEN, PANEL)  # fmt: skip
        for t in (
            1.2,
            2 * c - 1.2,
        ):  # clerestory bands between the roofs, on a row of columns
            glazed(lod, ax, us, t, B + 7.5, B + 8.95, GLASSLT, SEAGREEN, bay=3.3)
            for s in grid(635.0, 728.0, 9.3):
                beam(lod[0], ax.p3(s, t + (0.5 if t < c else -0.5), P(s) - 0.1), ax.p3(s, t, B + 7.5), 0.3, 0.3, SEAGREEN)  # fmt: skip
        for t in (
            -2.75,
            2 * c + 2.75,
        ):  # outer walls: a brick plinth and three rows of glass
            box(lod[:2], ax, 632, 731, t - 0.15, t + 0.15, B - 1.5, B + 1.3, STNBRICK)
            glazed(lod, ax, us, t, B + 1.3, B + 5.42, GLASSLT, SEAGREEN, bay=3.3, rows=(B + 2.7, B + 4.1))  # fmt: skip
            lamina(lod[2], [ax.p3(632, t, B - 1), ax.p3(731, t, B - 1), ax.p3(731, t, B + 5.55), ax.p3(632, t, B + 5.55)], GLASSLT)  # fmt: skip
        for s in (632.05, 730.95):
            gable(lod[:2], ax, s, [(1.2, B + 7.5), (2 * c - 1.2, B + 7.5), (2 * c - 1.2, B + 8.95), (c, B + 10.7), (1.2, B + 8.95)], GLASSLT)  # fmt: skip
            for t0, t1 in ((-2.75, 1.2), (2 * c - 1.2, 2 * c + 2.75)):
                y0, y1 = (B + 5.5, B + 7.4) if t0 < 0 else (B + 7.4, B + 5.5)
                gable(lod[:2], ax, s, [(t0, B + 5.4), (t1, B + 5.4), (t1, y1 + 0.02), (t0, y0 + 0.02)], GLASSLT)  # fmt: skip
        # head house between the tracks: brick below, glass above, a gable roof with a skylight along the ridge
        a, b, t0, t1 = 606.0, 631.8, 1.9, 9.6
        box(lod, ax, a, b, t0, t1, B - 0.8, B + 6.4, STNBRICK)
        box(lod[:2], ax, a + 0.1, b - 0.1, t0 + 0.1, t1 - 0.1, B + 6.4, B + 11.2, GLASS)
        for t in (t0, t1):
            for s in grid(a + 0.3, b - 0.3, 5.04):
                box(lod[:1], ax, s - 0.45, s + 0.45, t - 0.12, t + 0.12, B + 6.3, B + 11.2, STNBRICK)  # fmt: skip
        tc = (t0 + t1) / 2
        roof(lod, ax, [a - 0.4, b + 0.2], [(t0 - 0.5, B + 11.0), (tc, B + 14.4), (t1 + 0.5, B + 11.0)], STNGREEN, PANEL)  # fmt: skip
        for g in (-1, 1):
            p = lambda u: (tc + g * u, B + 14.4 - 3.4 * u / (tc - t0 + 0.5) + 0.05)
            flat(lod[0], [ax.p3(612, *p(0.2)), ax.p3(622, *p(0.2)), ax.p3(622, *p(2.2)), ax.p3(612, *p(2.2))], GLASS)  # fmt: skip
        for s in (a, b):
            gable(lod[:2], ax, s, [(t0, B + 11.1), (t1, B + 11.1), (tc, B + 14.2)], GLASS if s == b else STNBRICK)  # fmt: skip
        # small tower across the east track
        a, b, t0, t1 = 609.5, 621.5, -9.3, -2.6
        box(lod, ax, a, b, t0, t1, B - 1.5, B + 11.3, STNBRICK)
        tc = (t0 + t1) / 2
        roof(lod, ax, [a - 0.3, b + 0.3], [(t0 - 0.4, B + 11.2), (tc, B + 13.4), (t1 + 0.4, B + 11.2)], STNGREEN, PANEL)  # fmt: skip
        for s in (a, b):
            gable(lod[:2], ax, s, [(t0, B + 11.25), (t1, B + 11.25), (tc, B + 13.2)], STNBRICK)  # fmt: skip
        for t in (t0 - 0.02, t1 + 0.02):
            glazed(lod[:1] * 2, ax, [a + 2, b - 2], t, B + 7.0, B + 10.4, GLASS, SEAGREEN, bay=2.0)  # fmt: skip
        # stair hall west of the tracks, its roof running down to the bus loop
        across(lod, ax, 606.5, 618.5, [(40.8, B - 1.0), (68.5, B - 1.0), (68.5, B + 3.2), (46.0, B + 14.2), (40.8, B + 12.2)], STNBRICK, [STNBRICK, GLASS, STNGREEN, STNGREEN, STNBRICK])  # fmt: skip
        # walkway over the tracks, on piers
        y0, y1 = B + 6.55, B + 9.9
        for t0, t1 in ((-2.6, 1.9), (9.6, 40.8)):
            for m in lod:
                ribbon(m, ax, 606.6, 610.9, t0, t1, y0, y0 + 0.5, PANEL, step=0)
                ribbon(m, ax, 606.4, 611.1, t0, t1, y1 - 0.45, y1, PANEL, step=0)
            for s in (606.7, 610.8):
                for m in lod:
                    lamina(m, [ax.p3(s, t0, y0 + 0.4), ax.p3(s, t1, y0 + 0.4), ax.p3(s, t1, y1 - 0.4), ax.p3(s, t0, y1 - 0.4)], GLASSLT)  # fmt: skip
                q = grid(t0, t1, 3.1)
                for i, (p, r) in enumerate(zip(q, q[1:])):
                    e = (y0 + 0.5, y1 - 0.45)
                    beam(lod[0], ax.p3(s, p, e[i % 2]), ax.p3(s, r, e[1 - i % 2]), 0.14, 0.14, WHITE)  # fmt: skip
        for t in (17.3, 38.0):
            box(lod[:2], ax, 608.0, 609.5, t - 0.5, t + 0.5, B - 1.5, y0, CONC)

    return site("P138", "Belvedere station", 35, 606.0, 757.0, D, build)


# ------------------------------------------------------------------------------------------------ P137 Clareview


def clareview():
    """One long curved roof of light metal on white frames over both tracks, glass walls, five glass pyramids along the ridge."""
    D, B = 653, -0.1

    def build(lod, ln, fr):
        ax = ln.ax
        P = lambda s: ln.Y(s) + 0.95
        platform(lod, ln, 2687.0, 2809.5, 1.6, ln.gap(2750.0) - 1.6, (1.6, ln.gap(2750.0) - 1.6), canopy=0)  # fmt: skip
        us = [2692.0, 2719.5, 2747.0, 2774.5, 2802.0]
        arc = [(-3.1, B + 6.35), (0.0, B + 7.3), (3.0, B + 7.88), (6.0, B + 8.08), (9.0, B + 7.88), (12.0, B + 7.3), (15.1, B + 6.35)]  # fmt: skip
        roof(lod, ax, us, arc, LROOF, WHITE, th=0.25)
        for t in (-2.7, 14.7):
            box(lod[:2], ax, 2692, 2802, t - 0.12, t + 0.12, B - 0.8, B + 1.0, CONC)
            glazed(lod, ax, us, t, B + 1.0, B + 6.3, GLASSLT, WHITEST, bay=5.0, rows=(B + 2.8, B + 4.6), w=0.18)  # fmt: skip
            lamina(lod[2], [ax.p3(2692, t, B - 0.8), ax.p3(2802, t, B - 0.8), ax.p3(2802, t, B + 6.3), ax.p3(2692, t, B + 6.3)], GLASSLT)  # fmt: skip
        for s in grid(
            2692.2, 2801.8, 11.0
        ):  # white frames: a bowed top chord, a flat tie, struts, and columns on the platform
            top = [(t, y - 0.4) for t, y in arc]
            for a, b in zip(top, top[1:]):
                beam(lod[0], ax.p3(s, *a), ax.p3(s, *b), 0.2, 0.25, WHITEST)
            beam(lod[0], ax.p3(s, -2.7, B + 5.95), ax.p3(s, 14.7, B + 5.95), 0.16, 0.16, WHITEST)  # fmt: skip
            for t, y in top[1:-1]:
                beam(lod[0], ax.p3(s, t, B + 5.95), ax.p3(s, t, y), 0.12, 0.12, WHITEST)
            for t in (4.2, 7.8):
                beam(
                    lod[0],
                    ax.p3(s, t, P(s)),
                    ax.p3(s, t, B + 5.95),
                    0.28,
                    0.28,
                    WHITEST,
                )
        for s in (2698.0, 2722.2, 2746.4, 2770.6, 2794.8):
            q = [
                ax.en(s - 2, 4.0),
                ax.en(s + 2, 4.0),
                ax.en(s + 2, 8.0),
                ax.en(s - 2, 8.0),
            ]
            apex = ax.p3(s, 6.0, B + 9.5)
            for m in lod:
                for a, b in zip(q, q[1:] + q[:1]):
                    m.poly([(a[0], B + 7.9, a[1]), (b[0], B + 7.9, b[1]), apex], GLASS, ax.p3(s, 6.0, B + 8.0))  # fmt: skip
            for a in q:
                beam(lod[0], (a[0], B + 7.95, a[1]), apex, 0.14, 0.14, WHITEST)
        # west entrance: a tunnel mouth in the bank under the station, between splayed walls (its bank is lower than the tracks)
        for m in lod[:2]:
            ribbon(m, ax, 2766.0, 2780.0, -8.6, -8.0, B - 4.6, B + 0.6, CONC, step=0)
            ribbon(m, ax, 2769.5, 2776.5, -8.65, -8.55, B - 4.6, B - 1.4, GLASS, step=0)

    return site("P137", "Clareview station", 35, 2687.0, 2809.0, D, build)


# ------------------------------------------------------------------------------------------------ P177 Twin Brooks, P178 Heritage Valley North
#
# Under construction in 2026.  Platform positions: scaled from the plans in the City's 2024 booklet (pages 18 and 26); form and colours: its
# concept pictures (pages 19 and 27), "subject to change".  All dimensions of the roofs are assumed.


def twin_brooks():
    """Centre platform north of 9 Avenue: a high and two lower charcoal roofs with timber soffits on round metal columns."""
    D = 681

    def build(lod, ln, fr):
        ax = ln.ax
        a, b = CS(2783.0), CS(2905.0)
        t0, t1 = 1.55, ln.gap((a + b) / 2) - 1.55
        P = lambda s: ln.Y(s) + 0.95
        platform(lod, ln, a, b, t0, t1, (t0, t1), canopy=0)
        c = (t0 + t1) / 2
        for s0, s1, h, w in ((a + 9, a + 41, 4.1, 4.1), (a + 41.3, a + 77, 5.5, 4.6), (a + 77.3, a + 113, 4.1, 4.1)):  # fmt: skip
            us = [s0, s1]
            y = P((s0 + s1) / 2) + h
            for L in lod[:2]:
                loft(L, ax, us, lambda k: [(c - w, y + 0.35), (c - w, y + 1.25), (c + w, y + 1.25), (c + w, y + 0.35), (c + w - 0.8, y), (c - w + 0.8, y), (c - w, y + 0.35)], [DGREY, LROOF, DGREY, TIMBER, TIMBER, TIMBER])  # fmt: skip
            flat(lod[2], [ax.p3(s0, c - w, y + 1.25), ax.p3(s1, c - w, y + 1.25), ax.p3(s1, c + w, y + 1.25), ax.p3(s0, c + w, y + 1.25)], LROOF)  # fmt: skip
            for s in grid(s0 + 3, s1 - 3, 5.5):
                for t in (c - 1.9, c + 1.9):
                    e, n = ax.en(s, t)
                    cyl(lod[0], e, n, 0.27, 0.27, P(s) - 0.05, y + 0.05, RAILSTEEL, n=8)
                    beam(
                        lod[1], ax.p3(s, t, P(s)), ax.p3(s, t, y), 0.45, 0.45, RAILSTEEL
                    )
        s0, s1 = a + 48.0, a + 68.0  # glass waiting room under the high roof
        for t in (c - 1.4, c + 1.4):
            glazed(
                lod,
                ax,
                [s0, s1],
                t,
                P(s0) + 0.05,
                P(s1) + 3.6,
                GLASSLT,
                DGREY,
                bay=2.5,
                w=0.1,
            )
        for s in (s0, s1):
            gable(lod[:2], ax, s, [(c - 1.4, P(s) + 0.05), (c + 1.4, P(s) + 0.05), (c + 1.4, P(s) + 3.6), (c - 1.4, P(s) + 3.6)], GLASSLT)  # fmt: skip
        box(
            lod[:2],
            ax,
            s0 - 0.1,
            s1 + 0.1,
            c - 1.6,
            c + 1.6,
            P(s1) + 3.6,
            P(s1) + 3.8,
            DGREY,
        )
        for s in (a + 20.0, a + 95.0):  # ticket machines and electrical cabinets
            box(
                lod[:2], ax, s, s + 3.0, c - 0.5, c + 0.5, P(s) - 0.05, P(s) + 2.2, LAMP
            )
        for s0, s1, up in ((a - 14.0, a - 0.05, 1), (b + 0.05, b + 14.0, 0)):  # ramps
            h = (
                lambda s: ln.Y(s)
                + 0.12
                + 0.83 * ((s - s0) if up else (s1 - s)) / (s1 - s0)
            )
            for m in lod[:2]:
                ribbon(
                    m,
                    ax,
                    s0,
                    s1,
                    c - 1.8,
                    c + 1.8,
                    lambda s: ln.Y(s) - 0.8,
                    h,
                    CONC,
                    step=0,
                )
            for t in (c - 1.7, c + 1.7):
                pipe_rail(lod[0], ax, s0, s1, t, h)

    return site("P177", "Twin Brooks station", 112, CS(2783.0), CS(2905.0), D, build)


def heritage_valley():
    """Terminus north of Ellerslie Road: a centre platform under three wide tilted roofs that also cover both tracks, on V-shaped columns."""
    D = 690

    def build(lod, ln, fr):
        ax = ln.ax
        a, b = CS(33.0), CS(156.0)
        gp = ln.gap((a + b) / 2)
        t0, t1 = 1.55, gp - 1.55
        c = gp / 2
        P = lambda s: ln.Y(s) + 0.95
        platform(lod, ln, a, b, t0, t1, (t0, t1), canopy=0)
        # (s0, s1, east edge at s0 and s1 from the platform's middle); the west edge is 11 m out
        for s0, s1, e0, e1 in ((CS(25), CS(66), -19.0, -14.0), (CS(68), CS(100), -13.0, -13.0), (CS(105), CS(144), -13.5, -18.5)):  # fmt: skip
            y = ln.Y((s0 + s1) / 2)
            ew = lambda k: (e0, e1)[k]
            us = [s0, s1]
            low, mid, high = y + 7.3, y + 7.0, y + 9.4
            f = lambda v, k: ax.p3(us[k], c + ew(k) if v[0] is None else v[0], v[1])
            section = [(None, high), (c + 2, mid), (c + 11, low)]
            for L in lod[:2]:
                for p, q in zip(section, section[1:]):  # soffit
                    quad = [f(p, 0), f(p, 1), f(q, 1), f(q, 0)]
                    L.poly(quad, TIMBER, tuple(sum(v[n] for v in quad) / 4 + (n == 1) for n in range(3)))  # fmt: skip
                    for k in (0, 1):  # fascia at the ends
                        lamina(L, [f(p, k), f(q, k), f((q[0], q[1] + 0.55), k), f((p[0], p[1] + 0.55), k)], LROOF)  # fmt: skip
                for p in (section[0], section[-1]):  # and along the edges
                    lamina(L, [f(p, 0), f(p, 1), f((p[0], p[1] + 0.55), 1), f((p[0], p[1] + 0.55), 0)], LROOF)  # fmt: skip
            for L in lod:
                for p, q in zip(section, section[1:]):
                    p, q = (p[0], p[1] + 0.55), (q[0], q[1] + 0.55)
                    flat(L, [f(p, 0), f(p, 1), f(q, 1), f(q, 0)], LROOF)
            under = lambda t: mid + (high - mid) * (c + 2 - t) / (c + 2 - c + 14) if t < c + 2 else mid  # fmt: skip
            for s in grid(s0 + 4, s1 - 4, 8.0)[:-1]:
                g = ln.ground(s)
                for t in (
                    c - 9.3,
                    c + 9.3,
                ):  # V columns on white feet, outside the tracks
                    top = (under(t) if t < c else y + 7.2) + 0.05
                    for m in lod[:2]:
                        beam(
                            m,
                            ax.p3(s + 0.3, t, g + 0.6),
                            ax.p3(s + 0.5, t, top),
                            0.5,
                            0.5,
                            RAILSTEEL,
                        )
                        beam(
                            m,
                            ax.p3(s + 0.3, t, g + 0.6),
                            ax.p3(s + 4.6, t, top),
                            0.5,
                            0.5,
                            RAILSTEEL,
                        )
                    box(lod[:1], ax, s - 0.3, s + 1.0, t - 0.45, t + 0.45, g - 0.5, g + 0.9, WHITEST)  # fmt: skip
        for s0, s1 in (
            (CS(45), CS(58)),
            (CS(76), CS(92)),
            (CS(115), CS(130)),
        ):  # glass rooms on the platform
            for t in (c - 1.7, c + 1.7):
                glazed(
                    lod,
                    ax,
                    [s0, s1],
                    t,
                    P(s0) + 0.05,
                    P(s1) + 3.4,
                    GLASSLT,
                    DGREY,
                    bay=2.5,
                    w=0.1,
                )
            box(
                lod[:2],
                ax,
                s0 - 0.1,
                s1 + 0.1,
                c - 1.9,
                c + 1.9,
                P(s1) + 3.4,
                P(s1) + 3.6,
                DGREY,
            )
            box(
                lod[:2],
                ax,
                s0 + 4,
                s0 + 8,
                c - 1.2,
                c + 1.2,
                P(s0) - 0.05,
                P(s1) + 3.3,
                SLATE,
            )

    return site(
        "P178", "Heritage Valley North station", 112, CS(33.0), CS(156.0), D, build
    )
