"""Y65 Yellowhead / 184 Street: Alberta 85130-1, 184 Street over Yellowhead Trail (2004).

Sourced (docs/edmonton-bridges/reference/Y65-yellowhead-184-street NOTES.md, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: two spans of 45 and 42 m, WG (welded steel girders), 27.2 m gross width, 18.8 m clear roadway, 2.5 m
    left sidewalk, rectangular pier shafts.
Assumed (flagged): one structure drawn as two road decks and a path deck side by side, girder count and depth, weathering
steel, round columns; no published clearance (5.4 m assumed).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y65", "Yellowhead / 184 Street"
DATUM = 679.00
F = "Y65-yellowhead-184-street"
LAT0, LON0 = 53.5727, -113.6393
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y65-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y65_yellowhead_184_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 11.0
DECK_REF_PCT = 30  # vehicles on the deck always read high
DSM_NEAR = 11.0  # a sign gantry stands about 15 m before the south abutment

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

CHAINS = {
    "nb": dict(
        ways=[25531566, 25531561, 472626783, 472626781, 472626784, 472626782],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(ways=[1553048483, 31680388, 31686096], far=MAIN_W, inner=True),
    "path": dict(ways=[234183148], far=2.5),
}
YH = {"yh_e": [60064980], "yh_w": [279661272]}
RAIL = []
BASE = dict(
    ab="85130-1",
    gsw="RUST",
    spans=(45.0, 42.0),
    r=0.6,
    clr=5.4,
    dmax=1.8,
    lamps=0.0,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", chain="nb", way=25531561, wd=13.3, t=(-7.0, 6.3), carriage=10.5, lanes=2, n=5, cols=[-4.4, -0.35, 3.7]),
    dict(BASE, name="SB", chain="sb", way=31680388, wd=11.4, t=(-5.0, 6.4), carriage=9.4, lanes=2, n=4, cols=[-2.8, 0.7, 4.2]),
    dict(BASE, name="PATH", chain="path", way=234183148, wd=2.5, lanes=1, n=2, cols=[0.0], inner=0),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
