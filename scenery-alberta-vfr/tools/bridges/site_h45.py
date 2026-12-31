"""H45 Henday / 97 Street (2011): Alberta 85093-1 (both 97 Street carriageways) and 85093-2 (the SE ramp) over the Henday and two ramps.

Sourced (docs/edmonton-bridges/reference/H45-henday-97-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the 97 Street structure drawn as two decks side by side, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H45", "Henday / 97 Street"
DATUM = 683.00
F = "H45-henday-97-street"
LAT0, LON0 = 53.6469, -113.4914
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h45-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h45_henday_97_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "sb": dict(
        ways=[62233099, 62321081, 62321142, 103690008, 474333601, 103690020],
        far=MAIN_W,
        inner=True,
    ),
    "nb": dict(
        ways=[62319521, 1456799537, 103690023, 103690017, 62321189, 62321270],
        far=MAIN_W,
        inner=True,
    ),
    "se": dict(
        ways=[496898718, 34774554, 103690021, 103689995], far=RAMP_W, app=(250.0, 120.0)
    ),
}
YH = {"henday": [1281085891, 1289376116], "ramps": [34774548]}
RAIL = []
BASE = dict(gsw="CONCD", dmax=2.4, clr=5.4, r=0.6, cap_mid=True, lanes=1, lamps=0.0)
DECKS = [
    dict(BASE, name="S", ab="85093-1", chain="sb", way=103690008, skew=0.0, a0=8.3, spans=(46.862, 47.062), wd=12.3, t=(-6.02, 5.9), t1=(-6.46, 5.8), carriage=11.3, n=5, cols=[-4.0, 3.9], bare=(1,)),
    dict(BASE, name="N", ab="85093-1", chain="nb", way=103690023, twin="S", spans=(46.862, 47.062), wd=15.5, t=(-11.04, 4.45), t1=(-10.92, 4.22), carriage=14.9, n=6, cols=[-9.0, -3.3, 2.4], bare=(1,)),
    dict(BASE, name="SE", ab="85093-2 SE", chain="se", way=103690021, skew=0.0, a0=7.5, spans=(45.4, 46.8), wd=9.5, t=(-5.15, 4.07), t1=(-5.2, 4.27), carriage=8.6, n=4, cols=[-3.2, 2.1], bare=()),
]  # fmt: skip
MARKS = {
    "N": dict(
        yellow=[2.98],
        dash=[-0.76, -4.6],
        solid=[-8.34],
        strips=[(3.29, 4.45, 0.18)],
        lamps=[(95.2, -1), (53.2, -1), (10.7, -1)],
    ),
    "S": dict(
        yellow=[4.47],
        dash=[1.02],
        solid=[-2.73],
        strips=[(4.77, 5.9, 0.18)],
        lamps=[(13.0, -1), (55.0, -1), (97.5, -1)],
    ),
    "SE": dict(yellow=[2.62], solid=[-2.21], lamps=[(52.7, -1)]),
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
