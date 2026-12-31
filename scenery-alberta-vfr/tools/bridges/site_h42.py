"""H42 Henday / St. Albert Trail (2011): Alberta 85088-1, one structure for both carriageways and the west path over the Henday and two ramps.

Sourced (docs/edmonton-bridges/reference/H42-henday-st-albert-trail NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as three decks side by side, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H42", "Henday / St. Albert Trail"
DATUM = 679.00
F = "H42-henday-st-albert-trail"
LAT0, LON0 = 53.617, -113.6006
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h42-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h42_henday_st_albert_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 17.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "nb": dict(
        ways=[
            1383329448,
            1383329443,
            757719952,
            1383329446,
            103689991,
            1383329442,
            458684716,
            458684715,
            913951862,
            1379099739,
            1379099738,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[
            1379099733,
            913951860,
            1379235677,
            1383329440,
            103690022,
            1383329439,
            458684714,
            458684713,
            757719950,
            1383329441,
            1383329445,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(
        ways=[1530658010, 1530658009, 846415268, 1530658015, 1530658016],
        far=3.0,
        app=(60.0, 60.0),
    ),
}
YH = {"henday": [135618596, 1275485461], "ramps": [153459786, 1025356483]}
RAIL = []
BASE = dict(
    ab="85088-1",
    gsw="CONCD",
    spans=(48.0, 48.0),
    dmax=2.4,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="N", chain="nb", way=103689991, ways=[103689991, 1383329442], skew=0.066, a0=1.4, wd=21.4, t=(-14.42, 4.9), t1=(-17.04, 4.4), carriage=18.7, n=8, cols=[-12.4, -7.3, -2.2, 2.9], bare=(1,)),
    dict(BASE, name="S", chain="sb", way=103690022, ways=[103690022, 1383329439], twin="N", wd=22.5, t=(-10.46, 9.73), t1=(-13.49, 8.97), carriage=19.6, n=8, cols=[-8.5, -3.1, 2.3, 7.7], bare=(-1, 1)),
    dict(BASE, name="PATH", chain="path", way=846415268, twin="N", wd=3.6, t=(-1.8, 1.77), t1=(-1.8, 1.54), wap=3.0, carriage=3.0, n=2, cols=[-0.0], inner=0, bare=(-1,)),
]  # fmt: skip
MARKS = {
    "S": dict(dash=[4.25, 0.85, -2.94], solid=[-7.39], strips=[(9.08, 9.73, 0.18)]),
    "N": dict(
        dash=[0.31, -3.11, -6.99],
        solid=[-11.06],
        strips=[(4.38, 4.9, 0.18)],
        lamps=[(47.5, -1)],
    ),
    "PATH": dict(strips=[(-1.75, -1.28, 0.85), (-1.28, 1.2, 0.05)], lamps=[(50.5, 1)]),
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
