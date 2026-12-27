"""S104 Mill Creek Bridge: Alberta 06617-1 (B082), 82 Avenue over Mill Creek Ravine at the west end of the freeway (1961).

Sourced (docs/edmonton-bridges/reference/S104-mill-creek-bridge, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: eight spans, 222.7 m, 21.3 m gross width, 15.8 m clear roadway;
  * 2019 aerial: joints (span order), no median, a raised footway behind a barrier on each side, lamps on both sides;
  * 2018 street photos: concrete barriers with grey steel rails.
Assumed (flagged): girder count and depth, pier shafts.  One deck, drawn as two halves that meet at the centre line.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "S104", "Mill Creek Bridge"
DATUM = 642.0
F = "S104-mill-creek-bridge"
LAT0, LON0 = 53.51803, -113.47338
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s104-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s104_mill_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 300.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 60.0
MAIN_W = 9.0

CHAINS = {
    "eb": dict(ways=[1225843006, 25403016, 931640614], far=MAIN_W, inner=True),
    "wb": dict(ways=[931640609, 75561093, 1098326828], far=MAIN_W, inner=True),
}
YH = {"paths": [25794089, 25794247, 877305072]}
RAIL = []
# the joints on the aerial, scaled to the published 222.7 m (Alberta lists only the first five of the eight spans)
SPANS = (24.9, 25.6, 31.2, 31.2, 31.2, 30.0, 24.6, 24.0)
BASE = dict(
    ab="06617-1",
    gsw="CONC",
    r=0.6,
    clr=4.5,
    dmax=1.9,
    lanes=2,
    n=4,
    lamps=60.0,
    wd=10.65,
    carriage=7.6,
    sidewalk=-1,
    sidewalk_w=2.6,
    bare=(1,),
    rail_sw=RAILSTEEL,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="EB", chain="eb", way=25403016, a0=-0.2, spans=SPANS, t=(-5.65, 5.0), t_c=1.0, cols=[-3.3, 2.6]),
    dict(BASE, name="WB", chain="wb", way=75561093, twin="EB", level_of="EB", spans=SPANS, t=(-7.25, 3.4), t_c=-0.6, cols=[-4.9, 1.0]),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
