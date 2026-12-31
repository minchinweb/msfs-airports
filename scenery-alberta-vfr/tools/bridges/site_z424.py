"""Z424 Baseline Road over CN: Baseline Road over the CN line and Railway Street (Alberta 77288-1, 1979) and over the refinery siding (78595-1, 1979)

Sourced (docs/edmonton-bridges/reference/Z424-baseline-road-cn NOTES.md, geometry.json):
  * plan: OSM; deck edges: 2018 LiDAR; levels read off it by hand (vehicles and power lines spoil the fit)
  * Alberta Structure-Export.csv: 28.0 + 28.0 + 11.9 m, and one span of 38.0 m; concrete piers
  * Google Street View, November 2020 and June 2026: pale concrete girders, wide concrete wall piers, two-rail railing, raised median with lamps
Assumed (flagged): girder count and depth, abutment stations within about 2 m.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z424", "Baseline Road over CN"
DATUM = 666.00
F = "Z424-baseline-road-cn"
LAT0, LON0 = 53.5411, -113.3803
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z424-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z424_baseline_road_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 12.0  # no first returns (vehicles, trains) in the approach levels

APP_LIFT = 0.3  # patches of ground showed (2026-12-29)

CHAINS = {
    "E": dict(
        ways=[480407161, 32829990, 32832888, 32831487, 32830335],
        far=12.0,
        app=(150.0, 150.0),
    ),
    "W": dict(
        ways=[32831651, 32832435, 32833767, 32833353, 480407158],
        far=12.0,
        app=(150.0, 150.0),
    ),
}
YH = {"under": [1092932403]}
RAIL = [23426775, 1333218339, 37844469, 1535105349]
DECKS = [
    dict(name='Es', ab='78595-1', chain='E', way=32829990, a0=2.0, skew=0.0, spans=(38.0,), wd=18.1, t=(-11.6, 6.5), n=7, cols=[-9.0, 0.0, 5.0], gsw='CONC', dmax=1.5, clr=5.0, lamps=0.0, level=(9.6, 10.9), bare=(1,), inner=0, lanes=3, carriage=11.1),
    dict(name='Ws', ab='78595-1', chain='W', way=32833353, twin='Es', skew=0.0, spans=(38.0,), wd=18.1, t=(-11.7, 6.5), n=7, cols=[-9.0, 0.0, 5.0], gsw='CONC', dmax=1.5, clr=5.0, lamps=0.0, level=(10.9, 9.5), bare=(1,), inner=0, lanes=3, carriage=11.1),
    dict(name='Ec', ab='77288-1', chain='E', way=32831487, a0=1.5, skew="road", spans=(28.0, 28.0, 11.9), wd=18.1, t=(-11.6, 6.5), n=7, cols=[-9.0, 0.0, 5.0], wall=(0.45, 0.6, 1.0), gsw='CONC', dmax=1.5, clr=5.0, lamps=0.0, level=(12.2, 12.4), bare=(1,), inner=0, lanes=3, carriage=11.1),
    dict(name='Wc', ab='77288-1', chain='W', way=32832435, twin='Ec', skew="road", spans=(28.0, 28.0, 11.9), wd=18.1, t=(-11.7, 6.5), n=7, cols=[-9.0, 0.0, 5.0], wall=(0.45, 0.6, 1.0), gsw='CONC', dmax=1.5, clr=5.0, lamps=0.0, level=(12.4, 12.15), bare=(1,), inner=0, lanes=3, carriage=11.1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The raised median across both bridges, with its lamps."""
    roads, lay = LAST
    ax = roads["E"]["ax"]
    for n in ("Es", "Ec"):
        L, d = lay[n], [x for x in DECKS if x["name"] == n][0]
        y = lambda s, d=d, b=L["base"]: d["ydeck"](s - b)
        ribbon(
            m,
            ax,
            L["a0"],
            L["a1"],
            5.2,
            7.9,
            lambda s: y(s) - 0.05,
            lambda s: y(s) + 0.3,
            CONC,
            step=12.0,
        )
        s = (L["a0"] + L["a1"]) / 2
        e, nn = ax.en(s, 6.55)
        for sg in (1, -1):
            lamp(m, e, nn, y(s) + 0.3, 11.0, 2.5, 0.0, sg)


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
