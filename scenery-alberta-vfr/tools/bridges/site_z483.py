"""Z483 Highway 43 over CN, Onoway: the two carriageways of Highway 43 over the CN Sangudo Subdivision and Range Road 22B (Alberta 77303-1 and -2, 1980)

Sourced (docs/edmonton-bridges/reference/Z483-highway-43-onoway NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 1 m LiDAR
  * Alberta Structure-Export.csv: 14 + 18 + 18 + 14 m each, 5 degrees of skew, concrete caps and shafts
  * Google Street View, May and June 2026: pale concrete girders, piers of three columns under a cap that sticks out, sloped concrete under the ends, concrete curb with a two-rail steel railing
Assumed (flagged): girder count and depth, column spacing.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z483", "Highway 43 over CN, Onoway"
DATUM = 716.00
F = "Z483-highway-43-onoway"
LAT0, LON0 = 53.7027, -114.2222
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z483-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z483_highway_43_onoway"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 190.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 20.0  # no first returns (vehicles, trains) in the approach levels

APP_UNDER = 2.5  # the ends stuck out of the sim's ground (2026-12-29)

CHAINS = {
    "N": dict(
        ways=[937016398, 31627462, 31630382], far=12.0, off=3.0, app=(110.0, 110.0)
    ),
    "S": dict(
        ways=[937016384, 79292453, 937016382], far=12.0, off=-2.0, app=(110.0, 110.0)
    ),
}
YH = {"under": [31641180, 31633337]}
RAIL = []
DECKS = [
    dict(name='N', chain='N', way=31627462, a0=0.2, spans=(14.0, 18.0, 18.0, 14.0), t=(-7.4, 7.2), wd=14.6, level=(11.0, 10.7, 10.35), lamps=0.0, lanes=2, ab='77303-1', skew="road", n=6, cols=[-4.8, 0.0, 4.8], gsw='CONC', dmax=0.9, clr=5.0, cap_mid=True, r=0.45, inner=0, carriage=11.4),
    dict(name='S', chain='S', way=79292453, a0=1.0, spans=(14.0, 18.0, 18.0, 14.0), t=(-6.6, 8.0), wd=14.6, level=(10.5, 10.95, 11.22), lamps=0.0, lanes=2, ab='77303-2', skew="road", n=6, cols=[-4.1, 0.7, 5.5], gsw='CONC', dmax=0.9, clr=5.0, cap_mid=True, r=0.45, inner=0, carriage=11.4),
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
