"""W343 Whitemud Drive / 17 Street: Alberta 85248-1, Whitemud Drive over 17 Street (2011), and 85046-1, Whitemud Drive and two ramps over
the CN Camrose Subdivision 350 m further east (1997).

Sourced (docs/edmonton-bridges/reference/W343-whitemud-17-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways; heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: 85248-1, one NU span of 41 m, gross width 36.6 m; 85046-1, one RB span of 13.9 m, 7.1 m over the rails;
  * 2019 aerial: joints (abutment stations of 85248), deck edges, lane lines, barriers, the wingwalls at the railway;
  * the abutments of 85046 run parallel to the track (2019 aerial).
The bare-earth LiDAR kept the 85046 deck as ground, so the track level under it is the one read just north of it (RAIL_LEVEL).
Assumed (flagged): each structure drawn as decks side by side on the OSM lines, girder count and depth, 5.4 m clearance over 17 Street
(none is published), the 85046 deck drawn 58 m wide as on the aerial and LiDAR (Alberta gives 51.1 m), wingwall tops from the LiDAR, no
lamps on the decks (high masts stand beside the road).
"""

import json
import math
import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W343", "Whitemud Drive / 17 Street"
DATUM = 708.00
F = "W343-whitemud-17-street"
LAT0, LON0 = 53.4822, -113.3664
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w343-samples.json"
STEP = 1.5  # the CN deck is only 13.9 m long
LAST = None
MODEL = "br_w343_whitemud_17_street"
VIEWS = [("a", 205.0, 35.0), ("b", 20.0, 25.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 400.0
RAMP_W = 9.5
MAIN_W = 14.5
DECK_REF_PCT = 30  # vehicles on the deck always read high
APRON = 30.0  # the bare earth drops to 17 Street up to 26 m before the abutments: run straight to the decks from 30 m out
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # abutment walls: no slope over 17 Street or the track

BANK = 2.5  # the banks beside the track are steeper than the usual 4:1 (2018 LiDAR)

CHAINS = {
    "wb": dict(ways=[62049736, 1278169166, 518408594, 518408593, 102756471, 1112423231], far=MAIN_W, inner=True),
    "eb": dict(ways=[1112423217, 102756469, 137338425, 518408595, 518408596], far=MAIN_W, inner=True),
    "wr": dict(ways=[137338423, 518408591, 518408592, 1286185267, 471751390, 471751389], far=RAMP_W, slope=BANK),
    "er": dict(ways=[447782079, 472828796, 518408597, 472828797], far=RAMP_W, slope=BANK),
}  # fmt: skip
YH = {"st17": [62049873, 62051137]}
RAIL = [23426775]
RAIL_LEVEL = 708.7  # 2018 LiDAR, the track 27 to 80 m north of the deck centre
ST17 = dict(
    ab="85248-1",
    gsw="CONCD",
    spans=(41.0,),
    cols=[],
    r=0.6,
    clr=5.4,
    dmax=2.0,
    lamps=0.0,
    lanes=1,
    n=8,
    bare=(),
)
CN = dict(
    ab="85046-1",
    gsw="CONCD",
    spans=(13.9,),
    cols=[],
    r=0.6,
    clr=7.1,
    dmax=1.6,
    lamps=0.0,
    lanes=1,
    n=7,
    skew="road",
)
DECKS = [
    dict(ST17, name="WB", chain="wb", way=102756471, a0=7.2, wd=18.6, t=(-10.4, 8.2), carriage=18.0),
    dict(ST17, name="EB", chain="eb", way=102756469, a0=27.4, wd=18.2, t=(-11.2, 7.0), carriage=17.6),
    dict(CN, name="CN WR", chain="wr", way=518408591, wd=13.8, t=(-6.5, 7.3), t1=(-6.5, 8.1), carriage=13.2, inner=0, bare=(1,)),
    dict(CN, name="CN WB", chain="wb", way=518408594, wd=17.4, t=(-8.7, 8.7), carriage=16.8, bare=(-1, 1)),
    dict(CN, name="CN EB", chain="eb", way=518408595, wd=15.5, t=(-9.0, 6.5), carriage=14.9, bare=(-1, 1)),
    dict(CN, name="CN ER", chain="er", way=518408597, wd=12.0, t=(-6.2, 5.8), t1=(-6.2, 4.9), carriage=11.4, inner=0, bare=(1,)),
]  # fmt: skip
W = 0.85  # barrier height
MARKS = {
    "WB": dict(yellow=[4.7], dash=[1.1, -2.7], solid=[-6.3]),
    "EB": dict(yellow=[3.3], dash=[-0.2], solid=[-3.9], strips=[(-7.35, -6.9, W)]),
    "CN WR": dict(solid=[5.5, 0.9, -2.9]),
    "CN WB": dict(yellow=[4.0], dash=[0.3, -3.5], solid=[-7.2], strips=[(7.2, 7.6, W)]),
    "CN EB": dict(yellow=[2.5], dash=[-1.1], solid=[-4.6], strips=[(4.9, 5.3, W), (-8.4, -8.0, W)]),
    "CN ER": dict(solid=[2.9, -2.9], strips=[(4.2, 4.6, W)]),
}  # fmt: skip
# wingwalls of 85046, read off the 2019 aerial (lat, lon), from the abutment outwards
WINGS = {
    "nw": [(53.482693, -113.363831), (53.482788, -113.364093), (53.482863, -113.364159)],
    "ne": [(53.482705, -113.363616), (53.482845, -113.363502), (53.482887, -113.363574)],
    "sw": [(53.482177, -113.363450), (53.482031, -113.363562), (53.481911, -113.363484)],
    "se": [(53.482213, -113.363254), (53.482118, -113.362977), (53.482015, -113.362880)],
}  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)
    from lidar_pil import Grid

    dtm = Grid(SAMPLES.parent / "dtm-2018-1m.tif")
    fr = Frame(LAT0, LON0)
    s = json.loads(SAMPLES.read_text(encoding="utf-8"))
    for d in DECKS:
        if d["name"].startswith("CN"):
            s["bridges"][d["name"]]["under_road"] = [round(RAIL_LEVEL - DATUM, 3)]
    s["wings"] = {}
    for k, pts in WINGS.items():
        top = []
        for p in pts:
            e, n = fr.en(*p)
            v = [
                dtm.at(*fr.ll(e + a, n + b)) for a in range(-3, 4) for b in range(-3, 4)
            ]
            top.append(round(max(v) - DATUM, 3))  # the retained side
        s["wings"][k] = top
    SAMPLES.write_text(json.dumps(s), encoding="utf-8")


def _rail_abutments(m):
    """The CN abutments down to the track, and the wingwalls."""
    roads, lay = LAST
    tops = json.loads(SAMPLES.read_text(encoding="utf-8"))["wings"]
    foot = RAIL_LEVEL - DATUM - 0.6
    ends = []
    for d in DECKS:
        if not d["name"].startswith("CN"):
            continue
        r, L = roads[d["chain"]], lay[d["name"]]
        ax = r["ax"]
        sub = Axis([ax.en(s, 0) for s in ax.stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        dax = interchange._skew_deck(sub, L["k"], yl, d)
        lo, hi = d["t"]
        for s, sg in ((0.0, -1), (sub.L, 1)):
            # girder_deck's own abutment stops 1 m below the girders: carry on down from there, 5 cm proud of it
            top = yl(s) - 0.3 - 1.6 - 0.9
            a, b = (s - 1.8, s + 0.05) if sg < 0 else (s - 0.05, s + 1.8)
            ribbon(
                m,
                dax,
                a,
                b,
                lo - (0.0 if 1 not in d["bare"] or -1 in d["bare"] else 0.6),
                hi,
                foot,
                top,
                CONC,
            )
        ends.append(yl(0.0))
    for k, pts in WINGS.items():
        fr = Frame(LAT0, LON0)
        P = [fr.en(*p) for p in pts]
        # wall tops: 0.9 m above the retained ground, or above the drawn bank where that is higher
        deck = min(ends)
        bank = [deck - abs(p[1] - P[0][1]) / BANK for p in P]
        ys = [deck - 0.7] + [
            min(deck - 0.7, max(y, b) + 0.9) for y, b in list(zip(tops[k], bank))[1:]
        ]
        for (a, ya), (b, yb) in zip(zip(P, ys), list(zip(P, ys))[1:]):
            ln = math.hypot(b[0] - a[0], b[1] - a[1])
            u = (-(b[1] - a[1]) / ln * 0.25, (b[0] - a[0]) / ln * 0.25)
            q = lambda p, sg, y: (p[0] + sg * u[0], y, p[1] + sg * u[1])
            c = ((a[0] + b[0]) / 2, (foot + min(ya, yb)) / 2, (a[1] + b[1]) / 2)
            for sg in (-1, 1):
                m.poly(
                    [q(a, sg, foot), q(b, sg, foot), q(b, sg, yb), q(a, sg, ya)],
                    CONC,
                    c,
                )
            m.poly([q(a, -1, ya), q(b, -1, yb), q(b, 1, yb), q(a, 1, ya)], CONC, c)
            for p, y in ((a, ya), (b, yb)):
                m.poly(
                    [q(p, -1, foot), q(p, 1, foot), q(p, 1, y), q(p, -1, y)], CONC, c
                )


def build():
    out = interchange.build(THIS)
    m = out["parts"][0][1]
    deck_marks.add(THIS, m)
    _rail_abutments(m)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
