"""M112 Highway 15 / 99 Avenue, Fort Saskatchewan: the two one-way 99 Avenue decks over Highway 15 (Alberta 77530-1 and -2) and the
1957 trail bridge over the same cutting 180 m north-west (Alberta 74540-1).

Sourced (docs/edmonton-bridges/reference/M112-highway-15-99-avenue NOTES.md, geometry.json "alberta_structures"): plan, OSM ways;
Alberta Structure-Export.csv: 77530-1 (1974, filed "RAILWAY AVE HWY. 15 GRADE SEPARATION"), one FC span of 32 m, clear roadway
7.9 m, gross 10.1 m, skew 1 deg, theoretical clearance 5.3 m; 77530-2 (1997), one CBT span of 34 m, clear roadway 10 m, clearance
5.2 m; 74540-1 (1957, "LOCAL ROAD OVER HIGHWAY 15 FLYOVER", now a trail), three PO spans 18.3, 24.4, 18.3 m, clear 4.9 m, gross
6.1 m, measured clearance 5.34 m; decks precast concrete.  Heights and deck edges, 2018 LiDAR: the 99 Avenue decks at about
627.6 m, each 12.5 to 13 m wide between the first-return edges, 1 to 2 m apart; Highway 15 at about 620.6 m; the trail deck at
about 626.5 m, about 7 m wide over the railings.
Assumed (flagged): girder counts and depths (FC capped at 1.27 m, Alberta Bridge Load Evaluation Manual; CBT capped at 1.9 m),
spill-through abutments, the 99 Avenue sidewalk widths (2.0 m, from the mapped path offsets), the trail bridge's three 1.0 m
concrete girders and its piers (two round columns under a cap), the trail's middle span centred on Highway 15 (its far abutment 1.5 m past the mapped end), no lamps.
"""

import json
import math
import sys

from bridgelib import *
import interchange
from t2lib import *

