"""Y420 CN over Highway 16, Bremner: the CN Wainwright Subdivision over Highway 16 (Alberta 73615-1, 1967)

Sourced (docs/edmonton-bridges/reference/Y420-cn-highway-16-bremner NOTES.md, geometry.json):
  * plan: OSM; ground, and the track level on the approaches: 2018 LiDAR (a double-stacked train stood on the bridge, so its first returns are 6 m too high)
  * Alberta Structure-Export.csv: five welded girder spans of 26.8, 27.4, 14.0, 27.4 and 26.8 m, concrete piers
  * Google Street View, May 2026: pier stations agree with those spans; black girders, concrete deck trough, grey pipe railing, piers with two square legs and a beam
Assumed (flagged): girder depth 1.9 m, deck width 4.8 m, leg sizes.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Y420", "CN over Highway 16, Bremner"
DATUM = 670.00
F = "Y420-cn-highway-16-bremner"
LAT0, LON0 = 53.5705, -113.2561
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y420-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y420_cn_highway_16_bremner"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 280.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[23426613, 23426615, 1337644651],
        far=5.4,
        rail=(0.0,),
        off=-0.25,
        app=(150.0, 150.0),
    ),
}
YH = {"under": [61014013, 1278901808]}
RAIL = []
DECKS = [
    dict(name='R', ab='73615-1', chain='R', way=23426615, a0=0.7, skew=0.0, spans=(26.8, 27.4, 14.0, 27.4, 26.8), wd=4.8, n=2, cols=[-1.6, 1.6], shafts=(0.6, [(-2.2, -1.0), (1.0, 2.2)]), gsw='BLACKST', dmax=1.9, clr=5.5, lamps=0.0, level=(11.35, 10.95), rail=(0.0,), lanes=1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The beam across the two legs of each pier."""
    roads, lay = LAST
    L, ax, d = lay["R"], roads["R"]["ax"], DECKS[0]
    for q in L["piers"]:
        top = d["ydeck"](q) - 0.42 - d["dmax"]
        prism(
            m,
            nose_plan(ax, L["base"] + q, 0.0, 0.56, 1.1, 0.0, (False, False)),
            top - 1.6,
            top - 0.02,
            CONC,
        )


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
