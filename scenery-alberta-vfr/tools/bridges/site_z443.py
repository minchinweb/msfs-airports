"""Z443 CPKC over 63 Avenue: two CPKC yard bridges over 63 Avenue (Alberta 76852-1 and -2, 1969)

Sourced (docs/edmonton-bridges/reference/Z443-cpkc-63-avenue NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Alberta Structure-Export.csv: two bridges, each 17.8 + 17.8 + 11.6 m, 5 degrees of skew, concrete piers
  * Google Street View, July 2025: red girders on the west side, blue-grey on the east side, rows of square columns under a beam, yellow and wire railings
Assumed (flagged): girder count and depth, column spacing. The disused third track of the west bridge is drawn as a track.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z443", "CPKC over 63 Avenue"
DATUM = 666.00
F = "Z443-cpkc-63-avenue"
LAT0, LON0 = 53.4999, -113.4914
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z443-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z443_cpkc_63_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 150.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "W": dict(
        ways=[382890256, 37880054, 37880055],
        far=14.6,
        rail=(-4.25, -0.05, 4.85),
        off=4.25,
        app=(25.0, 25.0),
    ),
    "E": dict(
        ways=[23246512, 37880051, 37879752],
        far=9.6,
        rail=(-2.0,),
        off=2.0,
        app=(25.0, 25.0),
    ),
}
YH = {"under": [471802198, 471802201]}
RAIL = []
DECKS = [
    dict(name='W', chain='W', way=37880054, a0=-3.9, spans=(11.6, 17.8, 17.8), t=(-7.8, 7.8), wd=15.6, level=(10.05, 10.0), rail=(-4.25, -0.05, 4.85), lamps=0.0, lanes=1, ab='76852-2', skew="road", n=8, cols=[-6.6, -2.2, 2.2, 6.6], gsw='BRICK', dmax=1.0, clr=4.5, r=0.5),
    dict(name='E', chain='E', way=37880051, a0=1.3, spans=(17.8, 17.8, 11.6), t=(-5.3, 5.3), wd=10.6, level=(10.0, 10.05), rail=(-2.0,), lamps=0.0, lanes=1, ab='76852-1', skew="road", n=6, cols=[-4.0, 0.0, 4.0], gsw='STEEL', dmax=1.0, clr=4.5, r=0.5),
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
