"""Z505 CN bridge west of Wildwood: the CN Edson Subdivision over a stream beside Highway 16 at Wildwood, a short bridge on low piers

Sourced (docs/edmonton-bridges/reference/Z505-cn-wildwood NOTES.md, geometry.json):
  * plan: OSM, moved 1.7 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, August 2026: a dark deck on two or more low pale piers, a train on it
  * 1 m LiDAR: a train stood on the bridge, so the level comes from the bare track on both sides
Assumed (flagged): drawn as a timber trestle with pale caps: span count, every member size. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z505", "CN bridge west of Wildwood"
DATUM = 786.00
F = "Z505-cn-wildwood"
LAT0, LON0 = 53.6055, -115.2703
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z505-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z505_cn_wildwood"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 90.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1309007402, 407436379, 407436378],
        far=5.4,
        rail=(0.0,),
        off=1.7,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=407436379, a0=-1.0, spans=(*[5.0000] * 4,), t=(-2.5, 2.5), wd=5.0, level=(6.15, 5.95), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(9.0, 4.0)], draw=timber_deck, timber=dict(refuge=False, cap=CONC)),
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
