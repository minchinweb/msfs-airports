"""Y84 Highway 16 / Sherwood Drive (2016): Alberta 76647-1, Sherwood Drive and the Trans Canada Trail over Highway 16.

Sourced (docs/edmonton-bridges/reference/Y84-yellowhead-sherwood-drive NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (southbound 103574817 + 1279517118, northbound 1279517115 + 237531994, path 617217494);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: two NU spans of 40.85 m, 27.9 m clear roadway, 5.9 m vertical clearance under, concrete pier.
Assumed (flagged): the one structure drawn as three decks on the OSM lines (southbound 12.0 m, northbound 13.0 m, path 4.0 m wide),
pier station (interchange._solve; the structure is shifted 3.5 m south of the crossings' midpoint, where the 2018 first
returns show open deck at both ends), two columns per deck (the 2023 Mapillary frame shows a cap on four round columns at the median),
girder count, lamps.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y84", "Highway 16 / Sherwood Drive"
DATUM = 660.00
F = "Y84-yellowhead-sherwood-drive"
LAT0, LON0 = 53.5703, -113.2954
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y84-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y84_yellowhead_sherwood_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 400.0
RAMP_W = 8.6
MAIN_W = 14.5
DECK_REF_PCT = 30  # the 2018 first returns caught a truck on the northbound deck (3 m up over 24 m)
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "sb": dict(
        ways=[
            32830976,
            1279517117,
            1279517116,
            287959172,
            103574817,
            1279517118,
            458706961,
            458706959,
            195782907,
        ],
        far=11.0,
        inner=True,
    ),
    "nb": dict(
        ways=[
            341915348,
            1279517114,
            458706957,
            458706956,
            1279517115,
            237531994,
            237531993,
            287959173,
            458706958,
            1279519291,
        ],
        far=11.0,
        inner=True,
    ),
    "path": dict(
        ways=[1203978422, 617217494, 1203978426, 1203978427, 1203978428, 1203978429],
        far=4.0,
    ),
}
YH = {"h16w": [61014623], "h16e": [376742881]}
RAIL = []
SPANS = (40.85, 40.85)
# `t`: deck edges off the OSM line, barriers included, from the 2018 first returns (measured 2026-12-27)
DECKS = [
    dict(
        name="SB",
        chain="sb",
        way=103574817,
        ways=[103574817, 1279517118],
        ab="76647-1",
        wd=14.3,
        t=(-5.6, 8.7),
        bare=(1,),
        inner=0,
        t_c=0.0,
        carriage=10.4,
        lanes=2,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-1.5, 4.5],
        cap_mid=True,
        r=0.55,
        clr=5.9,
        dmax=2.2,
        lamps=36.0,
        shift=3.5,
    ),
    dict(
        name="NB",
        chain="nb",
        way=1279517115,
        ways=[1279517115, 237531994],
        ab="76647-1",
        wd=15.3,
        t=(-6.3, 9),
        bare=(1,),
        inner=0,
        t_c=0.0,
        carriage=11.4,
        lanes=2,
        n=6,
        gsw="CONCD",
        spans=SPANS,
        cols=[-1.6, 4.3],
        cap_mid=True,
        r=0.55,
        clr=5.9,
        dmax=2.2,
        lamps=36.0,
        twin="SB",
    ),
    dict(
        name="PATH",
        chain="path",
        way=617217494,
        ab="76647-1",
        wd=4.0,
        lanes=1,
        n=3,
        gsw="CONCD",
        spans=SPANS,
        cols=[0.0],
        r=0.5,
        clr=5.9,
        dmax=2.2,
        lamps=0.0,
        twin="SB",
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
