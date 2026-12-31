"""S105 50 Street over Sherwood Park Freeway: Alberta 76095-1 (B106), one deck for both directions (1968).

Sourced (docs/edmonton-bridges/reference/S105-50-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: two spans of 29 m, FC (precast concrete girders), 13 degree skew, 28.7 m gross width, 23.2 m clear;
  * 2019 aerial: joints, footways, the raised median and its extent, lane lines.
Assumed (flagged): girder count and depth, pier columns, clearance.  Drawn as two halves that meet in the median.
The City plans to replace this bridge with a wider one (not funded in 2026).
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "S105", "Sherwood Park Freeway / 50 Street"
DATUM = 666.0
F = "S105-50-street"
LAT0, LON0 = 53.51434, -113.41844
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s105-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s105_50_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 220.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 60.0
MAIN_W = 11.0

CHAINS = {
    "nb": dict(ways=[457922109, 457922114, 457922111, 37959213, 458070274, 1315454813], far=MAIN_W, inner=True),
    "sb": dict(ways=[1315454812, 458070268, 22916401, 457922122, 457922108, 457922113], far=MAIN_W, inner=True),
}  # fmt: skip
YH = {"eb": [32832605], "wb": [1580325607]}
RAIL = []
BASE = dict(
    ab="76095-1",
    gsw="CONC",
    spans=(29.0, 29.0),
    r=0.5,
    clr=5.1,
    dmax=1.1,
    lamps=0.0,
    n=7,
    sidewalk=-1,
    sidewalk_w=2.75,
    bare=(1,),
    rail_sw=RAILSTEEL,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", chain="nb", way=37959213, a0=-1.3, skew=-0.231, wd=14.7, t=(-7.35, 7.35), carriage=9.6, t_c=0.5, lanes=3,
         cols=[-5.4, 0.0, 5.4]),
    dict(BASE, name="SB", chain="sb", way=22916401, twin="NB", skew=-0.231, wd=14.1, t=(-6.7, 7.4), carriage=9.6, t_c=1.1, lanes=3,
         cols=[-4.8, 0.4, 5.6]),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    roads, lay = LAST
    m = out["parts"][0][1]
    for d in DECKS:  # the raised median, 1.5 m wide over both halves
        ax, L = roads[d["chain"]]["ax"], lay[d["name"]]
        ribbon(
            m,
            ax,
            L["a0"] + 4.0,
            L["a1"] - 4.0,
            d["t"][1] - 0.75,
            d["t"][1],
            lambda s, d=d, L=L: d["ydeck"](s - L["base"]),
            lambda s, d=d, L=L: d["ydeck"](s - L["base"]) + 0.18,
            CONC,
            step=12.0,
        )
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
