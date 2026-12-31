"""C120 106 Avenue grade separation (1968, City B111): 106 Avenue over Wayne Gretzky Drive / Capilano Drive, south of R312.

Sourced (docs/edmonton-bridges/reference/C120-106-avenue NOTES.md, geometry.json "alberta_structures"): plan, OSM ways (eastbound
22916478 + 934518280, westbound 136459213); heights, 2018 LiDAR (interchange.py); Alberta Structure-Export.csv 76765-1: three PB
(precast post-tensioned box) spans 19.8, 48.8, 13.7 m, gross deck 22.9 m, clear roadway 18.9 m, skew -21 deg; rows of rectangular
columns (Mapillary 2018 frames).  One deck drawn as two 11.45 m halves that meet midway between the two OSM lines (11 m apart).
Assumed (flagged): girder depth (span / 20, capped at 2.2 m), column count and size, the 5.3 m clearance (an OSM maxheight tag on
the roads under, a mapper tag), the median parapet where the halves meet, no lamps, the south sidewalk not drawn apart.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "C120", "106 Avenue over Capilano Drive"
DATUM = 637.00
F = "C120-106-avenue"
LAT0, LON0 = 53.5493, -113.4387
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/c120-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_c120_106_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 400.0
MAXAPP = 150.0
RAMP_W = 7.0
MAIN_W = 7.0

CHAINS = {
    "eb": dict(
        ways=[934518279, 934518271, 136459225, 22916478, 934518280, 22916479],
        far=MAIN_W,
        inner=True,
    ),
    "wb": dict(
        ways=[
            136459220,
            472519301,
            472519303,
            136459213,
            472519302,
            136459217,
            934518275,
            472519304,
        ],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {"gretzky_sb": [22916481], "gretzky_nb": [297774806]}
RAIL = []
SPANS = (19.8, 48.8, 13.7)
DECKS = [
    dict(
        name="EB",
        skew="road",
        chain="eb",
        way=22916478,
        ways=[22916478, 934518280],
        ab="76765-1",
        wd=11.45,
        t=(-5.9, 5.55),
        carriage=7.0,
        lanes=2,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-3.0, 3.0],
        r=0.5,
        clr=5.3,
        dmax=2.2,
        lamps=0.0,
    ),
    dict(
        name="WB",
        chain="wb",
        way=136459213,
        ab="76765-1",
        wd=11.45,
        t=(-5.9, 5.55),
        carriage=7.0,
        lanes=2,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-3.0, 3.0],
        r=0.5,
        clr=5.3,
        dmax=2.2,
        lamps=0.0,
        twin="EB",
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
