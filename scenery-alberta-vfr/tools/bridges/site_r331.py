"""R331 R331: Highway 897 over the North Saskatchewan River north of Marwayne, five through trusses

Sourced (docs/edmonton-bridges/reference/R331-marwayne-highway-897 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (71145-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, ten panels to a span, member sizes, paint colour, one solid shaft per pier, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R331", "R331"
DATUM = 507.00
F = "R331-marwayne-highway-897"
LAT0, LON0 = 53.6603, -110.3368
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r331-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r331_marwayne_highway_897"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
SIM_LOW = (
    1.9,
    0.8,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "B": dict(ways=[65584539, 32372212, 87219015], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [606520514]}
RAIL = []
DECKS = [
    dict(name='B', ab='71145-1', chain='B', way=32372212, a0=10.0, skew=0.0, spans=(61, 61, 61, 61, 61), wd=7.7, t=(-2.85, 4.85), n=3, cols=[-1.1, 3.0], cap_mid=True, r=0.5, gsw='RAILSTEEL', dmax=0.9, clr=5.0, lamps=0.0, level=(5.899999999999977, 6.399999999999977, 5.9500000000000455), shafts=(0.9, [(-3.4, 5.4)]), lanes=1, carriage=7.1),
]  # fmt: skip
MARKS = {
    "B": dict(yellow=[-0.12, 0.12], solid=[3.6, -3.6]),
}

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


TRUSS_C, TRUSS_T, PANELS = (
    1.0,
    4.35,
    10,
)  # centre and half spacing of the truss planes, panels per span


def _rise(f):
    """Top chord above the bottom chord at fraction f of a span (2021 LiDAR: 7.5 m at the first node, 9.8 m at mid-span)."""
    return 6.2 + 3.6 * (1 - (2 * f - 1) ** 2)


def _extra(out):
    """Five through trusses with inclined end posts, curved top chords, top struts, bracing and portals."""
    m = out["parts"][0][1]
    roads, lay = LAST
    d = DECKS[0]
    ax, L = roads["B"]["ax"], lay["B"]
    sup = [L["a0"]]
    for sp in d["spans"]:
        sup.append(sup[-1] + sp)
    sw, n = RAILSTEEL, PANELS
    yb = lambda s: d["ydeck"](s - L["base"]) - 0.45
    P = lambda s, t, y: ax.p3(s, TRUSS_C + t, y)
    for a, b in zip(sup, sup[1:]):
        a, b = a + 0.5, b - 0.5
        S = [a + (b - a) * i / n for i in range(n + 1)]
        B = [yb(s) for s in S]
        T = [y + _rise(i / n) for i, y in enumerate(B)]
        for t in (-TRUSS_T, TRUSS_T):
            for i in range(n):
                beam(m, P(S[i], t, B[i]), P(S[i + 1], t, B[i + 1]), 0.5, 0.6, sw)
            beam(m, P(S[0], t, B[0]), P(S[1], t, T[1]), 0.5, 0.6, sw)  # end posts
            beam(m, P(S[n], t, B[n]), P(S[n - 1], t, T[n - 1]), 0.5, 0.6, sw)
            for i in range(1, n):
                if i < n - 1:
                    beam(m, P(S[i], t, T[i]), P(S[i + 1], t, T[i + 1]), 0.5, 0.6, sw)
                    lo, hi = (i + 1, i) if i < n / 2 else (i, i + 1)
                    beam(m, P(S[lo], t, B[lo]), P(S[hi], t, T[hi]), 0.3, 0.35, sw)
                beam(m, P(S[i], t, B[i]), P(S[i], t, T[i]), 0.3, 0.35, sw)
        for i in range(1, n):
            beam(m, P(S[i], -TRUSS_T, T[i]), P(S[i], TRUSS_T, T[i]), 0.3, 0.4, sw)
            if i < n - 1:
                for t in (-TRUSS_T, TRUSS_T):
                    beam(
                        m,
                        P(S[i], t, T[i] - 0.1),
                        P(S[i + 1], -t, T[i + 1] - 0.1),
                        0.15,
                        0.15,
                        sw,
                    )
        for i in (1, n - 1):  # portals, 5.9 m clear
            y = d["ydeck"](S[i] - L["base"]) + 6.2
            beam(m, P(S[i], -TRUSS_T, y), P(S[i], TRUSS_T, y), 0.3, 0.5, sw)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    _extra(out)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
