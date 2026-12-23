"""Y79 Yellowhead / 50 Street, the L. Leclerc Bridge: Alberta 82247-1 (B273), 50 Street over Yellowhead Trail (1996).

Sourced (docs/edmonton-bridges/reference/Y79-yellowhead-50-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py); ends and median: 2019 aerial;
  * Alberta Structure-Export.csv: two spans of 32.5 and 29 m, PB (precast concrete beams), 30.4 m gross width, 25.4 m clear roadway,
    5.4 m clearance.
Assumed (flagged): one structure drawn as two road decks and a path deck side by side, girder count and depth, pier columns.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y79", "Yellowhead / 50 Street"
DATUM = 655.0
F = "Y79-yellowhead-50-street"
LAT0, LON0 = 53.5824, -113.4183
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y79-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y79_yellowhead_50_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 60.0  # 50 Street drops to the CN underpass just north
RAMP_W = 8.6
MAIN_W = 11.0
DECK_REF_PCT = 30  # vehicles on the deck always read high

APRON = 15.0  # signal masts and the bare-earth cut stand within 12 m of the abutments; the real road is level here
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = dict(
    nb=dict(
        ways=[28585455, 459355468, 28585770, 28585766, 459355466, 459355471, 459355469],
        far=MAIN_W,
        app=(60.0, 60.0),
        inner=True,
    ),
    sb=dict(
        ways=[459355477, 459355472, 459355476, 22916149, 22916150, 459355473],
        far=MAIN_W,
        app=(60.0, 60.0),
        inner=True,
    ),
    path=dict(ways=[842919241], far=2.5),
)
YH = {"yh_e": [61599358], "yh_w": [61433362]}
RAIL = []
BASE = dict(
    ab="82247-1",
    gsw="CONCD",
    spans=(32.5, 29.0),
    r=0.5,
    clr=5.4,
    dmax=1.6,
    lamps=0.0,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", skew=0.0, a0=0.0, chain="nb", way=28585766, wd=13.0, t=(-6.4, 6.6), carriage=11.4, lanes=3, n=6, cols=[-4.0, 0.1, 4.2]),
    dict(BASE, name="SB", twin="NB", chain="sb", way=22916149, wd=13.9, t=(-4.45, 9.45), carriage=11.4, lanes=3, n=6, cols=[-2.0, 2.5, 7.0]),
    dict(BASE, name="PATH", twin="NB", chain="path", way=842919241, wd=3.5, t=(-3.2, 0.3), carriage=2.9, lanes=1, n=2, cols=[-1.45], inner=0),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
