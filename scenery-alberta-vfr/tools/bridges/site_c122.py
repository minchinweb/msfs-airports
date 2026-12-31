"""C122 112 Avenue / Capilano grade separation (1972, City B139): 112 Avenue over Wayne Gretzky Drive, north of C121.

Sourced (docs/edmonton-bridges/reference/C122-112-avenue NOTES.md, geometry.json "alberta_structures"): plan, OSM ways (eastbound
22916485, westbound 46480658, 14 m apart); heights, 2018 LiDAR (interchange.py); Alberta Structure-Export.csv 02428-1: three FC
spans 13.4, 33.5, 13.4 m, gross deck 33.2 m, clear roadway 25.6 m, skew 16 deg; FC girders are 1.04 to 1.27 m deep (Alberta Bridge
Load Evaluation Manual, 2016), so the depth is capped at 1.27 m; rows of square columns under a cap, a concrete parapet with a
blue rail (Mapillary 2018).  One deck drawn as two halves that meet midway between the OSM lines.
Assumed (flagged): the halves' widths (16.6 m each), carriageway widths, column count and positions, the 4.8 m clearance (OSM
maxheight on the southbound road under, a mapper tag), no lamps; the EB pier line is nudged 3 m west (`shift`) so the projected WB piers clear the road under.  The 2026-27 rehabilitation (new rails, north path) is not drawn.
"""

import sys

from bridgelib import BLUEWALK, ROOT
import interchange

CODE, TITLE = "C122", "112 Avenue over Capilano Drive"
DATUM = 645.00
F = "C122-112-avenue"
LAT0, LON0 = 53.5629, -113.4465
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/c122-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_c122_112_avenue"
RAIL_SW = BLUEWALK  # Mapillary 2018
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 400.0
MAXAPP = 150.0
RAMP_W = 10.0
MAIN_W = 10.0

CHAINS = {
    "eb": dict(
        ways=[
            201333202,
            472614764,
            46480573,
            472614761,
            22916485,
            22916484,
            472614765,
            1275486733,
            261605011,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "wb": dict(
        ways=[
            31881219,
            1275509718,
            472614762,
            261605009,
            46480658,
            472614763,
            46480655,
            1423954105,
            472614766,
        ],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {"gretzky_sb": [46480633], "gretzky_nb": [1225842969]}
RAIL = []
SPANS = (13.4, 33.5, 13.4)
DECKS = [
    dict(
        name="EB",
        skew="road",
        chain="eb",
        way=22916485,
        ab="02428-1",
        wd=16.6,
        t=(-9.6, 7.0),
        carriage=10.0,
        lanes=3,
        n=8,
        gsw="CONCD",
        spans=SPANS,
        cols=[-5.5, -2.0, 2.0, 5.5],
        r=0.45,
        clr=4.8,
        dmax=1.27,
        lamps=0.0,
        shift=-3.0,
    ),
    dict(
        name="WB",
        chain="wb",
        way=46480658,
        ab="02428-1",
        wd=16.6,
        t=(-9.6, 7.0),
        carriage=11.1,
        lanes=3,
        n=8,
        gsw="CONCD",
        spans=SPANS,
        cols=[-5.5, -2.0, 2.0, 5.5],
        r=0.45,
        clr=4.8,
        dmax=1.27,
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
