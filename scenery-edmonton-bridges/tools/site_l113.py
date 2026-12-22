"""L113 Highway 14 / Highway 21 (1972): Alberta 77126-1, Highway 21 over Highway 14 (Poundmaker Trail) and two loop ramps.

Sourced (docs/edmonton-bridges/reference/L113-highway-14-highway-21 NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (northbound 32834350, southbound 32834764, one man_made=bridge outline);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv and the 2013 inspection form: two FC (precast prestressed concrete girder) spans of 36.6 m,
    gross deck 23.5 m, clear roadway 20.1 m, four lanes, measured clearance 5.42 m, a solid concrete pier (PIER-SOLID), galvanized
    tube rail on posts, no sidewalk; the Strathcona County 2026 work list names a centre concrete median.
  * one deck, not two: the 2018 first returns show one 24 m deck, centred 0.8 m east of the midpoint of the two OSM lines (which
    are 9.2 m apart).  It is drawn as two halves that meet there (`t`), 11.75 m each.
Derived: girder depth 1.1 m (slab 0.3 m, 1.52 m in all), from the 2018 LiDAR deck top over Highway 14 (7.08 m EB, 7.12 m WB above
the road) less the measured minimum clearances (5.58 m EB, 5.48 m WB); FC depth is not published.
Assumed (flagged): 7 girders per half drawn for Alberta's 28 (adjacent FC girders would overlap at this scale), the 1.0 m median
barrier (two 0.5 m parapets), the wall pier's size and flare (from the Mapillary frames, not scaled), approaches 9.0 m per
direction (export approach roadway width), widening to the deck halves over the last 60 m, pier station
(interchange._solve; it lands at the structure centre on the 2018 first returns, n -2.5 m), no lamps on the deck.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "L113", "Highway 14 / Highway 21"
DATUM = 740.00
F = "L113-highway-14-highway-21"
LAT0, LON0 = 53.4468, -113.2461
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/l113-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_l113_highway_14_highway_21"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 400.0
RAMP_W = 9.0
MAIN_W = 9.0
DSM_NEAR = 15.0  # bare earth meets road level about 11 m behind each abutment; at 25 m the first returns caught traffic

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

CHAINS = {
    "nb": dict(
        ways=[
            32834776,
            1383376014,
            1383376016,
            32834350,
            32830951,
            1383376015,
            981826359,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[
            174954423,
            1383376017,
            1383376013,
            1383376012,
            32834764,
            42779507,
            1383376018,
            981826360,
        ],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {
    "h14e": [1042480237],
    "h14w": [1042480239],
    "ramp_sb_14e": [32832610],
    "ramp_nb_14w": [32834326],
}
RAIL = []
SPANS = (36.6, 36.6)
WALL = (
    0.6,
    1.3,
    2.4,
)  # solid pier: half thickness 0.6 m at the base, 1.3 m under the girders, flaring over the top 2.4 m
DECKS = [
    dict(
        name="NB",
        chain="nb",
        way=32834350,
        ab="77126-1",
        wd=11.75,
        t=(-8.32, 3.43),
        carriage=10.05,
        lanes=2,
        n=7,
        gsw="CONCD",
        spans=SPANS,
        cols=[-6.0, -2.0, 2.0],
        r=0.6,
        clr=5.42,
        dmax=1.1,
        lamps=0.0,
        wall=WALL,
    ),
    dict(
        name="SB",
        chain="sb",
        way=32834764,
        ab="77126-1",
        wd=11.75,
        t=(-5.98, 5.77),
        carriage=10.05,
        lanes=2,
        n=7,
        gsw="CONCD",
        spans=SPANS,
        cols=[-4.0, 0.0, 4.0],
        r=0.6,
        clr=5.42,
        dmax=1.1,
        lamps=0.0,
        wall=WALL,
        twin="NB",
    ),
]

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
