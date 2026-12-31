"""Y82 Yellowhead / 17 Street (Highway 16, Edmonton): the two 17 Street decks B142 and B133 and the three CN rail bridges.

Sourced (docs/edmonton-bridges/reference/Y82-yellowhead-17-street NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (decks 32830603 B142 / Alberta 76654-1, 32831931 B133 / Alberta 76653-1, 37844435 76655-1, 23426680 82181-1,
    23426674 73798-1);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, clear roadway, vertical clearance under; concrete piers.
Both 17 Street decks are closed: the City closed them on 2026-10-22, began demolishing B142 (Alberta 76654-1) in late October 2026
and takes B133 down in 2027.  William asked on 2026-12-14 to keep both in the model for now, as they stood in the 2018 LiDAR; remove
them (and the st17 chain) when the replacement decks B533 / B534 are built and their sizes known.
Assumed (flagged): pier stations (interchange._solve; the two 1950s CN bridges with 0.5 m shoulders beside the roads under them,
which were built through their existing spans), girder lines and colour (the export's RB span type is not defined; drawn as
grey steel beams), columns, ballasted rail decks (the Alberta record gives timber decks), 4.5 m track centres, 2:1 rail fill.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y82", "Yellowhead / 17 Street"
DATUM = 640.00
F = "Y82-yellowhead-17-street"
LAT0, LON0 = 53.5700, -113.3631
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y82-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y82_yellowhead_17_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 400.0
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "st17": dict(ways=[32835652, 32830603, 32830393, 32831931, 1092932398], far=12.0),
    "camrose": dict(
        ways=[23426667, 23426674, 23426681, 37844435, 1337644652], far=5.0, rail=1
    ),
    "brett": dict(ways=[23426673, 23426680, 23426679], far=5.0, rail=1),
}
# not drawn: the Yellowhead carriageways and H50's ramp 478369253, which runs under the north decks
YH = {
    "yh_e": [1287404869, 478369255, 478369256],
    "yh_w": [1340863041, 61430196],
    "h50_ramp": [478369253],
}
RAIL = []
# `t`: deck edges off the OSM line, barriers included, from the 2018 first returns (measured 2026-12-27)
DECKS = [
    dict(
        name="B142",
        skew="road",
        chain="st17",
        way=32830603,
        ab="76654-1 (B142)",
        wd=16.55,
        t=(-6.9, 9.65),
        lanes=2,
        n=6,
        gsw="DGREY",
        spans=(15.2, 30.5, 12.2),
        cols=[-3.6, 1.4, 6.4],
        cap_mid=True,
        r=0.5,
        clr=5.4,
        dmax=1.5,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="B133",
        skew="road",
        chain="st17",
        way=32831931,
        ab="76653-1 (B133)",
        wd=16.6,
        t=(-6.65, 9.95),
        lanes=2,
        n=6,
        gsw="DGREY",
        spans=(18.3, 32.0, 16.8),
        cols=[-3.4, 1.6, 6.6],
        cap_mid=True,
        r=0.5,
        clr=5.5,
        dmax=1.5,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="CN76655",
        chain="camrose",
        way=37844435,
        ab="76655-1 (B134)",
        wd=7.05,
        t=(-3.2, 3.85),
        lanes=0,
        n=4,
        gsw="BLACKST",
        rail=1,
        spans=(15.2, 27.4, 12.2),
        cols=[-1.3, 1.9],
        cap_mid=True,
        r=0.45,
        clr=5.5,
        dmax=2.3,
        lamps=0.0,
    ),
    dict(
        name="CN82181",
        chain="brett",
        way=23426680,
        ab="82181-1 (B058)",
        wd=6.25,
        t=(-3.55, 2.7),
        lanes=0,
        n=4,
        gsw="BLACKST",
        rail=1,
        spans=(12.6, 21.4, 10.4),
        cols=[-1.8, 1.0],
        cap_mid=True,
        r=0.45,
        clr=4.7,
        dmax=1.8,
        lamps=0.0,
        shoulder=0.5,
    ),
    dict(
        name="CN73798",
        skew="road",
        chain="camrose",
        way=23426674,
        ab="73798-1 (B050)",
        wd=5.85,
        t=(-2.95, 2.9),
        lanes=0,
        n=4,
        gsw="BLACKST",
        rail=1,
        spans=(9.8, 21.3, 9.8),
        cols=[-1.4, 1.4],
        cap_mid=True,
        r=0.45,
        clr=4.8,
        dmax=1.8,
        lamps=0.0,
        shoulder=0.5,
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