CODE, TITLE = "M112", "99 Avenue over Highway 15, Fort Saskatchewan"
DATUM = 618.00
F = "M112-highway-15-99-avenue"
LAT0, LON0 = 53.7022, -113.2270
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/m112-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_m112_hwy15_99_avenue"
VIEWS = [("a", 200.0, 30.0), ("b", 120.0, 25.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 400.0
MAXAPP = 150.0
RAMP_W = 9.0
MAIN_W = 9.0

CHAINS = {
    "neb": dict(
        ways=[31882131, 456373680, 31881864, 456373678], far=MAIN_W, inner=True
    ),
    "swb": dict(
        ways=[1341488644, 31882207, 31883952, 31881916], far=MAIN_W, inner=True
    ),
}
YH = {"hwy15_nwb": [31882645], "hwy15_seb": [685010206]}
RAIL = []
# t: LiDAR deck edges off each OSM line (left of travel positive; both decks' left side faces the other deck)
DECKS = [
    dict(
        name="NEB",
        chain="neb",
        way=31881864,
        ab="77530-1",
        wd=12.5,
        t=(-6.6, 5.9),
        carriage=7.9,
        lanes=2,
        n=7,
        gsw="CONCD",
        spans=(32.0,),
        cols=[],
        r=0.45,
        clr=5.3,
        dmax=1.27,
        lamps=0.0,
    ),
    dict(
        name="SWB",
        chain="swb",
        way=31882207,
        ab="77530-2",
        wd=13.0,
        t=(-6.3, 6.7),
        carriage=10.0,
        lanes=2,
        n=6,
        gsw="CONCD",
        spans=(34.0,),
        cols=[],
        r=0.45,
        clr=5.2,
        dmax=1.9,
        lamps=0.0,
    ),
]
WALK = {
    "NEB": -1,
    "SWB": -1,
}  # sidewalk side (outer, right of travel) on each deck, 2.0 m wide (ASSUMED)
TRAIL = 27239917
TSPANS = (18.3, 24.4, 18.3)  # 74540-1
T_W, T_GD = 6.1, 1.0  # gross width (Alberta); girder depth (ASSUMED)
T_COLS = (-1.8, 1.8)  # ASSUMED
T_S0 = 3.9  # first abutment: the middle span centred on the Highway 15 lines (s 29.7, 39.1; check())

THIS = sys.modules[__name__]


def _trail_axis(fr):
    return fr.axis(find_way(F, TRAIL))


def sample():
    interchange.sample(THIS)
    from lidar_pil import Grid

    base = ROOT / "docs/edmonton-bridges/reference" / F / "elevation"
    dtm, dsm = Grid(base / "dtm-2018-1m.tif"), Grid(base / "dsm-2018-1m.tif")
    fr = Frame(LAT0, LON0)
    ax = _trail_axis(fr)
    ss = [i * 1.0 for i in range(int(ax.L) + 1)]
    out = json.loads(SAMPLES.read_text(encoding="utf-8"))
    out["trail"] = dict(
        ss=ss,
        dsm=[round(dsm.at(*fr.ll(*ax.en(s, 0))) - DATUM, 3) for s in ss],
        dtm=[round(dtm.at(*fr.ll(*ax.en(s, 0))) - DATUM, 3) for s in ss],
    )
    SAMPLES.write_text(json.dumps(out), encoding="utf-8")
    print("added trail samples to", SAMPLES)


def _trail(m, fr, smp):
    ax = _trail_axis(fr)
    tp = smp["trail"]
    s0 = T_S0
    s1 = s0 + sum(TSPANS)
    # deck top: median of the first returns on the deck (the deck reads flat, 626.4 to 626.8 m) - 0.1
    top = sorted(v for s, v in zip(tp["ss"], tp["dsm"]) if s0 + 3 < s < s1 - 3)
    ytop = top[len(top) // 2] - 0.1
    y = lambda s: ytop
    slab = 0.25
    ribbon(
        m,
        ax,
        s0,
        s1,
        -T_W / 2,
        T_W / 2,
        lambda s: ytop - slab,
        y,
        CONC,
        step=12.0,
        sw_top=ASPHALT,
        sw_bot=CONCD,
    )
    for t in (-T_W / 2 + 0.9, 0.0, T_W / 2 - 0.9):
        ribbon(
            m,
            ax,
            s0,
            s1,
            t - 0.25,
            t + 0.25,
            lambda s: ytop - slab - T_GD,
            lambda s: ytop - slab,
            CONC,
            step=12.0,
        )
    for sg in (-1, 1):
        ribbon(
            m,
            ax,
            s0,
            s1,
            sg * T_W / 2 - 0.3 * (sg > 0),
            sg * T_W / 2 + 0.3 * (sg < 0),
            y,
            lambda s: ytop + 0.3,
            CONC,
            step=12.0,
        )
        railing(
            m,
            ax,
            s0,
            s1,
            sg * (T_W / 2 - 0.15),
            lambda s: ytop + 0.3,
            h=1.1,
            post_step=2.5,
            sw_post=RAILSTEEL,
            rails=3,
            step=12.0,
            post_w=0.1,
        )
    gnd = profile(list(zip(tp["ss"], tp["dtm"])))
    piers = [s0 + TSPANS[0], s0 + TSPANS[0] + TSPANS[1]]
    ys = ytop - slab - T_GD
    for q in piers:
        gy = gnd(q) - 0.4
        for t in T_COLS:
            e, n = ax.en(q, t)
            cyl(m, e, n, 0.4, 0.4, gy, ys - 0.9, CONC, n=14)
        prism(
            m,
            nose_plan(ax, q, 0.0, 0.5, T_W / 2 - 0.3, 0.0, (False, False)),
            ys - 0.9,
            ys,
            CONCD,
        )
    for s, sg in ((s0, -1), (s1, 1)):  # abutment seats
        yb = gnd(s) - 1.0
        ribbon(
            m,
            ax,
            s - (1.5 if sg < 0 else 0.0),
            s + (0.0 if sg < 0 else 1.5),
            -T_W / 2 - 0.4,
            T_W / 2 + 0.4,
            yb,
            ys + 0.1,
            CONCD,
        )
    return dict(
        s0=s0, s1=s1, piers=piers, ytop=ytop, pier_ground=[gnd(q) for q in piers]
    )


def _walks(m, fr):
    roads, lay = LAST
    for d in DECKS:
        r, L = roads[d["chain"]], lay[d["name"]]
        sub = Axis([r["ax"].en(s, 0) for s in r["ax"].stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        sg = WALK[d["name"]]
        edge = d["t"][0] if sg < 0 else d["t"][1]
        a, b = sorted((edge - sg * 0.5, edge - sg * 2.5))
        ribbon(
            m,
            sub,
            0.0,
            sub.L,
            a,
            b,
            yl,
            lambda s: yl(s) + 0.18,
            CONC,
            step=12.0,
            sw_top=CONC,
        )


def build():
    out = interchange.build(THIS)
    m = out["parts"][0][1]
    fr = out["frame"]
    _walks(m, fr)
    t = _trail(m, fr, json.loads(SAMPLES.read_text(encoding="utf-8")))
    print(
        "trail (s0, s1, piers, deck top, pier ground):",
        round(t["s0"], 1),
        round(t["s1"], 1),
        [round(q, 1) for q in t["piers"]],
        round(t["ytop"] + DATUM, 2),
        [round(g + DATUM, 2) for g in t["pier_ground"]],
    )
    return out


def check():
    """Where Highway 15 crosses the trail deck line, against its pier stations."""
    fr = Frame(LAT0, LON0)
    ax = _trail_axis(fr)
    s0 = T_S0
    print(
        "trail way",
        round(ax.L, 1),
        "m; abutments",
        round(s0, 1),
        round(s0 + sum(TSPANS), 1),
        "piers",
        round(s0 + TSPANS[0], 1),
        round(s0 + TSPANS[0] + TSPANS[1], 1),
    )
    P = ax.p
    for name, w in YH.items():
        Q = [fr.en(*p) for p in find_way(F, w[0])]
        for i, (a, b) in enumerate(zip(P, P[1:])):
            for c, e in zip(Q, Q[1:]):
                d1 = (b[0] - a[0], b[1] - a[1])
                d2 = (e[0] - c[0], e[1] - c[1])
                den = d1[0] * d2[1] - d1[1] * d2[0]
                if abs(den) < 1e-9:
                    continue
                u = ((c[0] - a[0]) * d2[1] - (c[1] - a[1]) * d2[0]) / den
                v = ((c[0] - a[0]) * d1[1] - (c[1] - a[1]) * d1[0]) / den
                if 0 <= u <= 1 and 0 <= v <= 1:
                    print(
                        " ",
                        name,
                        "crosses the trail at s =",
                        round(ax.cum[i] + u * math.hypot(*d1), 1),
                    )


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
