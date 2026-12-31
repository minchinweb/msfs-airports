"""Z432 CN over 50 Street, Camrose: the CN Camrose Subdivision over 50 Street, a black through plate girder span

Sourced (docs/edmonton-bridges/reference/Z432-cn-local-road-camrose NOTES.md, geometry.json):
  * plan: OSM, moved 0.5 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * Google Street View, May 2026: one through plate girder span, black; concrete abutments, rusty sheet-pile wing walls; 4.5 m clearance sign
Assumed (flagged): floor depth, wing wall lengths. Alberta 73911-1 is the older crossing (1911) with no dimensions.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z432", "CN over 50 Street, Camrose"
DATUM = 730.00
F = "Z432-cn-local-road-camrose"
LAT0, LON0 = 53.0077, -112.8221
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z432-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z432_cn_50_street_camrose"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 130.0
APP_UNDER = 2.5  # the ends stood above the ground (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1334676456, 247956548, 244818038],
        far=5.4,
        rail=(0.0,),
        off=0.5,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [31851493]}
RAIL = []
DECKS = [
    dict(name='R', ab='73911-1', chain='R', way=247956548, a0=-0.3, skew=0.0, spans=(31.0,), wd=5.2, n=2, cols=[], gsw='BLACKST', dmax=1.3, clr=4.5, lamps=0.0, level=(8.1, 8.2), rail=(0.0,), lanes=1, through=1.15),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """Stiffeners on the girders and the sheet-pile wing walls beside the track at both ends."""
    roads, lay = LAST
    L, ax, y = lay["R"], roads["R"]["ax"], DECKS[0]["ydeck"]
    for i in range(1, 16):
        q = L["a0"] + 31.0 * i / 16
        for t in (-2.62, 2.62):
            beam(
                m,
                ax.p3(q, t, y(15) - 1.6),
                ax.p3(q, t, y(15) + 1.14),
                0.12,
                0.2,
                BLACKST,
            )
    for s0, s1 in ((L["a0"] - 13.0, L["a0"] - 1.9), (L["a1"] + 1.9, L["a1"] + 13.0)):
        for t in (-3.6, 3.6):
            ribbon(m, ax, s0, s1, t - 0.15, t + 0.15, y(15) - 3.2, y(15) + 0.5, RUST)


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
