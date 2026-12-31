"""Z463 CN at 51 Avenue, Wabamun: the CN main track and siding over a channel at 51 Avenue, Wabamun

Sourced (docs/edmonton-bridges/reference/Z463-cn-wabamun-51-avenue NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Google Street View, May 2026: one short grey span, concrete, pipe railing; dark timber or sheet-pile abutments
Assumed (flagged): girder count and depth, one deck for both tracks. There is no Alberta record.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z463", "CN at 51 Avenue, Wabamun"
DATUM = 723.00
F = "Z463-cn-wabamun-51-avenue"
LAT0, LON0 = 53.5567, -114.4848
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z463-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z463_cn_51_avenue_wabamun"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 70.0
SIM_LOW = (
    0.9,
    0.5,
)  # m the sim's ground lies under the LiDAR's before and after the bridge (measured 2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1326164514, 1326164515, 97071700],
        far=9.8,
        rail=(2.4, -2.4),
        off=-2.4,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=1326164515, a0=0.0, spans=(11.0,), t=(-5.1, 5.8), wd=10.9, level=(4.9, 4.9), rail=(2.4, -2.4), lamps=0.0, lanes=1, ab='', skew=0.0, n=8, cols=[], gsw='CONC', dmax=0.8, clr=0.5, over=[(5.4, 3.0)]),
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
