"""Y87 Highway 16 / Highway 824 (1967): Alberta 76159-1, Range Road 222 over the Yellowhead Highway north of Ardrossan.

Sourced (docs/edmonton-bridges/reference/Y87-yellowhead-highway-824 NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways; heights, deck edges and the ends of the structure: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv and the 2012 inspection: three FC spans of 29, 16.2 and 29 m, gross width 11.6 m, clear roadway 10.4 m,
    seven girders, four pier legs, measured clearance 5.36 m, New Jersey curbs under a galvanized tube rail;
  * Mapillary 4179190682101809: the pier legs stand in the median and lean towards each other at the foot.
Derived: girder depth 1.0 m, from the LiDAR deck level over Highway 16 less the measured clearance.
Assumed (flagged): the lean of the legs (0.4 m per metre, read off that one frame), their size, that the legs meet the girders at the
published span lengths, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y87", "Highway 16 / Highway 824"
DATUM = 697.00
F = "Y87-yellowhead-highway-824"
LAT0, LON0 = 53.5700, -113.1479
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y87-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y87_yellowhead_highway_824"
VIEWS = [("a", 250.0, 12.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 400.0
MAXAPP = 300.0
RAMP_W = 10.4
MAIN_W = 10.4
DECK_REF_PCT = 30  # vehicles on the deck always read high
APRON = 20.0  # bare earth beside the abutments dips below the road: run straight to the deck from 20 m out
APPROACH_T = True  # the approaches meet the deck, off-centre on its OSM line

CHAINS = {
    "rr222": dict(ways=[1436791236, 479682434, 479682430, 174533686, 174533719, 479682709, 479682708, 32830030], far=MAIN_W),
}  # fmt: skip
YH = {"h16w": [61132520], "h16e": [1354348619]}
RAIL = []
DECKS = [
    dict(name="RR222", ab="76159-1", chain="rr222", way=174533686, a0=6.2, spans=(29.0, 16.2, 29.0), wd=11.6, t=(-6.55, 5.05), carriage=11.0,
         lanes=1, n=7, gsw="CONCD", cols=[-3.0, 1.5], r=0.5, legs=-0.4, clr=5.36, dmax=1.0, lamps=0.0, inner=0, bare=()),
]  # fmt: skip
MARKS = {"RR222": dict(yellow=[-0.9, -0.6], solid=[2.95, -4.45])}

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
