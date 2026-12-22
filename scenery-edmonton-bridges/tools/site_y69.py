"""Y69 Yellowhead / St. Albert Trail: Alberta 79068-1, St. Albert Trail over Yellowhead Trail (1982), and 79068-2, the path bridge on
its west side (2010).

Sourced (docs/edmonton-bridges/reference/Y69-yellowhead-st-albert-trail NOTES.md, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py): decks at about 676.1 m, Yellowhead Trail at about 669.3 m, one road deck
    about 32 m wide with a raised median, the path deck right beside it;
  * Alberta Structure-Export.csv: two spans of 23 m each (RM, precast concrete), skew -24 deg, 5.4 m clearance.
Assumed (flagged): the road deck drawn as two halves that meet in the median, each with its pier between the mapped Yellowhead
carriageways; joints and pier parallel to Yellowhead (the published skew; checked on the 2019 aerial), girder count and depth, pier columns, lamps.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y69", "Yellowhead / St. Albert Trail"
DATUM = 666.00
F = "Y69-yellowhead-st-albert-trail"
LAT0, LON0 = 53.5811, -113.5570
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y69-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y69_yellowhead_st_albert_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 14.5
DECK_REF_PCT = 30

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

CHAINS = {
    "nb": dict(
        ways=[472589243, 22916211, 472906427, 22916210, 1276415925, 52431035, 1278054549],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[127496982, 472589246, 127496980, 127496977, 472589242, 368643274],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[765809798], far=4.0),
}  # fmt: skip
YH = {"yh_e": [61433967, 61339638], "yh_w": [61434018, 279661281]}
RAIL = []
BASE = dict(
    ab="79068-1",
    gsw="CONCD",
    spans=(23.0, 23.0),
    r=0.45,
    clr=5.4,
    dmax=0.8,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", skew="road", chain="nb", way=22916210, wd=17.1, t=(-8.9, 8.2), carriage=14.5, lanes=4, n=8, cols=[-5.5, 0.0, 5.5], lamps=0.0),
    dict(BASE, name="SB", twin="NB", chain="sb", way=127496980, wd=15.8, t=(-4.4, 11.4), carriage=13.5, lanes=4, n=7, cols=[-2.0, 3.4, 8.8], lamps=0.0),
    dict(BASE, ab="79068-2", name="PATH", twin="NB", chain="path", way=765809798, wd=4.0, lanes=1, n=3, cols=[0.0], lamps=0.0, inner=0),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
