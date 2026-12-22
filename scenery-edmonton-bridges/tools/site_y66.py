"""Y66 Yellowhead / 178 Street: Alberta 78728-1 and -2, Yellowhead Trail over the CN tracks (1981).

Sourced (docs/edmonton-bridges/reference/Y66-yellowhead-178-street NOTES.md, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py): both decks are wider than the 1981 gross width;
  * Alberta Structure-Export.csv: two bridges of three spans, 41.5, 52 and 41.5 m, WG (welded steel girders), skew -60 deg, 14.5 m
    gross width, 7.2 m clearance.
Joints and piers parallel to the tracks (the published skew; checked on the 2019 aerial).
Assumed (flagged): girder count and depth, weathering steel, pier columns.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y66", "Yellowhead / 178 Street"
DATUM = 678.00
F = "Y66-yellowhead-178-street"
LAT0, LON0 = 53.5719, -113.6312
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y66-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y66_yellowhead_178_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 14.5
DECK_REF_PCT = 30  # vehicles on the deck always read high

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

CHAINS = {
    "eb": dict(ways=[60064980, 23226555, 23226554], far=MAIN_W, inner=True),
    "wb": dict(ways=[61513652, 61513664, 61431875], far=MAIN_W, inner=True),
}
YH = {}
RAIL = [37681998, 37805639, 371454900, 407690457, 1332871825, 1337644649, 1337644650]
BASE = dict(
    skew="road",
    gsw="RUST",
    spans=(41.5, 52.0, 41.5),
    r=0.7,
    clr=7.2,
    dmax=2.3,
    lamps=0.0,
    cap_mid=True,
)
DECKS = [
    dict(BASE, ab="78728-1", name="EB", chain="eb", way=23226555, wd=24.0, t=(-13.5, 10.5), carriage=21.5, lanes=4, n=8, cols=[-10.0, -4.5, 1.5, 7.0]),
    dict(BASE, ab="78728-2", name="WB", chain="wb", way=61513664, wd=21.0, t=(-14.3, 6.7), carriage=18.5, lanes=4, n=7, cols=[-10.6, -3.8, 3.0]),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
