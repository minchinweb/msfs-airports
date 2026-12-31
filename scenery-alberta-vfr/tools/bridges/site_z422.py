"""Z422 Range Road 231 over CN: the 2024 road bridge that carries Range Road 231 over the two CN tracks (Alberta 85425-1)

Sourced (docs/edmonton-bridges/reference/Z422-cn-range-road-231 NOTES.md, geometry.json):
  * plan: OSM; ground and track level: 2018 LiDAR, flown before the bridge was built
  * Alberta Structure-Export.csv: one precast concrete span of 28.0 m, 14.7 m clear roadway
  * satellite view and Google Street View, April 2026: deck edges, separate path on the east side, retaining walls beside the tracks, concrete barriers with a steel railing, road level about 685.5 m 33 m south of the bridge
Assumed (flagged): deck level (7.1 m over the rails), girder depth, the shape of both embankments, which the 2018 LiDAR does not have.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z422", "Range Road 231 over CN"
DATUM = 670.00
F = "Z422-cn-range-road-231"
LAT0, LON0 = 53.5745, -113.2686
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z422-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z422_range_road_231_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 215.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[
            -1572464309,
            -1572464310,
            -32834187,
            -1572464308,
            1255115077,
            1572464307,
            1320155917,
            1251031986,
            1258445135,
        ],
        far=11.5,
        slope=3.0,
        app=(240.0, 230.0),
    ),
}
YH = {"under": []}
RAIL = [23426614, 1308613068]
DECKS = [
    dict(name='R', ab='85425-1', chain='R', way=1251031986, a0=5.8, skew=0.0, spans=(28.0,), wd=19.9, t=(-13.2, 6.7), wap=17.0, n=7, cols=[], gsw='CONC', dmax=1.4, clr=7.0, lamps=0.0, level=(16.2, 16.3), lanes=3, carriage=13.6, t_c=-0.9, inner=1, sidewalk=-1, sidewalk_w=4.8),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The retaining walls beside the tracks: level with the bridge seat at the road, down to the ground at their ends."""
    roads, lay = LAST
    L, ax = lay["R"], roads["R"]["ax"]
    for s, sg, a, b in ((7.0, -1, -41.0, 50.0), (32.6, 1, -42.0, 52.0)):
        wax = Axis([ax.en(L["base"] + s, a), ax.en(L["base"] + s, b)])
        top = profile([(0.0, 7.6), (-a - 13.5, 14.5), (-a + 7.0, 14.5), (b - a, 7.6)])
        ribbon(m, wax, 0.0, wax.L, -0.25, 0.25, 6.0, top, CONC, step=6.0)


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
