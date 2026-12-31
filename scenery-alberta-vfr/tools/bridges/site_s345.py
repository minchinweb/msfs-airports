"""S345 Sherwood Park Freeway at 34 Street and the CN tracks: Alberta 76094-1 (34 Street over the freeway) and 76093-1 and -2 (the
freeway over the CN Camrose Subdivision), all 1968.

Sourced (docs/edmonton-bridges/reference/S345-34-street-cn, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: 34 Street has spans of 27.4, 16.2 and 27.4 m, FC (precast concrete girders), 14.9 m gross width and
    5.17 m measured clearance; each freeway deck has spans of 13.7, 19.2 and 16.8 m, PM (precast concrete), 13.7 m gross width;
  * 2024 inspection of 76094-1: 27 girders, so nine per span; the freeway decks have pier caps (76093-1);
  * 2019 aerial: joints and span order; 2018 street photos: 34 Street stands on raking concrete legs, wide apart at the top.
Assumed (flagged): girder depths, leg size and rake, four legs per pier, pier columns and girder count of the CN decks.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "S345", "Sherwood Park Freeway / 34 Street and CN"
DATUM = 674.0
F = "S345-34-street-cn"
LAT0, LON0 = 53.51713, -113.3901
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s345-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s345_34_street_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 760.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 200.0
MAIN_W = 11.0
DSM_NEAR = 12.0

CHAINS = {
    "st34": dict(ways=[458070264, 690970936, 458070257, 32830323, 458070259, 458070263, 32833045], far=MAIN_W, app=(130.0, 130.0)),
    "eb": dict(ways=[1286187221, 32832730, 32834469, 1286221397], far=MAIN_W, inner=True),
    "wb": dict(ways=[505630337, 32830351, 995106409, 32835380], far=MAIN_W, inner=True),
}  # fmt: skip
YH = {"wb34": [1286257490]}
RAIL = [23426775, 468507108]
CN = dict(
    chain="eb",
    gsw="CONC",
    wd=13.7,
    lanes=2,
    n=8,
    r=0.45,
    cols=[-4.8, 0.0, 4.8],
    clr=7.3,
    dmax=0.7,
    lamps=0.0,
    rail_sw=RAILSTEEL,
)
DECKS = [
    dict(name="ST34", ab="76094-1", chain="st34", way=32830323, a0=0.3, spans=(27.4, 16.2, 27.4), wd=14.9, t=(-7.6, 7.3), gsw="CONC",
         lanes=3, n=9, r=0.5, cols=[-4.8, -1.75, 1.45, 4.5], legs=-0.45, leg_t=(-6.2, -2.2, 1.9, 5.9), clr=5.2, dmax=1.05, lamps=0.0,
         rail_sw=RAILSTEEL),
    dict(CN, name="EB", ab="76093-1 E", way=32834469, a0=2.6, spans=(13.7, 19.2, 16.8), t=(-6.75, 6.95)),
    dict(CN, name="WB", ab="76093-2 W", chain="wb", way=32830351, a0=-0.5, spans=(16.8, 19.2, 13.7), t=(-7.05, 6.65)),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
