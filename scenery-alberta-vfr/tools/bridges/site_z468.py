"""Z468 Baseline Road over CPKC: Baseline Road over the CPKC Scotford Subdivision and yard (Alberta 77289-1, 1979)

Sourced (docs/edmonton-bridges/reference/Z468-baseline-road-cpkc NOTES.md, geometry.json):
  * plan: OSM; deck edges: 2018 LiDAR; levels read off it by hand (vehicles and power lines spoil the fit; the 0.1 m rise at mid-deck is left out)
  * Alberta Structure-Export.csv: 18.0 + 20.1 + 18.0 m, 34 degrees of skew, concrete piers
  * Google Street View, June 2026: concrete curb with a metal railing, wide raised median with lamps
Assumed (flagged): girder count and depth, column spacing.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z468", "Baseline Road over CPKC"
DATUM = 672.00
F = "Z468-baseline-road-cpkc"
LAT0, LON0 = 53.5412, -113.3734
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z468-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z468_baseline_road_cpkc"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 300.0
APP_LIFT = 0.3  # patches of the sim's road showed (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 12.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "E": dict(ways=[32830335, 32831391, 1272598482], far=12.0, app=(110.0, 110.0)),
    "W": dict(ways=[201828505, 32832703, 32831651], far=12.0, app=(110.0, 110.0)),
}
YH = {"under": []}
RAIL = [1333259033, 38003322]
DECKS = [
    dict(name='E', ab='77289-1', chain='E', way=32831391, a0=2.8, skew="road", spans=(18.0, 20.1, 18.0), wd=18.0, t=(-11.3, 6.7), n=8, cols=[-9.5, -4.0, 1.5, 5.6], cap_mid=True, r=0.45, gsw='CONC', dmax=1.0, clr=6.0, lamps=0.0, level=(10.1, 10.1), bare=(1,), inner=0, lanes=3, carriage=11.1),
    dict(name='W', ab='77289-1', chain='W', way=32832703, twin='E', skew="road", spans=(18.0, 20.1, 18.0), wd=18.0, t=(-11.3, 6.7), n=8, cols=[-9.5, -4.0, 1.5, 5.6], cap_mid=True, r=0.45, gsw='CONC', dmax=1.0, clr=6.0, lamps=0.0, level=(10.1, 10.1), bare=(1,), inner=0, lanes=3, carriage=11.1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The raised median, with a lamp."""
    roads, lay = LAST
    ax, L, d = roads["E"]["ax"], lay["E"], DECKS[0]
    y = lambda s: d["ydeck"](s - L["base"])
    ribbon(
        m,
        ax,
        L["a0"],
        L["a1"],
        5.4,
        8.0,
        lambda s: y(s) - 0.05,
        lambda s: y(s) + 0.3,
        CONC,
        step=12.0,
    )
    s = (L["a0"] + L["a1"]) / 2
    e, n = ax.en(s, 6.7)
    for sg in (1, -1):
        lamp(m, e, n, y(s) + 0.3, 11.0, 2.5, 0.0, sg)


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
