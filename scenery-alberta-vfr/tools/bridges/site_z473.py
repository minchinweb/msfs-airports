"""Z473 CPKC over Pointe-aux-Pins Creek: the CPKC Scotford Subdivision over Pointe-aux-Pins Creek, an open-deck timber trestle

Sourced (docs/edmonton-bridges/reference/Z473-cpkc-pointe-aux-pins-creek NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 1 m LiDAR
  * satellite view: open ties, bent caps that stick out on both sides about 4.4 m apart
Assumed (flagged): bent spacing, five posts a bent, every member size. There is no Alberta record and no photograph from the ground.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z473", "CPKC over Pointe-aux-Pins Creek"
DATUM = 630.00
F = "Z473-cpkc-pointe-aux-pins-creek"
LAT0, LON0 = 53.6163, -113.2302
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z473-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z473_cpkc_pointe_aux_pins_creek"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 91.4991
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[1308985572, 23427029, 23427028],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=23427029, a0=0.3, spans=(*[4.3571] * 14,), t=(-2.2, 2.2), wd=4.4, level=(12.95, 12.9), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(30.8, 4.0)], draw=timber_deck, timber=dict(refuge=False, open=True, caps=0.8)),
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
