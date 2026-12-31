"""Y69 CN over Yellowhead at 164 Street: Alberta 79067-1 (B167), the single-track Silton Industrial Lead (1979).

Sourced (docs/edmonton-bridges/reference/Y69-yellowhead-cn-164-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json (the track curves across the bridge);
  * heights and deck edges: 2018 LiDAR (interchange.py); ends and the median pier: 2019 aerial;
  * Alberta Structure-Export.csv: four spans of 14.7, 25.6, 29.9 and 18.1 m, CC, 6.2 m gross width.
Assumed (flagged): concrete girders and their depth, single hammerhead columns, square ends, no published clearance (5.4 m assumed).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y69", "CN over Yellowhead at 164 Street"
DATUM = 673.0
F = "Y69-yellowhead-cn-164-street"
LAT0, LON0 = 53.576, -113.6044
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y69-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y69_yellowhead_cn_164_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 120.0
RAMP_W = 8.6
MAIN_W = 5.0

APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = dict(cn=dict(ways=[918413633, 37684094, 37684093], far=5.0, rail=1))
YH = {"yh_e": [61599226], "yh_w": [937503511]}
RAIL = []
BASE = dict(
    ab="79067-1", gsw="CONCD", lanes=0, rail=1, r=0.9, clr=5.4, dmax=1.8, lamps=0.0
)
DECKS = [
    # the 29.9 m span is the second from the south: that puts a pier on Yellowhead's median barrier
    dict(BASE, name="CN", chain="cn", way=37684094, a0=1.5, spans=(18.1, 29.9, 25.6, 14.7), wd=6.2, n=4, cols=[0.0]),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
