"""D115 Highway 28 / Highway 28A (1974): Alberta 76625-1, the Highway 28 flyover over Highway 28A at the trumpet north of Gibbons.

Sourced (docs/edmonton-bridges/reference/D115-highway-28-28a NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways (62239242 northbound, 62323520 southbound: two lanes on one deck);
  * heights, deck edges and the ends of the structure: NRCan's 1 m LiDAR mosaic (the 2018 Edmonton flight stops short of Gibbons);
  * Alberta Structure-Export.csv and the 2012 inspection: four VF spans of 12.2, 38.1, 38.1 and 15.2 m, 47 degree skew, gross width 15.2 m,
    clear roadway 13.4 m, 36 girders (nine lines), five columns per pier, measured clearance 5.44 m, galvanized tube rail.
Derived: girder depth 1.3 m, from the LiDAR deck level over Highway 28A less the measured clearance.
Assumed (flagged): the one deck drawn as two halves that meet between the lanes (each road then leaves the deck on its own line), the 12.2 m
span at the south-west end (it puts a pier in the Highway 28A median), column size, lane lines, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "D115", "Highway 28 / Highway 28A"
DATUM = 650.00
F = "D115-highway-28-28a"
LAT0, LON0 = 53.8443, -113.3220
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/d115-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_d115_highway_28_28a"
VIEWS = [("a", 205.0, 35.0), ("b", 100.0, 15.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 600.0
APP_UNDER = 2.5  # the sim's ground is lower than the LiDAR's: an approach ended above the road (2026-12-29)
MAXAPP = 300.0
RAMP_W = 7.6
MAIN_W = 14.5
DECK_REF_PCT = 30  # vehicles on the deck always read high
APRON = 20.0  # bare earth beside the abutments dips below the road: run straight to the deck from 20 m out
APPROACH_T = True  # the approaches meet the deck halves, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over Highway 28A under the skewed ends

CHAINS = {
    "nb": dict(ways=[977436293, 62239242, 109936551], far=RAMP_W, app=(270.0, 270.0)),
    "sb": dict(ways=[109936547, 62323520, 62323484], far=RAMP_W, app=(270.0, 270.0)),
}
YH = {"h28a_s": [62323401], "h28a_n": [62323805]}
RAIL = []
BASE = dict(ab="76625-1", gsw="CONCD", spans=(12.2, 38.1, 38.1, 15.2), wd=7.6, carriage=7.0, lanes=1, r=0.5, clr=5.44, dmax=1.3, lamps=0.0, inner=0,
            cap_mid=True, bare=(1,))  # fmt: skip
DECKS = [
    dict(BASE, name="NB", chain="nb", way=62239242, skew=1.072, a0=-2.6, t=(-5.0, 2.6), n=5, cols=[-3.6, -0.5, 2.3]),
    dict(BASE, name="SB", twin="NB", chain="sb", way=62323520, t=(-3.45, 4.15), t1=(-1.65, 5.95), n=4, cols=[-1.1, 2.0]),
]  # fmt: skip
MARKS = {"NB": dict(yellow=[2.35], solid=[-3.6]), "SB": dict(solid=[-1.2])}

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
