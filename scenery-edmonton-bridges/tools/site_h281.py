"""H281 Henday / 34 Avenue (2007): Alberta 85072-1, 34 Avenue and its north walk over both Henday carriageways.

Sourced (docs/edmonton-bridges/reference/H281-henday-34-avenue NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2019 aerial: retaining walls (abutment stations), joints, lane lines, the walk.
Assumed (flagged): the longer span at the west end, girder count and depth, columns, 5.4 m clearance (none is published), lamps, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H281", "Henday / 34 Avenue"
DATUM = 727.00
F = "H281-henday-34-avenue"
LAT0, LON0 = 53.4652, -113.3441
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h281-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h281_henday_34_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 9.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {"ave34": dict(ways=[23426495, 23426497, 493007340, 23426498], far=MAIN_W)}
YH = {"henday": [1289060613, 251254660, 251254661, 251254663]}
RAIL = []
DECKS = [
    dict(name="A34", ab="85072-1", chain="ave34", way=23426497, ways=[23426497, 493007340], a0=7.1, spans=(44.908, 40.208), wd=14.2,
         t=(-4.2, 10.0), t1=(-3.7, 10.5), wap=11.0, carriage=13.6, lanes=1, n=5, cols=[-1.5, 3.0, 7.5], r=0.6, cap_mid=True, inner=0,
         bare=(), gsw="CONCD", clr=5.4, dmax=2.2, lamps=0.0),
]  # fmt: skip
MARKS = {
    "A34": dict(
        yellow=[1.5, 1.8],
        solid=[-2.8, 5.6],
        strips=[(6.8, 7.1, 0.8), (7.1, 9.4, 0.15)],
        lamps=[(24.0, 1), (76.0, 1)],
    )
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
