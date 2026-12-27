"""Q102 Highway 2 / Highway 37 (1984): Alberta 79464-1, one steel structure for both directions of Highway 37 over Highway 2.

Sourced (docs/edmonton-bridges/reference/Q102-highway-2-highway-37 NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * Esri World Imagery: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as two decks side by side, edge lines, weathering steel, girder count and depth, columns, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q102", "Highway 2 / Highway 37"
DATUM = 690.00
F = "Q102-highway-2-highway-37"
LAT0, LON0 = 53.7162, -113.64
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q102-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q102_highway_2_highway_37"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 9.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "eb": dict(
        ways=[185219287, 1391448053, 25517852, 25517853, 1391448054, 968668210],
        far=MAIN_W,
        inner=True,
    ),
    "wb": dict(
        ways=[185219298, 968668207, 1391448052, 185219299, 185219290, 968668209],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {"hwy2": [1024690952, 1157583657]}
RAIL = []
BASE = dict(
    ab="79464-1",
    gsw="RUST",
    spans=(38.5, 38.5),
    dmax=2.9,
    clr=5.9,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="E", chain="eb", way=25517852, skew=-0.2, a0=1.5, wd=10.4, t=(-3.94, 3.57), t1=(-3.62, 6.76), carriage=6.9, n=4, cols=[-1.9, 1.6], bare=(1,)),
    dict(BASE, name="W", chain="wb", way=185219299, twin="E", wd=10.7, t=(-3.32, 4.21), t1=(-3.72, 6.95), carriage=6.9, n=4, cols=[-1.3, 2.2], bare=(1,)),
]  # fmt: skip
MARKS = {
    "E": dict(
        yellow=[2.62], solid=[-3.28], strips=[(3.21, 3.57, 0.18)], lamps=[(39.5, -1)]
    ),
    "W": dict(
        yellow=[3.24], solid=[-2.49], strips=[(3.83, 4.21, 0.18)], lamps=[(38.7, -1)]
    ),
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
