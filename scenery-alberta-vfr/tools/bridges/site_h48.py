"""H48 Henday / 153 Avenue (2016): Alberta 85101-1, one structure for both carriageways and the south path over the Henday and two ramps.

Sourced (docs/edmonton-bridges/reference/H48-henday-153-avenue NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2019 aerial: retaining walls and joints (abutment stations, skew), lane lines, raised median, path.
Assumed (flagged): the structure drawn as three decks side by side, the longer span at the west end, girder count and depth, columns,
4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H48", "Henday / 153 Avenue"
DATUM = 645.00
F = "H48-henday-153-avenue"
LAT0, LON0 = 53.6172, -113.3593
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h48-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h48_henday_153_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 10.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "eb": dict(ways=[368633860, 82659882, 82659919, 288107485], far=MAIN_W, inner=True),
    "wb": dict(
        ways=[368633857, 368633859, 458510895, 458510891, 82659907],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[1493317920, 587961507, 1495984539], far=3.0),
}
YH = {
    "henday": [103484791, 309352149],
    "ramps": [82659883, 82659894, 82659906, 82659910],
}
RAIL = []
BASE = dict(
    ab="85101-1",
    gsw="CONCD",
    spans=(52.0, 47.5),
    r=0.6,
    cap_mid=True,
    lanes=1,
    dmax=2.5,
    lamps=0.0,
    clr=5.7,
)
DECKS = [
    dict(BASE, name="EB", chain="eb", way=82659882, skew=-0.384, a0=11.0, wd=14.7, t=(-6.9, 7.8), carriage=14.1, n=5, cols=[-4.4, 0.4, 5.2],
         bare=(1, -1)),
    dict(BASE, name="WB", chain="wb", way=368633859, twin="EB", wd=15.3, t=(-7.4, 7.9), carriage=14.7, n=6, cols=[-4.9, 0.3, 5.5], bare=(1,)),
    dict(BASE, name="PATH", chain="path", way=587961507, twin="EB", wd=5.1, t=(-2.6, 2.5), carriage=4.5, n=2, cols=[0.0], inner=0, bare=(1,)),
]  # fmt: skip
MARKS = {
    "EB": dict(
        dash=[2.9, -1.1], solid=[-5.0], strips=[(7.2, 7.8, 0.18), (-6.9, -6.5, 0.85)]
    ),
    "WB": dict(dash=[3.0, -1.3], solid=[-5.2], strips=[(7.3, 7.9, 0.18)]),
    "PATH": dict(strips=[(-1.9, 2.5, 0.05)]),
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
