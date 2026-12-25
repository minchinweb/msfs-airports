"""Y83 Yellowhead at Broadmoor (Highway 16 and Broadmoor Boulevard, Edmonton, 2016): seven decks of Alberta files 76339, 76649 and
76648, the Highway 16 carriageways and the ramp chains to and from Broadmoor Boulevard.

Sourced (docs/edmonton-bridges/reference/Y83-yellowhead-broadmoor NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (decks 61014754 E / 76339-4, 61188097 W / 76339-5, 445256282 and 103485468 SE / 76339-3, 377313189 ER1 / 76649-3,
    377313182 ER2 / 76649-4, 274080406 WR / 76649-2, 361933512 and 1289752013 + 318017032 Broadmoor / 76648-7);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type (WG steel, NU concrete), clear roadway, vertical clearance under.
Assumed (flagged): pier stations (interchange._solve), the split of the shared SE and Broadmoor decks between their OSM lines, girder
and column counts, ramp widths, lamps.  The west ends of the Highway 16 decks meet H50's chains; 444831505 and 32831646 are stored
twice in geometry.json (Y83 and H50 parts), so they are only roads under the decks here.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y83", "Yellowhead at Broadmoor"
DATUM = 660.00
F = "Y83-yellowhead-broadmoor"
LAT0, LON0 = 53.570, -113.328
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y83-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y83_yellowhead_broadmoor"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1600.0
MAXAPP = 400.0
KEEP_CLEAR = True  # retaining walls: no slope over the roads and tracks below
RAMP_W = 8.6
MAIN_W = 14.5

CHAINS = {
    "h16e": dict(ways=[61014754, 1289752011, 61015228], far=MAIN_W, inner=True),
    "h16w": dict(ways=[428834835, 61188097, 556776246], far=MAIN_W, inner=True),
    "se": dict(ways=[103485465, 103485468, 103485467, 376742882], far=RAMP_W),
    "se_l": dict(ways=[445256282, 445256283], far=11.0),
    "er": dict(
        ways=[
            377313186,
            377313189,
            377313185,
            377313182,
            442373897,
            1286997347,
            617217493,
        ],
        far=RAMP_W,
    ),
    "wr": dict(ways=[1280106475, 367274653, 274080406, 396254256], far=RAMP_W),
    "hn": dict(ways=[103485469], far=RAMP_W),
    "lw": dict(ways=[32830677], far=RAMP_W),
    "brs": dict(ways=[458706948, 361933512, 32832391], far=10.0, inner=True),
    "brn": dict(
        ways=[344016481, 1289752013, 318017032, 344016490], far=10.0, inner=True
    ),
}
# not drawn: the WS ramp (H50's), the Henday NE ramp, the westbound off-ramp, Highway 16 west of the decks, and the CPKC tracks
YH = {
    "ws": [32831646],
    "ahd_ne": [376090555],
    "wb_off": [32834820],
    "h16e_w": [444831505],
}
RAIL = [1308985572, 38069885, 38069884]
COLS3 = [-5.5, 0.0, 5.5]
DECKS = [
    dict(
        name="E",
        skew="road",
        chain="h16e",
        way=61014754,
        ab="76339-4 E",
        wd=17.1,
        lanes=3,
        n=6,
        gsw="RUST",
        spans=(32.0, 53.0, 39.075),
        cols=COLS3,
        r=0.6,
        clr=8.0,
        dmax=2.4,
        lamps=36.0,
    ),
    dict(
        name="W",
        skew="road",
        chain="h16w",
        way=61188097,
        ab="76339-5 W",
        wd=20.8,
        lanes=4,
        n=7,
        gsw="RUST",
        spans=(32.0, 53.0, 39.85),
        cols=[-7.5, -2.5, 2.5, 7.5],
        r=0.6,
        clr=7.87,
        dmax=2.4,
        lamps=36.0,
    ),
    dict(
        name="SE",
        skew="road",
        chain="se_l",
        way=445256282,
        ab="76339-3 SE",
        wd=10.8,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(32.0, 46.0, 37.0, 45.0),
        cols=[0.0],
        r=1.1,
        clr=7.35,
        dmax=2.2,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="SEb",
        chain="se",
        way=103485468,
        ab="76339-3 SE",
        wd=6.5,
        lanes=1,
        n=3,
        gsw="RUST",
        spans=(32.0, 46.0, 37.0, 45.0),
        cols=[0.0],
        r=0.9,
        clr=7.35,
        dmax=2.2,
        lamps=0.0,
        twin="SE",
        inner=0,
    ),
    dict(
        name="ER1",
        skew="road",
        chain="er",
        way=377313189,
        ab="76649-3 ER1",
        wd=12.4,
        lanes=1,
        n=5,
        gsw="CONCD",
        spans=(57.71, 54.31, 47.0),
        cols=[0.0],
        r=1.1,
        clr=6.24,
        dmax=2.8,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="ER2",
        chain="er",
        way=377313182,
        ab="76649-4 ER2",
        wd=12.4,
        lanes=1,
        n=5,
        gsw="CONCD",
        spans=(51.0, 51.0),
        cols=[0.0],
        r=1.1,
        clr=6.02,
        dmax=2.6,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="WR",
        skew="road",
        chain="wr",
        way=274080406,
        ab="76649-2 WR",
        wd=10.3,
        lanes=1,
        n=4,
        gsw="RUST",
        spans=(48.84,),
        cols=[],
        r=1.0,
        clr=5.89,
        dmax=2.3,
        lamps=0.0,
        inner=0,
    ),
    dict(
        name="BRS",
        chain="brs",
        way=361933512,
        ab="76648-7",
        wd=10.5,
        lanes=2,
        n=5,
        gsw="CONCD",
        spans=(44.85, 37.3, 36.85),
        cols=[-3.0, 3.0],
        r=0.55,
        clr=6.15,
        dmax=2.2,
        lamps=36.0,
    ),
    dict(
        name="BRN",
        chain="brn",
        way=1289752013,
        ways=[1289752013, 318017032],
        ab="76648-7",
        wd=13.5,
        lanes=3,
        n=6,
        gsw="CONCD",
        spans=(44.85, 37.3, 36.85),
        cols=[-4.0, 0.0, 4.0],
        r=0.55,
        clr=6.15,
        dmax=2.2,
        lamps=36.0,
        twin="BRS",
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
