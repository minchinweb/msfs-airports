"""H40 Henday / Ray Gibbon Drive (2011): Alberta 85084-1, one structure for both carriageways of Ray Gibbon Drive over the Henday.

Sourced (docs/edmonton-bridges/reference/H40-henday-ray-gibbon-drive NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as two decks side by side, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H40", "Henday / Ray Gibbon Drive"
DATUM = 678.00
F = "H40-henday-ray-gibbon-drive"
LAT0, LON0 = 53.5914, -113.6462
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h40-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h40_henday_ray_gibbon_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
DECK_LIFT = APP_LIFT = 0.3  # small patches of ground showed (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "nb": dict(
        ways=[25531548, 143299632, 136251003, 458271885, 136251004],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[136251052, 136251048, 31673963, 473356300, 143299631],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {"henday": [135615563, 1275485464], "ramps": [34792256, 135663282]}
RAIL = []
BASE = dict(
    ab="85084-1",
    gsw="CONCD",
    spans=(48.0, 48.5),
    dmax=2.4,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="N", chain="nb", way=136251003, skew=-0.17, a0=6.6, wd=16.8, t=(-8.61, 6.21), t1=(-11.63, 5.12), carriage=14.2, n=6, cols=[-6.6, -1.2, 4.2], bare=(1,)),
    dict(BASE, name="S", chain="sb", way=136251048, twin="N", wd=11.5, t=(-5.27, 5.32), t1=(-6.18, 5.34), carriage=10.0, n=4, cols=[-3.3, 3.3], bare=(1,)),
]  # fmt: skip
MARKS = {
    "N": dict(
        dash=[1.63, -2.04],
        solid=[-5.89],
        strips=[(5.29, 6.21, 0.18)],
        lamps=[(56.0, -1)],
    ),
    "S": dict(
        dash=[0.82], solid=[-3.01], strips=[(4.18, 5.32, 0.18)], lamps=[(57.4, -1)]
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
