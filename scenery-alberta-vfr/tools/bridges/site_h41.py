"""H41 Henday / 137 Avenue and CN (2011): Alberta 85085-1 and -2 over the CN Sangudo Subdivision, 85086-1 and -2 over 137 Avenue.

Sourced (docs/edmonton-bridges/reference/H41-henday-137-avenue NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, gore hatching.
Assumed (flagged): girder count and depth, columns, 5.4 m clearance over the road and 6.7 m over the track (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H41", "Henday / 137 Avenue and CN"
DATUM = 678.00
F = "H41-henday-137-avenue"
LAT0, LON0 = 53.6006, -113.63
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h41-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h41_henday_137_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 16.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "eb": dict(
        ways=[135615563, 153728364, 153728366, 135618594, 1264021467],
        far=MAIN_W,
        inner=True,
    ),
    "wb": dict(
        ways=[1275485462, 135719079, 135719231, 153728367, 153728365, 1275485464],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {"av137": [118508811, 219618298], "path": [370369665]}
RAIL = [37689093]
BASE = dict(gsw="CONCD", r=0.6, cap_mid=True, lanes=1, lamps=0.0)
DECKS = [
    dict(BASE, name="E1", ab="85085-1 E", chain="eb", way=153728364, skew=-0.72, a0=13.8, spans=(21.0,), wd=17.5, t=(-12.2, 5.35), carriage=16.9, n=6, cols=[], dmax=1.2, clr=6.7, bare=()),
    dict(BASE, name="E2", ab="85086-2 E", chain="eb", way=135618594, skew=-0.24, a0=5.95, spans=(44.3,), wd=24.1, t=(-15.35, 6.84), t1=(-17.11, 7.0), carriage=21.6, n=9, cols=[], dmax=2.4, clr=5.4, bare=()),
    dict(BASE, name="W2", ab="85086-1 W", chain="wb", way=135719079, skew=-0.25, a0=6.9, spans=(44.0,), wd=26.1, t=(-14.91, 11.14), t1=(-14.06, 11.67), carriage=25.4, n=10, cols=[], dmax=2.4, clr=5.4, bare=()),
    dict(BASE, name="W1", ab="85085-2 W", chain="wb", way=153728367, skew=-0.74, a0=8.7, spans=(21.0,), wd=17.6, t=(-6.3, 11.25), carriage=16.9, n=6, cols=[], dmax=1.2, clr=6.7, bare=()),
]  # fmt: skip
MARKS = {
    "E1": dict(yellow=[2.3], dash=[-1.3, -5.0], solid=[-8.8]),
    "W1": dict(yellow=[8.4], dash=[4.9, 1.2], solid=[-2.4]),
    "E2": dict(yellow=[3.66], dash=[0.3, -3.25], solid=[-6.7]),
    "W2": dict(yellow=[7.63], dash=[4.2, 0.68], solid=[-3.14]),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _hatch(m):
    """White gore bars on the unopened ramp lane of the two 137 Avenue decks: 10 m long, from the outer barrier to the edge line."""
    roads, lay = LAST
    for name, t0, t1, first, step in (
        ("E2", -14.6, -7.6, 8.0, 17.4),
        ("W2", -13.8, -3.2, 8.0, 17.4),
    ):
        d = [x for x in DECKS if x["name"] == name][0]
        ax, L = roads[d["chain"]]["ax"], lay[name]
        sub = Axis([ax.en(s, 0) for s in ax.stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        dax = interchange._skew_deck(sub, L["k"], yl, d)
        s = first
        while s + 10.0 < sub.L:
            deck_marks._band(
                m, dax, yl, s, s + 10.0, -0.25, 0.25, deck_marks.H, WHITE, (t0, t1)
            )
            s += step


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    _hatch(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
