"""H49 Henday / Aurum Road (130 Avenue, 2016): Alberta 85102-1, one structure for both carriageways and the south path over the Henday.

Sourced (docs/edmonton-bridges/reference/H49-henday-aurum-road NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2019 aerial: retaining walls and joints (abutment stations, skew), lane lines, raised median, path barrier, lamps.
Assumed (flagged): the structure drawn as three decks side by side, the longer span at the west end (a lamp stands over that pier),
girder count and depth, columns, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H49", "Henday / Aurum Road"
DATUM = 640.00
F = "H49-henday-aurum-road"
LAT0, LON0 = 53.5872, -113.3453
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h49-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h49_henday_aurum_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 10.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "wb": dict(
        ways=[
            369929844,
            103485492,
            459312884,
            459312885,
            459312887,
            459312886,
            103485488,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "eb": dict(
        ways=[1512667573, 103485493, 1264091402, 103485490], far=MAIN_W, inner=True
    ),
    "path": dict(ways=[681033324, 681033323, 681033322], far=3.0, app=(60.0, 250.0)),
}
YH = {
    "henday": [103484794, 375939123],
    "ramps": [1502109915, 377818194, 377818192, 1287001244],
}
RAIL = []
BASE = dict(
    ab="85102-1",
    gsw="CONCD",
    spans=(44.0, 50.0),
    r=0.6,
    cap_mid=True,
    lanes=1,
    dmax=2.4,
    lamps=0.0,
    clr=5.6,
)
DECKS = [
    dict(BASE, name="WB", chain="wb", way=103485492, skew=-0.384, a0=3.3, wd=15.5, t=(-7.9, 7.6), carriage=14.9, n=6, cols=[-5.4, -0.2, 5.0],
         bare=(1,)),
    dict(BASE, name="EB", chain="eb", way=103485493, twin="WB", wd=10.6, t=(-4.2, 6.4), carriage=10.0, n=4, cols=[-1.9, 4.1], bare=(1, -1)),
    dict(BASE, name="PATH", chain="path", way=681033323, twin="WB", wd=7.1, t=(-4.2, 2.9), wap=3.5, carriage=6.5, n=3, cols=[-0.6], inner=0,
         bare=(-1,)),
]  # fmt: skip
MARKS = {
    "WB": dict(
        dash=[2.5, -1.4], solid=[-5.9], strips=[(6.8, 7.6, 0.18)], lamps=[(50.3, -1)]
    ),
    "EB": dict(dash=[1.7], strips=[(5.5, 6.4, 0.18), (-4.2, -3.8, 0.85)]),
    "PATH": dict(strips=[(-0.3, 0.1, 0.85), (0.1, 2.2, 0.05)]),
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
