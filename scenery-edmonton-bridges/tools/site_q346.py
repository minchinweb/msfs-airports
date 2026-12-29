"""Q346 Highway 37 / Sturgeon River (1969): Alberta 876-1, three short precast spans west of Namao.

Sourced (docs/edmonton-bridges/reference/Q346-highway-37-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * Esri World Imagery: joints (abutment stations, skew), lane lines, medians.
Assumed (flagged): lane lines, girder count and depth, columns, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q346", "Highway 37 / Sturgeon River"
DATUM = 649.20
F = "Q346-highway-37-sturgeon-river"
LAT0, LON0 = 53.71587, -113.55326
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q346-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q346_highway_37_sturgeon_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
APP_UNDER = 2.5  # the sim's ground is lower than the LiDAR's: an approach ended above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 9.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "hw": dict(ways=[185219297, 27003590, 27003592], far=MAIN_W),
}
YH = {"river": [27145270]}
RAIL = []
BASE = dict(
    ab="876-1",
    gsw="CONCD",
    spans=(15.2, 15.2, 15.2),
    dmax=0.7,
    clr=2.0,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="H37", chain="hw", way=27003590, skew=0.0, a0=0.6, wd=12.6, t=(-6.39, 6.26), t1=(-6.9, 5.67), carriage=12.0, n=5, cols=[-4.4, 4.3], bare=()),
]  # fmt: skip
MARKS = {
    "H37": dict(yellow=[0.07], solid=[4.08, -3.94]),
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
