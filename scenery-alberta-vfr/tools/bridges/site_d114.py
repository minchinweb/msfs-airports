"""D114 Highway 28 / 195 Avenue (2011): Alberta 85103-1, 195 Avenue and the north path over both carriageways of Highway 28.

Sourced (docs/edmonton-bridges/reference/D114-highway-28-195-avenue NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * Esri World Imagery: joints (abutment stations, skew), lane lines, medians.
Assumed (flagged): the structure drawn as two decks side by side, lane lines, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "D114", "Highway 28 / 195 Avenue"
DATUM = 685.00
F = "D114-highway-28-195-avenue"
LAT0, LON0 = 53.6579, -113.4986
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/d114-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_d114_highway_28_195_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
DECK_LIFT = APP_LIFT = 0.3  # small patches of ground showed (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 10.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "av": dict(ways=[103690025, 103690004, 103690026, -456373657], far=MAIN_W),
    "path": dict(ways=[842017889, 842017890], far=3.0, app=(60.0, 60.0)),
}
YH = {"hwy28": [62233099, 62321270]}
RAIL = []
BASE = dict(
    ab="85103-1",
    gsw="CONCD",
    spans=(47.9, 52.9),
    dmax=2.4,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="E", chain="av", way=103690004, skew=-1.05, a0=13.5, wd=10.9, t=(-6.37, 4.5), t1=(-6.01, 4.5), carriage=10.3, n=4, cols=[-4.4, 2.5], bare=(1,)),
    dict(BASE, name="PATH", chain="path", way=842017890, twin="E", wd=5.2, t=(-1.88, 3.3), t1=(-1.87, 2.96), wap=3.0, carriage=4.6, n=2, cols=[0.7], inner=0, bare=(1,)),
]  # fmt: skip
MARKS = {
    "E": dict(yellow=[-0.99], solid=[2.57, -4.65], strips=[(4.04, 4.5, 0.85)]),
    "PATH": dict(strips=[(-1.35, 3.24, 0.05)]),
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
