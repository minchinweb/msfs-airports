"""H51 Henday / Baseline Road (2016): Alberta 77556-5 (Baseline Road, one structure for both carriageways), -6 (W-S ramp) and -7 (E-N ramp)
over both Henday carriageways.

Sourced (docs/edmonton-bridges/reference/H51-henday-baseline-road NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2018 LiDAR: the retaining walls (abutment stations and skew).  The City's 2019 aerial is blank here.
Assumed (flagged): lane lines, girder count and depth, columns, the split of the shared deck at the raised median, no lamps, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H51", "Henday / Baseline Road"
DATUM = 685.00
F = "H51-henday-baseline-road"
LAT0, LON0 = 53.5404, -113.3427
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h51-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h51_henday_baseline_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 600.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "wb": dict(
        ways=[324629659, 324629664, 324629663, 32833319], far=MAIN_W, inner=True
    ),
    "eb": dict(
        ways=[324629658, 1257968464, 208364040, 324629657, 1257965956],
        far=MAIN_W,
        inner=True,
    ),
    "ws": dict(ways=[363973458, 103573714, 32831685], far=RAMP_W),
    "en": dict(ways=[445406395, 103573722, 32832637], far=RAMP_W),
}
YH = {"henday": [32832676, 358576724]}
RAIL = []
BASE = dict(gsw="CONCD", r=0.6, cap_mid=True, lanes=1, dmax=2.4, lamps=0.0, skew=0.125)
DECKS = [
    dict(BASE, name="WB", ab="77556-5 WB", chain="wb", way=324629664, a0=-0.9, spans=(48.4, 48.2), wd=17.8, t=(-11.2, 6.6), carriage=17.2,
         n=7, cols=[-8.5, -2.3, 3.9], bare=(1,), clr=6.3),
    dict(BASE, name="EB", ab="77556-5 EB", chain="eb", way=208364040, twin="WB", spans=(48.4, 48.2), wd=17.7, t=(-11.1, 6.6), carriage=17.1,
         n=7, cols=[-8.5, -2.3, 3.9], bare=(1,), clr=6.3),
    dict(BASE, name="WS", ab="77556-6 WS", chain="ws", way=103573714, a0=-0.3, spans=(48.8, 47.4), wd=10.4, t=(-6.3, 4.1), carriage=9.8,
         n=4, cols=[-3.8, 1.6], bare=(), inner=0, clr=6.2),
    dict(BASE, name="EN", ab="77556-7 EN", chain="en", way=103573722, a0=-2.4, spans=(47.9, 48.8), wd=10.3, t=(-4.5, 5.8), carriage=9.7,
         n=4, cols=[-2.0, 3.3], bare=(), inner=0, clr=6.0),
]  # fmt: skip
MARKS = {
    "WB": dict(yellow=[5.2], dash=[1.7, -2.0], solid=[-5.7], strips=[(5.7, 6.6, 0.18)]),
    "EB": dict(yellow=[5.2], dash=[1.7, -2.0], solid=[-5.7], strips=[(5.7, 6.6, 0.18)]),
    "WS": dict(yellow=[2.4], solid=[-2.4]),
    "EN": dict(yellow=[3.0], solid=[-1.8]),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
