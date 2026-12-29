"""Z431 CN over 48 Avenue, Camrose: three tracks at the end of the Camrose yard over 48 Avenue (Alberta 78719-1, 1980)

Sourced (docs/edmonton-bridges/reference/Z431-cn-48-avenue-camrose NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 2018 LiDAR
  * Alberta Structure-Export.csv: two precast concrete spans of 20.1 m, 29 degrees of skew, 17.1 m clear
  * Google Street View, June 2026: pale concrete girders, one wide pier in the median, high concrete abutments, pipe railing
Assumed (flagged): girder count and depth, the middle of the deck drawn as three parallel tracks (two of them join at a switch).
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z431", "CN over 48 Avenue, Camrose"
DATUM = 736.00
F = "Z431-cn-48-avenue-camrose"
LAT0, LON0 = 53.018, -112.8122
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z431-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z431_cn_48_avenue_camrose"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 170.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1334676454, 445594431, -244818038], far=6.0, rail=(0.0,), app=(60.0, 60.0)
    ),
}
YH = {"under": [1420766804, 1420766806]}
RAIL = []
DECKS = [
    dict(name='R', ab='78719-1', chain='R', way=445594431, a0=3.6, skew="road", spans=(20.1, 20.1), wd=18.5, t=(-5.0, 13.5), wap=10.0, n=9, cols=[-3.0, 4.0, 11.0], wall=(0.4, 0.5, 0.6), gsw='CONC', dmax=1.4, clr=5.0, lamps=0.0, level=(8.7, 8.75), rail=(0.0, 4.2, 8.7), lanes=1),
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
