"""H53 Henday / Whitemud Drive east (1997): Alberta 81157-1 (eastbound) and 81157-2 (westbound), Whitemud Drive over the Henday.

Sourced (docs/edmonton-bridges/reference/H53-henday-whitemud-east NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (westbound deck 62049763, eastbound deck 62049895; under them the Henday carriageways 32831065 and 37691471 and
    the collector-distributor roads 1286992241 and 1280437752);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: four spans 29 + 37 + 37 + 29 m (132 m) on each structure, 17.6 m gross deck and 16.1 m clear
    roadway, span type CBC, precast concrete deck, concrete pier caps and shafts, 5.5 m (81157-1) and 5.4 m (81157-2) clearance;
  * three lanes on each deck (2019 aerial).
Assumed (flagged): girder depth (span / 20, capped at 1.9 m), girder count, three round columns per pier and their size, no lamps.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "H53", "Henday / Whitemud Drive east"
DATUM = 720.00
F = "H53-henday-whitemud-east"
LAT0, LON0 = 53.4829, -113.3428
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h53-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h53_henday_whitemud_east"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 400.0
RAMP_W = 11.0
MAIN_W = 17.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "wb": dict(
        ways=[1288243022, 37662642, 626929625, 62049763, 1287960722, 62049749],
        far=MAIN_W,
        inner=True,
    ),
    "eb": dict(
        ways=[297276442, 1280437750, 62049895, 1280437751, 22916081],
        far=MAIN_W,
        inner=True,
    ),
}
YH = {
    "henday_sb": [32831065],
    "henday_nb": [37691471],
    "cd_sb": [1286992241],
    "cd_nb": [1280437752],
}
RAIL = []
SPANS = (29.0, 37.0, 37.0, 29.0)
COLS = [-6.0, 0.0, 6.0]
# `t`: deck edges off the OSM line, barriers included, from the 2018 first returns (measured 2026-12-27)
DECKS = [
    dict(
        name="W",
        chain="wb",
        way=62049763,
        ab="81157-2 W",
        wd=17.4,
        t=(-10.1, 7.3),
        lanes=3,
        n=8,
        gsw="CONCD",
        spans=SPANS,
        cols=[-7.4, -1.4, 4.6],
        cap_mid=True,
        r=0.6,
        clr=5.4,
        dmax=1.9,
        lamps=0.0,
    ),
    dict(
        name="E",
        chain="eb",
        way=62049895,
        ab="81157-1 E",
        wd=17.35,
        t=(-9.2, 8.15),
        lanes=3,
        n=8,
        gsw="CONCD",
        spans=SPANS,
        cols=[-6.5, -0.5, 5.5],
        cap_mid=True,
        r=0.6,
        clr=5.5,
        dmax=1.9,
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
