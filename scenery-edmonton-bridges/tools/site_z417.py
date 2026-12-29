"""Z417 CN over Range Road 225: the CN Wainwright Subdivision over Range Road 225 and Oldman Creek, black plate girders on steel bents

Sourced (docs/edmonton-bridges/reference/Z417-cn-range-road-225 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; track level, deck edges, ends of the deck: 2018 LiDAR;
  * Google Street View, April 2026: stations of the four bents, two braced as a tower beside the creek; black steel girders and bents; handrail.
Assumed (flagged): girder count and depth, member sizes, 4:1 slopes. There is no Alberta record.
"""

import json
import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z417", "CN over Range Road 225"
DATUM = 684.00
F = "Z417-cn-range-road-225"
LAT0, LON0 = 53.5540, -113.2225
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z417-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z417_cn_range_road_225"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 300.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[51536488, 23661608, 23661609], far=6.4, rail=(0.0,), app=(90.0, 90.0)
    ),
}
YH = {"under": [1434333498]}
RAIL = []
DECKS = [
    dict(name='R', ab='', chain='R', way=23661608, a0=0.3, skew=0.0, spans=(9.1, 9.7, 7.4, 5.8, 7.3), wd=6.0, t=(-3.0, 3.0), n=2, cols=[-1.5, 1.5], shafts=(0.3, []), gsw='BLACKST', dmax=1.2, clr=4.5, lamps=0.0, rail=(0.0,), lanes=1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _bents(m):
    """Steel bents: two battered legs, a cap and cross bracing; the second and third are braced together as a tower."""
    roads, lay = LAST
    d, L = DECKS[0], lay["R"]
    ax = roads["R"]["ax"]
    pg = json.loads(SAMPLES.read_text(encoding="utf-8"))["bridges"]["R"]["pier_ground"]
    legs = []
    for q, g in zip(L["piers"], pg):
        s, top, foot = L["base"] + q, d["ydeck"](q) - 0.3 - 1.2, g - 0.4
        beam(m, ax.p3(s, -2.1, top - 0.2), ax.p3(s, 2.1, top - 0.2), 0.45, 0.4, BLACKST)
        bot = {t: ax.p3(s, t * 1.25, foot) for t in (-1.5, 1.5)}
        up = {t: ax.p3(s, t, top - 0.4) for t in (-1.5, 1.5)}
        for t in up:
            beam(m, bot[t], up[t], 0.4, 0.4, BLACKST)
            x, z = ax.en(s, t * 1.25)
            cyl(m, x, z, 0.5, 0.5, foot - 0.6, foot + 0.6, CONC, n=8)
        lo = lambda t, f=0.2, bot=bot, up=up: tuple(
            b + (u - b) * f for b, u in zip(bot[t], up[t])
        )
        beam(m, lo(-1.5), up[1.5], 0.16, 0.16, BLACKST)
        beam(m, lo(1.5), up[-1.5], 0.16, 0.16, BLACKST)
        legs.append((lo, up))
    (la, ua), (lb, ub) = legs[1], legs[2]
    for t in (-1.5, 1.5):
        beam(m, la(t), ub[t], 0.16, 0.16, BLACKST)
        beam(m, lb(t), ua[t], 0.16, 0.16, BLACKST)
        beam(m, la(t), lb(t), 0.2, 0.2, BLACKST)


def build():
    out = interchange.build(THIS)
    _bents(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
