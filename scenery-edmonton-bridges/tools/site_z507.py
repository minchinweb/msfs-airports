"""Z507 Range Road 75A over CN, Evansburg: Range Road 75A over the CN Edson Subdivision at Evansburg (Alberta 75994-1, 1965)

Sourced (docs/edmonton-bridges/reference/Z507-range-road-75a-evansburg NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 1 m LiDAR
  * Alberta Structure-Export.csv: 15.2 + 16.8 + 15.2 m, precast concrete, 10 degrees of skew, 9.1 m clear roadway, concrete piers
  * Google Street View, August 2026, from Highway 16: W-beam guardrail on the approaches, lamps
  * satellite view: pale concrete deck and curbs
Assumed (flagged): girder count and depth, column count.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z507", "Range Road 75A over CN, Evansburg"
DATUM = 780.00
F = "Z507-range-road-75a-evansburg"
LAT0, LON0 = 53.5949, -115.0214
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z507-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z507_range_road_75a_evansburg"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 160.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 9.0
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 20.0  # no first returns (vehicles, trains) in the approach levels

APP_UNDER = 2.5  # the ends stuck out of the sim's ground (2026-12-29)

CHAINS = {
    "R": dict(ways=[1044082431, 31627618, 479051104], far=9.0, app=(110.0, 110.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=31627618, a0=0.7, spans=(15.2, 16.8, 15.2), t=(-5.3, 5.35), wd=10.65, level=(11.45, 11.5, 11.45), lamps=0.0, lanes=2, ab='75994-1', skew=-0.176, n=7, cols=[-3.6, 0.0, 3.6], gsw='CONC', dmax=0.8, clr=5.0, cap_mid=True, r=0.45, inner=0, carriage=9.1, over=[(24.3, 6.0)]),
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
