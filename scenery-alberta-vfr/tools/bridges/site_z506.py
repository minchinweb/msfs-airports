"""Z506 Highway 16A over CN, Entwistle: Highway 16A (49 Street) over the CN Edson Subdivision (Alberta 71352-1, 1986)

Sourced (docs/edmonton-bridges/reference/Z506-highway-16a-entwistle NOTES.md, geometry.json):
  * plan: OSM; levels and deck edges: 1 m LiDAR
  * Alberta Structure-Export.csv: one steel girder span of 22 m, 13 degrees of skew, 14.7 m clear roadway
  * satellite view: four lanes with a narrow raised median, concrete curbs, walls beside the track
Assumed (flagged): girder count and depth, colour (grey). The walls beside the track are not drawn. There is no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z506", "Highway 16A over CN, Entwistle"
DATUM = 780.00
F = "Z506-highway-16a-entwistle"
LAT0, LON0 = 53.5913, -114.9901
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z506-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z506_highway_16a_entwistle"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 110.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 16.5
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 20.0  # no first returns (vehicles, trains) in the approach levels

# The sim's ground is this far under the LiDAR's, west and east (measured in the sim, 2026-12-29).
SIM_LOW = (3.6, 3.0)

CHAINS = {
    "R": dict(
        ways=[-221154790, 407471107, -414201647],
        far=16.5,
        app=(80.0, 80.0),
        # the sim's road runs straight on east of the bridge, where OSM's bends 5 m north
        off_way=407471107,
        off=((-200.0, 0.0), (23.5, 0.0), (40.35, -5.0), (64.75, -5.0), (113.0, -5.0)),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=407471107, a0=1.0, spans=(22.0,), t=(-9.1, 8.4), wd=17.5, level=(12.3, 12.75), lamps=0.0, lanes=4, ab='71352-1', skew=0.231, n=7, cols=[], gsw='GREY', dmax=1.1, clr=5.0, inner=0, carriage=14.7, over=[(12.0, 5.0)]),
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
