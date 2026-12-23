"""H38 Henday / Stony Plain Road (2011): Alberta file 81038, the Henday over Stony Plain Road and 100 Avenue (Highway 16A), and the
north-to-west and south-to-east ramp bridges.

Sourced (docs/edmonton-bridges/reference/H38-henday-stony-plain-road NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways (N1 153725870, N2 174256537, S1 153725863, S2 153725882, NW 118455920, SE 153725858).  The one-lane ways 274090930
    and 153725859 are the loop-ramp lanes on N1 and S1 (one deck each on the 2019 aerial), so they are not separate decks here;
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv and the 2013 inspections: spans, NU girders, girder counts (not N1), three columns at S2, 5.4 to
    5.6 m clearance;
  * 2019 aerial: deck edges, joints (abutment stations and skews), pier position between the 100 Avenue carriageways, lane lines, the
    barrier and the strip outside it on the west side of S1 and S2.
Assumed (flagged): girder depth (span / 20, capped by the clearance), N1's girder count and columns, column size, what the west
strip is for (drawn as concrete), ramp roadway width 8.6 m, 4:1 slopes.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "H38", "Henday / Stony Plain Road"
DATUM = 680.00
F = "H38-henday-stony-plain-road"
LAT0, LON0 = 53.540, -113.659
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h38-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h38_henday_stony_plain"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1100.0
MAXAPP = 400.0
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
APPROACH_HOLD = 26.0  # full deck width to where the loop ramps start

CHAINS = {
    "hnb": dict(ways=[325101487, 153725870, 174256542, 174256537, 122128551], far=MAIN_W, inner=True),
    "hsb": dict(ways=[847002325, 153725863, 153725865, 847002346, 153725882, 847002323], far=MAIN_W, inner=True),
    "nw": dict(ways=[274090929, 118455920, 937887468, 153725902], far=RAMP_W),
    "se": dict(ways=[153457054, 153725858, 153725875], far=RAMP_W),
    # the loop ramps stop where their lane joins the wide N1 and S1 decks
    "loop_s1": dict(ways=[153725880], far=RAMP_W),
    "loop_s1_out": dict(ways=[274090931], far=RAMP_W),
    "loop_n1": dict(ways=[1370757944], far=RAMP_W),
    "loop_n1_out": dict(ways=[274090932], far=RAMP_W),
}  # fmt: skip
YH = {
    "ave100": [263824888, 613255276, 937887507, 25398656],
    "spr": [622611466, 847002343, 847002334],
    "ramps": [937887489, 937887509, 937887488, 937887467],
}
RAIL = []
BASE = dict(gsw="CONCD", r=0.6, clr=5.4, dmax=2.5, cap_mid=True, lanes=1)
# carriage = wd - 0.6 hides girder_deck's edge lines under the barriers of the four Henday decks: MARKS has the real ones
DECKS = [
    dict(BASE, name="N1", ab="81038-1 N1", chain="hnb", way=153725870, skew=0.485, a0=23.7, spans=(25.005, 43.008),
         wd=27.6, t=(-21.5, 6.1), t1=(-20.1, 6.1), carriage=27.0, n=11, cols=[-16.4, -7.6, 1.2], lamps=60.0),
    dict(BASE, name="N2", ab="81038-5 N2", chain="hnb", way=174256537, a0=22.7, spans=(49.13,),
         wd=20.7, t=(-14.3, 6.4), t1=(-13.4, 6.4), carriage=20.1, n=9, cols=[], lamps=60.0),
    dict(BASE, name="S1", ab="81038-6 S1", chain="hsb", way=153725863, a0=23.4, spans=(51.36,),
         wd=31.8, t=(-23.2, 8.6), t1=(-22.2, 8.6), carriage=31.2, n=14, cols=[], lamps=60.0),
    dict(BASE, name="S2", ab="81038-7 S2", chain="hsb", way=153725882, skew=0.5, a0=26.7, spans=(46.009, 25.005),
         wd=26.0, t=(-17.6, 8.4), t1=(-16.6, 8.4), carriage=25.4, n=10, cols=[-13.0, -4.4, 4.2], lamps=60.0),
    dict(BASE, name="NW", ab="81038-8 NW", chain="nw", way=118455920, skew=-0.15, a0=0.8, spans=(34.813,),
         wd=10.9, n=4, cols=[], clr=5.6, lamps=0.0),
    dict(BASE, name="SE", ab="81038-9 SE", chain="se", way=153725858, skew=0.18, a0=22.0, spans=(39.127,),
         wd=10.0, t=(-5.4, 4.6), n=4, cols=[], clr=5.5, lamps=0.0),
]  # fmt: skip
# lane lines off the 2019 aerial, metres left of the OSM line at the start and end of the deck: yellow edge, dashes, solid white
MARKS = {
    "N1": ((2.7, 2.7), [-1.0, -4.8], [(-8.6, -8.6), (-13.0, -11.1), (-18.3, -15.8)]),
    "N2": ((2.9, 2.9), [-0.9, -4.5, -8.4], [(-10.7, -9.9)]),
    "S1": ((5.0, 5.0), [1.1, -2.6], [(-6.2, -6.2), (-10.9, -9.4), (-15.7, -14.2)]),
    "S2": ((4.9, 4.9), [1.1, -2.6, -6.3], [(-9.5, -8.8)]),
}
# west barrier on S1 and S2 at the start and end of the deck; a concrete strip lies outside it
BARRIER = {"S1": (-19.4, -18.4), "S2": (-13.2, -12.4)}

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _details(m):
    """Lane lines on the Henday decks, and the west barrier and strip on S1 and S2."""
    roads, lay = LAST
    for d in DECKS:
        if d["name"] not in MARKS:
            continue
        ax, L = roads[d["chain"]]["ax"], lay[d["name"]]
        sub = Axis([ax.en(s, 0) for s in ax.stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        dax = interchange._skew_deck(
            sub, L["k"], yl, {k: v for k, v in d.items() if k != "t1"}
        )
        n = 6

        def strip(ta, tb, lo, hi, sw, s0=0.0, s1=sub.L):
            """A band between lateral offsets ta and tb (each: at the start, at the end of the deck)."""
            at = lambda p, s: p[0] + (p[1] - p[0]) * s / sub.L
            q = [s0 + (s1 - s0) * i / n for i in range(n + 1)]
            for a, b in zip(q, q[1:]):
                c = dax.p3(
                    (a + b) / 2,
                    (at(ta, a) + at(tb, a)) / 2,
                    yl((a + b) / 2) + (lo + hi) / 2,
                )
                P = lambda s, t, h: dax.p3(s, at(t, s), yl(s) + h)
                m.poly([P(a, ta, hi), P(b, ta, hi), P(b, tb, hi), P(a, tb, hi)], sw, c)
                if hi > 0.05:
                    m.poly(
                        [P(a, ta, lo), P(b, ta, lo), P(b, ta, hi), P(a, ta, hi)], sw, c
                    )
                    m.poly(
                        [P(a, tb, lo), P(b, tb, lo), P(b, tb, hi), P(a, tb, hi)], sw, c
                    )

        line = lambda t, sw: strip(
            (t[0] - 0.08, t[1] - 0.08), (t[0] + 0.08, t[1] + 0.08), 0.0, 0.02, sw
        )
        yellow, dashes, solid = MARKS[d["name"]]
        line(yellow, YELLOWR)
        for t in solid:
            line(t, WHITE)
        n = 1
        for t in dashes:
            s = 2.0
            while s + 3.0 < sub.L:
                strip((t - 0.07,) * 2, (t + 0.07,) * 2, 0.0, 0.02, WHITE, s, s + 3.0)
                s += 9.0
        n = 6
        if d["name"] in BARRIER:
            b = BARRIER[d["name"]]
            strip((b[0] - 0.2, b[1] - 0.2), (b[0] + 0.2, b[1] + 0.2), 0.0, 0.85, CONC)
            strip(
                (d["t"][0] + 0.7, d["t1"][0] + 0.7),
                (b[0] - 0.25, b[1] - 0.25),
                0.0,
                0.04,
                CONC,
            )


def build():
    out = interchange.build(THIS)
    _details(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
