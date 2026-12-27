"""S107 17 Street over Sherwood Park Freeway: Alberta 76092-2 and -4 (2016), the southbound deck with a separate path.

Sourced (docs/edmonton-bridges/reference/S107-17-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; heights, deck edges and the abutment walls: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: two spans of 34.6 and 39 m, NU (precast concrete girders), 15 degree skew, 14.8 m clear roadway,
    5.7 and 6.0 m clearance;
  * 2019 aerial: the path behind its own barrier on the southbound deck, lane lines;
  * 2018 street photos: three-column bents in the median, concrete barriers with steel rails.
Assumed (flagged): girder count and depth, column size.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "S107", "Sherwood Park Freeway / 17 Street"
DATUM = 690.0
F = "S107-17-street"
LAT0, LON0 = 53.51715, -113.36913
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s107-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s107_17_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 420.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 170.0
MAIN_W = 13.0

CHAINS = {
    "nb": dict(ways=[458058480, 32834856, 458058488, 458058487, 32834549], far=MAIN_W, inner=True),
    "sb": dict(ways=[343497855, 458058482, 458058485, 370045038, 32835642, 458058486, 456965568], far=MAIN_W, inner=True),
    "path": dict(ways=[1557503574, 1557503577, 1557503576, 839952767, 1557503578], far=3.0),
}  # fmt: skip
YH = {"eb": [505134056, 174532093], "wb": [995106407, 505630335]}
RAIL = []
BASE = dict(
    gsw="CONC",
    spans=(34.6, 39.0),
    r=0.6,
    dmax=2.0,
    lamps=0.0,
    rail_sw=RAILSTEEL,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", ab="76092-2 N", chain="nb", way=32834856, a0=9.4, skew=0.27, wd=15.6, t=(-6.3, 9.3), carriage=14.0, lanes=3, n=7,
         cols=[-3.9, 1.5, 6.9], clr=5.7),
    dict(BASE, name="SB", ab="76092-4 S", chain="sb", way=370045038, twin="NB", skew=0.27, wd=15.6, t=(-6.3, 9.3), carriage=14.0, lanes=3,
         n=7, cols=[-3.9, 1.5, 6.9], clr=6.0),
    dict(BASE, name="PATH", ab="76092-4 S", chain="path", way=839952767, twin="NB", skew=0.27, level_of="SB", wd=4.05, t=(-1.5, 2.55),
         carriage=3.2, lanes=1, n=2, cols=[0.5], clr=6.0, bare=(1,)),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
