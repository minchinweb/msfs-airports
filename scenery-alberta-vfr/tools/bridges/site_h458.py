"""H458 CN over Anthony Henday Drive: the two CN Edson Subdivision tracks over Anthony Henday Drive (Alberta 85050-1, 1998)

Sourced (docs/edmonton-bridges/reference/H458-cn-over-henday NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Alberta Structure-Export.csv: 24.0 + 37.5 + 37.5 + 24.0 m, concrete, 13 degrees of skew, 10.3 m wide
  * Google Street View, June 2026: deep pale concrete girder, one wide wall pier at each support, steel railing; the pier stations agree with the published spans
Assumed (flagged): girder depth 2.2 m, pier width.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "H458", "CN over Anthony Henday Drive"
DATUM = 677.00
F = "H458-cn-over-henday"
LAT0, LON0 = 53.5652, -113.6606
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h458-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h458_cn_anthony_henday"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 300.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1308985569, 23427532, 23427531],
        far=9.6,
        rail=(-2.05, 2.05),
        off=2.05,
        app=(150.0, 150.0),
    ),
}
YH = {"under": [847002313, 847002328, 847002329]}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=23427532, a0=11.4, spans=(24.0, 37.5, 37.5, 24.0), t=(-5.15, 5.15), wd=10.3, level=(11.35, 11.6, 11.85), rail=(-2.05, 2.05), lamps=0.0, lanes=1, ab='85050-1', skew="road", n=5, cols=[], gsw='CONC', dmax=2.2, clr=5.0, shafts=(0.9, [(-2.6, 2.6)])),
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
