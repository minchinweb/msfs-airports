"""Z428 CN over Irvine Creek: the CN Camrose Subdivision over Irvine Creek

Sourced (docs/edmonton-bridges/reference/Z428-cn-irvine-creek NOTES.md, geometry.json):
  * plan: OSM, moved 2.1 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * satellite view: ballasted deck with pale concrete beside it, dark openings under both edges
Assumed (flagged): the structure type (short concrete spans on steel piles), three spans, every size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z428", "CN over Irvine Creek"
DATUM = 742.00
F = "Z428-cn-irvine-creek"
LAT0, LON0 = 53.3717, -113.2867
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z428-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z428_cn_irvine_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 120.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[618114721, 23426701, 98317764],
        far=5.4,
        rail=(0.0,),
        off=2.1,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=23426701, a0=1.0, skew=0.0, spans=(6.0, 9.0, 6.0), over=[(11.5, 3.5)], wd=5.2, n=4, cols=[-1.6, 0.0, 1.6], r=0.25, gsw='CONC', dmax=0.8, clr=1.0, lamps=0.0, level=(8.75, 8.82), rail=(0.0,), lanes=1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
