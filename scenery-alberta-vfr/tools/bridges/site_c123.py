"""C123 Grant Moellmann Bridge (1995, City B270 and B271): Wayne Gretzky Drive over the Capital Line LRT and the CN tracks, just
south of the Yellowhead.

Sourced (docs/edmonton-bridges/reference/C123-grant-moellmann NOTES.md, geometry.json "alberta_structures"): plan, OSM ways
(northbound 22976090, southbound 37041851); heights, 2018 LiDAR (interchange.py); Alberta Structure-Export.csv 81772-1 (N) and
81772-2 (S): one WG (welded steel girder) span of 51.4 m each, clear roadway 13.1 m, gross deck 16.6 m (N) and 18.1 m (S), skew
-48 deg, theoretical vertical clearance 7.0 m.  The two decks sit side by side; drawn so they meet midway between the OSM lines
(14 m apart), the southbound deck's extra width (the west footway) on its west side.  The name is the OSM bridge:name tag.
Assumed (flagged): girder depth (span / 20, capped at 2.4 m), girder count, girder colour (grey; WEATHERING_STEEL blank), no lamps;
joints parallel to the tracks (the published 48 deg skew; checked on the 2019 aerial).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "C123", "Grant Moellmann Bridge"
DATUM = 657.00
F = "C123-grant-moellmann"
LAT0, LON0 = 53.5754, -113.4530
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/c123-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_c123_grant_moellmann"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 200.0
KEEP_CLEAR = (
    True  # retaining walls hold the slopes off the LRT and CN tracks (2019 aerial)
)
RAMP_W = 11.1
MAIN_W = 11.1

CHAINS = {
    "nb": dict(ways=[1104489858, 22976090, 61235459], far=MAIN_W, inner=True),
    "sb": dict(ways=[112517206, 37041851, 470933317], far=MAIN_W, inner=True),
}
YH = {"lrt_path": [265955560]}
RAIL = [22976101, 424294533, 37833415]
DECKS = [
    dict(
        name="NB",
        skew="road",
        chain="nb",
        way=22976090,
        ab="81772-1",
        wd=16.6,
        t=(-9.65, 6.95),
        carriage=11.1,
        lanes=3,
        n=7,
        gsw="DGREY",
        spans=(51.4,),
        cols=[],
        r=0.5,
        clr=7.0,
        dmax=2.4,
        lamps=0.0,
    ),
    dict(
        name="SB",
        skew="road",
        chain="sb",
        way=37041851,
        ab="81772-2",
        wd=18.1,
        t=(-11.15, 6.95),
        carriage=11.1,
        lanes=3,
        n=7,
        gsw="DGREY",
        spans=(51.4,),
        cols=[],
        r=0.5,
        clr=7.0,
        dmax=2.4,
        lamps=0.0,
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
