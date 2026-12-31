"""Q349 Highway 2 / CN at Morinville (1985 and 2024): Alberta 76054-2 southbound and 76054-3 northbound over the CN Westlock Subdivision.

The northbound bridge was replaced in 2024, after every survey and photo used here except the last, which shows its foundations. Its
spans are Alberta"s, its piers and abutments are placed on those foundations, and its level is the old bridge"s.

Sourced (docs/edmonton-bridges/reference/Q349-highway-2-cn-morinville NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2015 LiDAR (the 2018 flight stops short of Morinville) (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * Esri World Imagery, 2014 and 2025 releases: joints (abutment stations, skew), lane lines, medians.
Assumed (flagged): the northbound deck width (clear roadway + 1.5 m) and level, girder count and depth, columns, 6.5 m clearance over the track, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q349", "Highway 2 / CN, Morinville"
DATUM = 702.00
F = "Q349-highway-2-cn-morinville"
LAT0, LON0 = 53.7965, -113.6612
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q349-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q349_highway_2_cn_morinville"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
APP_UNDER = 2.5  # the sim's ground is lower than the LiDAR's: an approach ended above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 11.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "sb": dict(
        ways=[317975177, 132600956, 132600957],
        far=MAIN_W,
        inner=True,
        app=(240.0, 300.0),
    ),
    "nb": dict(
        ways=[1024690955, 132600955, 132600954],
        far=MAIN_W,
        inner=True,
        app=(300.0, 240.0),
    ),
}
YH = {}
RAIL = [96048819]
BASE = dict(gsw="CONCD", clr=6.5, r=0.6, cap_mid=True, lanes=1, lamps=0.0)
DECKS = [
    dict(BASE, name="S", ab="76054-2 S", chain="sb", way=132600956, skew=0.17, a0=0.0, spans=(11.1, 13.0, 11.1), wd=17.7, t=(-9.47, 8.23), carriage=17.1, n=7, cols=[-7.5, -0.6, 6.2], dmax=0.75, bare=()),
    dict(BASE, name="N", ab="76054-3 N", chain="nb", way=132600955, skew=0.17, a0=4.0, spans=(11.0, 16.256, 11.0), wd=15.1, t=(-8.8, 6.3), carriage=14.5, n=6, cols=[-6.8, -1.2, 4.3], dmax=0.7, bare=()),
]  # fmt: skip
MARKS = {
    "S": dict(yellow=[4.4], dash=[0.7, -3.2], solid=[-6.9]),
    "N": dict(yellow=[2.35], dash=[-1.05], solid=[-4.85]),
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
