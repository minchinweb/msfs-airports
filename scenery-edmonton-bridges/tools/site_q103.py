"""Q103 Highway 2 / Highway 642 (1966 and 1985): Alberta 76102-1 northbound and 76102-2 southbound over 100 Avenue at Morinville.

Sourced (docs/edmonton-bridges/reference/Q103-highway-2-highway-642 NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2015 LiDAR (the 2018 flight stops short of Morinville) (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * Esri World Imagery: joints (abutment stations, skew), lane lines, medians.
Assumed (flagged): girder count and depth, columns, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q103", "Highway 2 / Highway 642"
DATUM = 699.00
F = "Q103-highway-2-highway-642"
LAT0, LON0 = 53.8018, -113.6612
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q103-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q103_highway_2_highway_642"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
APP_UNDER = 2.5  # the sim's ground is lower than the LiDAR's: an approach ended above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 11.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "sb": dict(ways=[25420906, 317975175, 317975177], far=MAIN_W, inner=True),
    "nb": dict(ways=[132600954, 317975178, 317975176], far=MAIN_W, inner=True),
}
YH = {"hwy642": [479253698]}
RAIL = []
BASE = dict(gsw="CONCD", clr=5.46, r=0.6, cap_mid=True, lanes=1, lamps=0.0)
DECKS = [
    dict(BASE, name="S", ab="76102-2 S", chain="sb", way=317975175, skew=0.0, a0=0.4, spans=(10.0, 20.0, 10.0), wd=15.7, t=(-6.95, 8.78), t1=(-6.46, 7.66), carriage=15.1, n=6, cols=[-5.0, 0.9, 6.8], dmax=1.0, bare=()),
    dict(BASE, name="N", ab="76102-1 N", chain="nb", way=317975178, skew=0.0, a0=0.4, spans=(12.2, 16.8, 12.2), wd=15.6, t=(-8.33, 7.03), t1=(-8.38, 7.22), carriage=14.8, n=6, cols=[-6.3, -0.7, 5.0], dmax=0.7, bare=()),
]  # fmt: skip
MARKS = {
    "S": dict(yellow=[5.06], dash=[1.06], solid=[-2.94]),
    "N": dict(yellow=[2.94], dash=[-0.73], solid=[-4.41]),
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
