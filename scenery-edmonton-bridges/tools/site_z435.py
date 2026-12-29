"""Z435 CN over Stoney Creek, Camrose 2: a CN Camrose Subdivision timber trestle

Sourced (docs/edmonton-bridges/reference/Z435-cn-camrose-creek-2 NOTES.md, geometry.json):
  * plan: OSM, moved 1.6 m sideways to the line the 2018 LiDAR shows; track level, deck width and ends: 2018 LiDAR
  * satellite view: timber-coloured deck 42 m long
  * form: the CN trestle at Camrose Drive on the same line (Z433), photographed in August 2025
Assumed (flagged): bent count and spacing, every member size, no handrail. There is no Alberta record and no public photograph of the structure itself.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z435", "CN over Stoney Creek, Camrose 2"
DATUM = 713.00
F = "Z435-cn-camrose-creek-2"
LAT0, LON0 = 52.9864, -112.8392
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z435-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z435_cn_stoney_creek_2"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 120.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[287217936, 291431102, 291431108],
        far=5.4,
        rail=(0.0,),
        off=1.6,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=291431102, a0=-1.5, skew=0.0, spans=(3.77, 3.77, 3.77, 3.77, 3.77, 3.77, 3.77, 3.77, 3.77, 3.77, 3.77,), over=[(19.2, 4.0)], wd=5.0, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(8.65, 8.95), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict({})),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    # the sim has a smooth hillside where the ravine is, 1.5 to 2.5 m above the track: cut a bench for it
    fr = Frame(LAT0, LON0)
    ax = interchange._roads(THIS, fr)["R"]["ax"]
    out["terrain_extra"] = [
        (
            "flatten",
            "Z435 bench for the track %d" % (i + 1),
            lev,
            [
                fr.ll(*ax.en(s, t))
                for s, t in ((a, -5.0), (b, -5.0), (b, 5.0), (a, 5.0))
            ],
        )
        for i, (a, b, lev) in enumerate(
            [
                (350.0, 397.0, 721.0),
                (397.0, 439.0, 720.9),
                (439.0, 455.0, 721.3),
                (455.0, 486.0, 722.0),
            ]
        )
    ]
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
