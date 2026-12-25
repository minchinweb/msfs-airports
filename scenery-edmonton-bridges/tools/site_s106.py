"""S106 Sherwood Park Freeway over Argyll Road: Alberta 76097-2 (B107), the eastbound flyover (2012).

Sourced (docs/edmonton-bridges/reference/S106-argyll-road-flyover, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: four spans of 23, 31.1, 24.1 and 19.1 m, WG (steel girders), 11.7 m gross width;
  * 2019 aerial: skewed joints (59 degrees) and lamps;
  * 2018 street photos: weathering-steel girders, concrete barriers, a three-column bent along the skew north of the road and a square
    single-column hammerhead south of it.
Assumed (flagged): girder depth, the third pier (drawn like the first; it is not in a photo), column sizes.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "S106", "Sherwood Park Freeway / Argyll Road"
DATUM = 664.0
F = "S106-argyll-road-flyover"
LAT0, LON0 = 53.51596, -113.43113
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s106-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s106_argyll_flyover"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 330.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 150.0
MAIN_W = 9.5

CHAINS = {"eb": dict(ways=[37961586, 22916404, 995106400], far=MAIN_W, inner=True)}
YH = {"argyll": [22892891]}
RAIL = []
DECKS = [
    dict(name="EB", ab="76097-2", chain="eb", way=22916404, a0=0.0, skew=1.7, spans=(23.0, 31.1, 24.1, 19.1), wd=11.8, t=(-5.9, 5.9),
         gsw="RUST", lanes=2, n=5, r=0.45, cols=[-3.4, 0.0, 3.4], piers={1: dict(cols=[0.0], r=0.9, square=True)}, clr=5.0, dmax=1.6,
         lamps=56.0, rail_sw=RAILSTEEL),
]  # fmt: skip



THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
