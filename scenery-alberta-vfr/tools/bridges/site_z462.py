"""Z462 CN bridge at Wabamun, west: the two CN Edson Subdivision tracks over an arm of Wabamun Lake

Sourced (docs/edmonton-bridges/reference/Z462-cn-wabamun-west NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * satellite view: two tracks, pale deck edges, pier caps that stick out on the northeast side unevenly, 5 to 10 m apart (about 7.5 m on average)
Assumed (flagged): 23 equal spans, short concrete spans on steel piles, girder depth, pile count. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z462", "CN bridge at Wabamun, west"
DATUM = 722.00
F = "Z462-cn-wabamun-west"
LAT0, LON0 = 53.5552, -114.4539
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z462-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z462_cn_wabamun_west"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 280.0
SIM_LOW = (
    6.1,
    7.1,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
CAUSEWAY = (
    0.0,
    255.0,
    "join",
)  # the sim has it at the lake's level: a bank from the west shore to Z461 (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1308996474, 371291066, 97071168],
        far=10.6,
        rail=(2.5, -2.5),
        off=-2.5,
        app=(290.0, 180.0),
        slope=1.5,
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=371291066, a0=0.1, spans=(7.435,) * 23, t=(-5.7, 6.6), wd=12.3, level=(6.75, 7.0, 7.25), rail=(2.5, -2.5), lamps=0.0, lanes=1, ab='', skew=0.0, n=8, cols=[-4.6, -1.6, 1.6, 4.6], gsw='CONC', dmax=0.8, clr=0.5, r=0.3, over=[(85.5, 2.0)]),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The pier caps that stick out on one side."""
    roads, lay = LAST
    L, ax, d = lay["R"], roads["R"]["ax"], DECKS[0]
    for q in L["piers"]:
        top, e = d["ydeck"](q) - 1.3, d["t"][1]
        beam(
            m,
            ax.p3(L["base"] + q, e - 0.4, top - 0.35),
            ax.p3(L["base"] + q, e + 1.4, top - 0.35),
            0.7,
            0.7,
            CONC,
        )


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
