"""Y81 Yellowhead / Victoria Trail: Alberta 78520-1 (B163), Victoria Trail / 118 Avenue over Yellowhead Trail (1978).

Sourced (docs/edmonton-bridges/reference/Y81-yellowhead-victoria-trail, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py); the west edge splays from 21 to 29 m off the northbound line for the ramp that
    leaves at the south end; skewed joints: 2019 aerial;
  * Alberta Structure-Export.csv: two spans of 43.9 and 37.8 m, PB (precast concrete beams), 33.9 m gross width, 5.3 m clearance.
Assumed (flagged): one structure drawn as two road decks and a path deck side by side, girder count and depth, pier columns.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y81", "Yellowhead / Victoria Trail"
DATUM = 648.0
F = "Y81-yellowhead-victoria-trail"
LAT0, LON0 = 53.5748, -113.3836
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y81-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y81_yellowhead_victoria_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 100.0
RAMP_W = 8.6
MAIN_W = 9.0
DECK_REF_PCT = 30  # vehicles on the deck always read high

APRON = 15.0  # signal masts and the bare-earth cut stand within 12 m of the abutments; the real road is level here
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = dict(
    nb=dict(
        ways=[
            1278447236,
            1278447235,
            1278447234,
            1278447238,
            27858731,
            27858732,
            928742016,
        ],
        far=MAIN_W,
        app=(100.0, 100.0),
        inner=True,
    ),
    sb=dict(
        ways=[
            22971032,
            61241724,
            459362111,
            22971045,
            1341280638,
            459362100,
            1286162820,
            459362095,
        ],
        far=MAIN_W,
        app=(100.0, 100.0),
        inner=True,
    ),
    path=dict(ways=[70921629], far=2.5),
)
YH = {"yh_e": [762300387], "yh_w": [61432302]}
RAIL = []
BASE = dict(
    ab="78520-1",
    gsw="CONCD",
    spans=(43.9, 37.8),
    r=0.5,
    clr=5.3,
    dmax=1.9,
    lamps=0.0,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", skew="road", chain="nb", way=27858731, wd=13.5, t=(-5.9, 7.6), carriage=11.4, lanes=3, n=6, cols=[-3.5, 0.85, 5.2]),
    dict(BASE, name="SB", twin="NB", chain="sb", way=22971045, wd=13.7, t=(-10.3, 3.4), t1=(-17.3, 4.6), carriage=11.8, lanes=3, n=7, cols=[-8.0, -3.45, 1.1]),
    dict(BASE, name="PATH", twin="NB", chain="path", way=70921629, wd=3.3, t=(-3.4, -0.1), carriage=2.7, lanes=1, n=2, cols=[-1.75], inner=0),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
