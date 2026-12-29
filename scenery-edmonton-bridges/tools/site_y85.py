"""Y85 Yellowhead / Clover Bar Road (1968): Alberta 76646-1 (eastbound) and 76646-2 (westbound), Highway 16 over Clover Bar Road.

Sourced (docs/edmonton-bridges/reference/Y85-yellowhead-clover-bar-road NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (eastbound 61014992 and its off-ramp lane 32835450; westbound 32831333 and its off-ramp lane 32835663);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv and the 2012 inspection forms: three spans 10.7 + 16.8 + 10.7 m, 18 m gross deck and 17.1 m clear
    roadway per structure, 5.3 m clearance (5.31 m measured), prestressed box girders (span type PM / PMO), concrete column piers.
Assumed (flagged): each structure drawn as two decks on its OSM lines (through lanes 11.0 m, ramp lane 6.5 m), abutment stations
measured on the 2018 LiDAR (a0: open deck over bare earth runs about 1 to 39 m along the eastbound OSM line and 0 to 37 m along the
westbound), the ramp-lane decks projected from them, girder depth 0.9 m, column counts and sizes.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y85", "Yellowhead / Clover Bar Road"
DATUM = 660.00
F = "Y85-yellowhead-clover-bar-road"
LAT0, LON0 = 53.570, -113.271
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y85-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y85_yellowhead_clover_bar_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 400.0
RAMP_W = 6.5
MAIN_W = 11.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

APP_LIFT = 0.3  # patches of ground showed (2026-12-29)

CHAINS = {
    "eb": dict(
        ways=[424853993, 1265068226, 61014992, 61133472], far=MAIN_W, inner=True
    ),
    "wb": dict(
        ways=[61014013, 1289092033, 1289092032, 32831333, 1099451496],
        far=MAIN_W,
        inner=True,
    ),
    "eb_r": dict(ways=[32834951, 32835450, 32834355], far=RAMP_W),
    "wb_r": dict(ways=[32833606, 32835663, 32833779], far=RAMP_W),
}
YH = {"cbr_s": [1277982999], "cbr_n": [1273967814], "path": [1522248890]}
RAIL = []
SPANS = (10.7, 16.8, 10.7)
MAINCOLS = [-4.2, -2.1, 0.0, 2.1, 4.2]
# `t`: deck edges off the OSM line, barriers included, from the 2018 first returns (measured 2026-12-27)
DECKS = [
    dict(
        name="E",
        chain="eb",
        way=61014992,
        ab="76646-1 E",
        wd=11.5,
        t=(-5.6, 5.9),
        bare=(-1,),
        t_c=0.0,
        lanes=2,
        n=10,
        gsw="CONCD",
        spans=SPANS,
        cols=[-4.0, -1.9, 0.2, 2.3, 4.4],
        cap_mid=True,
        r=0.4,
        clr=5.3,
        dmax=0.9,
        lamps=0.0,
        shoulder=0.5,
        a0=1.0,
    ),
    dict(
        name="Er",
        chain="eb_r",
        way=32835450,
        ab="76646-1 E",
        wd=7.85,
        t=(-5.3, 2.55),
        t1=(-5.3, 4.05),
        bare=(1,),
        t_c=0.0,
        carriage=5.6,
        lanes=1,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-3.0, 0.2],
        cap_mid=True,
        r=0.4,
        clr=5.3,
        dmax=0.9,
        lamps=0.0,
        twin="E",
        inner=0,
    ),
    dict(
        name="W",
        chain="wb",
        way=32831333,
        ab="76646-2 W",
        wd=11.8,
        t=(-5.5, 6.3),
        bare=(-1,),
        t_c=0.0,
        lanes=2,
        n=10,
        gsw="CONCD",
        spans=SPANS,
        cols=[-3.8, -1.7, 0.4, 2.5, 4.6],
        cap_mid=True,
        r=0.4,
        clr=5.3,
        dmax=0.9,
        lamps=0.0,
        shoulder=0.5,
        a0=0.0,
    ),
    dict(
        name="Wr",
        chain="wb_r",
        way=32835663,
        ab="76646-2 W",
        wd=6.8,
        t=(-5.5, 1.3),
        t1=(-5.5, 3.6),
        bare=(1,),
        t_c=0.0,
        carriage=5.6,
        lanes=1,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-3.7, -0.5],
        cap_mid=True,
        r=0.4,
        clr=5.3,
        dmax=0.9,
        lamps=0.0,
        twin="W",
        inner=0,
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
