"""Z461 CN bridge at Wabamun, east: the two CN Edson Subdivision tracks over an arm of Wabamun Lake

Sourced (docs/edmonton-bridges/reference/Z461-cn-wabamun-east NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * satellite view: two tracks, pale deck edges, pier caps that stick out on the southwest side about 8 to 9.5 m apart
Assumed (flagged): four equal spans, short concrete spans on steel piles, girder depth, pile count. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z461", "CN bridge at Wabamun, east"
DATUM = 722.00
F = "Z461-cn-wabamun-east"
LAT0, LON0 = 53.5533, -114.4512
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z461-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z461_cn_wabamun_east"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 130.0
SIM_LOW = (
    7.2,
    7.6,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
CAUSEWAY = (
    0.0,
    None,
    125.0,
)  # the sim has it at the lake's level: a bank to the east shore; Z462 draws the one to the west
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[97071168, 97072166, -1371598101],
        far=10.6,
        rail=(2.5, -2.5),
        off=-2.5,
        app=(1.0, 160.0),  # 1: none before the bridge
        slope=1.5,
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=97072166, a0=0.0, spans=(9.8, 9.8, 9.8, 9.8), t=(-5.8, 5.8), wd=11.6, level=(7.6, 7.65), rail=(2.5, -2.5), lamps=0.0, lanes=1, ab='', skew=0.0, n=8, cols=[-4.6, -1.6, 1.6, 4.6], gsw='CONC', dmax=0.8, clr=0.5, r=0.3, over=[(19.6, 2.0)]),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The pier caps that stick out on one side."""
    roads, lay = LAST
    L, ax, d = lay["R"], roads["R"]["ax"], DECKS[0]
    for q in L["piers"]:
        top, e = d["ydeck"](q) - 1.3, d["t"][0]
        beam(
            m,
            ax.p3(L["base"] + q, e - -0.4, top - 0.35),
            ax.p3(L["base"] + q, e + -1.4, top - 0.35),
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
