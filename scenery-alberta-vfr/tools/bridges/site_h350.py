"""H350 Henday / 82 Street (2011): Alberta 85094-1, one structure for 82 Street and the west path over the Henday, between retaining walls.

Sourced (docs/edmonton-bridges/reference/H350-henday-82-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps, deck edges, retaining walls (tops: LiDAR).
Assumed (flagged): the structure drawn as two decks side by side, wall thickness, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import json
import math
import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H350", "Henday / 82 Street"
DATUM = 684.00
F = "H350-henday-82-street"
LAT0, LON0 = 53.647, -113.4674
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h350-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h350_henday_82_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 11.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = (
    False  # the Henday is square to 82 Street: the slopes end at the retaining walls
)

CHAINS = {
    "av": dict(ways=[699534465, 103689998, 1091892046], far=MAIN_W),
    "path": dict(ways=[589539354, 589539353, -589539355], far=3.0, app=(60.0, 60.0)),
}
YH = {"henday": [1281085889, 1289376116]}
RAIL = []
BASE = dict(
    ab="85094-1",
    gsw="CONCD",
    spans=(40.31, 40.31),
    dmax=2.4,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="N", chain="av", way=103689998, skew=0.0, a0=6.3, wd=11.3, t=(-6.6, 4.7), carriage=10.9, n=4, cols=[-4.8, 2.7], bare=(1,)),
    dict(BASE, name="PATH", chain="path", way=589539353, twin="N", wd=4.5, t=(-1.29, 3.21), t1=(-1.99, 2.51), wap=3.0, carriage=3.8, n=2, cols=[1.0], inner=0, bare=(1,)),
]  # fmt: skip
MARKS = {
    "N": dict(
        yellow=[-1.07],
        solid=[2.98, -4.91],
        strips=[(4.3, 4.7, 0.85)],
        lamps=[(20.4, -1), (47.0, -1), (73.5, -1)],
    ),
    "PATH": dict(
        strips=[(-1.24, 3.16, 0.05)], lamps=[(74.6, -1), (48.0, -1), (21.5, -1)]
    ),
}


THIS = sys.modules[__name__]


# retaining walls along the Henday at both abutments: offsets from the 82 Street line where the tops are read, deck edge outwards
WALLS = {"R": (-6.6, -12.0, -20.0, -31.0), "L": (9.2, 14.0, 22.0, 34.5)}
BACK = (
    0.0,
    5.0,
    10.0,
    16.0,
)  # rows of ground behind the walls (m); the shared slopes narrow toward a deck end and leave a gap here
WALL_FOOT = 684.4 - DATUM  # below the ditch in front of the walls


def sample():
    interchange.sample(THIS)
    from lidar_pil import Grid

    dtm = Grid(SAMPLES.parent / "dtm-2018-1m.tif")
    fr = interchange.Frame(LAT0, LON0)
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    ax = interchange._roads(THIS, fr)["av"]["ax"]
    L = interchange.layout(THIS, fr, interchange._roads(THIS, fr))["N"]
    smp["walls"], smp["ground"] = {}, {}
    for end, sg in (("a0", -1), ("a1", 1)):
        for side, ts in WALLS.items():
            # the retained ground 4 to 7 m behind the wall
            smp["walls"][end + side] = [
                round(
                    max(
                        dtm.at(*fr.ll(*ax.en(L[end] + sg * b, t))) for b in (4, 5, 6, 7)
                    )
                    - DATUM,
                    3,
                )
                for t in ts
            ]
            # the first row is read 4 m back too: the ground next to the wall is smeared by the drop
            smp["ground"][end + side] = [
                [
                    round(
                        dtm.at(*fr.ll(*ax.en(L[end] + sg * max(4.0, b), t))) - DATUM, 3
                    )
                    for t in ts
                ]
                for b in BACK
            ]
    SAMPLES.write_text(json.dumps(smp), encoding="utf-8")


def _walls(m):
    """The retaining walls beside the abutments, 0.5 m thick, 0.6 m above the ground behind them, and that ground."""
    roads, lay = LAST
    ax, L, d = roads["av"]["ax"], lay["N"], DECKS[0]
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    tops, ground = smp["walls"], smp["ground"]
    for end, st, back in (("a0", "s0", -1), ("a1", "s1", 1)):
        for side, ts in WALLS.items():
            deck = d["ydeck"](L[st])
            ys = [min(deck - 0.35, y + 0.6) for y in tops[end + side]]
            P = [ax.en(L[end], t) for t in ts]
            for a, ya, b, yb in zip(P, ys, P[1:], ys[1:]):
                ln = math.hypot(b[0] - a[0], b[1] - a[1])
                u = (-(b[1] - a[1]) / ln * 0.25, (b[0] - a[0]) / ln * 0.25)
                q = lambda p, sg, y: (p[0] + sg * u[0], y, p[1] + sg * u[1])
                c = (
                    (a[0] + b[0]) / 2,
                    (WALL_FOOT + min(ya, yb)) / 2,
                    (a[1] + b[1]) / 2,
                )
                for sg in (-1, 1):
                    m.poly(
                        [
                            q(a, sg, WALL_FOOT),
                            q(b, sg, WALL_FOOT),
                            q(b, sg, yb),
                            q(a, sg, ya),
                        ],
                        CONC,
                        c,
                    )
                m.poly([q(a, -1, ya), q(b, -1, yb), q(b, 1, yb), q(a, 1, ya)], CONC, c)
            for p, y in ((P[0], ys[0]), (P[-1], ys[-1])):
                m.poly(
                    [q(p, -1, WALL_FOOT), q(p, 1, WALL_FOOT), q(p, 1, y), q(p, -1, y)],
                    CONC,
                    c,
                )
            # the ground behind the wall; its outer edges dip 0.6 m so that they end in the sim's terrain
            G = []
            for i, b in enumerate(BACK):
                G.append([])
                for j, t in enumerate(ts):
                    e, n = ax.en(L[end] + back * b, t)
                    dip = 0.6 if i == len(BACK) - 1 or j == len(ts) - 1 else 0.05
                    G[-1].append(
                        (e, min(ground[end + side][i][j], ys[j] - 0.1) - dip, n)
                    )
            for i in range(len(BACK) - 1):
                for j in range(len(ts) - 1):
                    a, b, c1, d1 = G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]
                    below = (a[0], min(a[1], b[1], c1[1], d1[1]) - 5.0, a[2])
                    for tri in ([a, b, c1], [a, c1, d1]):
                        m.poly(tri, GRASS, below)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    _walls(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
