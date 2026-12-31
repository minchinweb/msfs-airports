"""Y73 CN over Yellowhead at 121 Street: Alberta 79069-2 (west, 1979) and 79069-1 (east, B172, 1980).

Sourced (docs/edmonton-bridges/reference/Y73-yellowhead-cn-121-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json (the east track curves across its bridge);
  * heights and deck edges: 2018 LiDAR (interchange.py); ends and the median piers: 2019 aerial;
  * Alberta Structure-Export.csv: west, four spans of 13.5, 18.1, 18.1 and 13.6 m, CB; east, four of 22.6, 21.7, 21.7 and 15.3 m, CC.
Assumed (flagged): concrete girders and their depth, pier columns, square ends, no published clearance (5.4 m assumed).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y73", "CN over Yellowhead at 121 Street"
DATUM = 665.0
F = "Y73-yellowhead-cn-121-street"
LAT0, LON0 = 53.5807, -113.5306
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y73-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y73_yellowhead_cn_121_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 120.0
RAMP_W = 8.6
MAIN_W = 5.0

APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = dict(
    west=dict(ways=[148390332, 148390331, 37810124, 37810125], far=5.0, rail=1),
    east=dict(ways=[37810121, 37810123, 37810122], far=5.0, rail=1),
)
YH = {"yh_e": [1587462717, 1587050345], "yh_w": [1427414970]}
RAIL = []
BASE = dict(gsw="CONCD", lanes=0, rail=1, clr=5.4, lamps=0.0)
DECKS = [
    # two tracks wide, with one track left on the east side of the deck
    dict(BASE, ab="79069-2", name="W", chain="west", way=37810124, a0=4.4, spans=(13.5, 18.1, 18.1, 13.6), wd=11.9, t=(-4.2, 7.7), n=6, cols=[-2.2, 1.75, 5.7], cap_mid=True, r=0.5, dmax=1.4),
    # the 15.3 m span is the south one: that puts a pier on Yellowhead's median
    dict(BASE, ab="79069-1", name="E", chain="east", way=37810123, a0=3.6, spans=(15.3, 21.7, 21.7, 22.6), wd=6.9, t=(-4.4, 2.5), n=4, cols=[-0.95], r=0.9, dmax=1.6),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
