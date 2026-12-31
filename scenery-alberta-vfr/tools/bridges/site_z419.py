"""Z419 Main Street, Ardrossan: a 12 m slab bridge over the creek in Ardrossan (2025)

Sourced (docs/edmonton-bridges/reference/Z419-ardrossan-main-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; road level: 2018 LiDAR (of the 1960 bridge before it; the road is taken to be at the same level);
  * Alberta Structure-Export.csv (07859-2): one 12 m slab span, 8.94 m clear roadway;
  * Google Street View, May 2026: walk on the northwest side behind a galvanized guardrail, black fence outside it, no lines on the road.
Assumed (flagged): slab depth, walk width, square ends.
"""

import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z419", "Main Street, Ardrossan"
DATUM = 703.00
F = "Z419-ardrossan-main-street"
LAT0, LON0 = 53.5528, -113.1407
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z419-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z419_ardrossan_main_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 160.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 9.4
APPROACH_T = False
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(ways=[31880924, 31882967, 31881009], far=9.4, app=(20.0, 20.0)),
}
YH = {"under": [174536439]}
RAIL = []
DECKS = [
    dict(name='R', ab='07859-2', chain='R', way=31882967, a0=-2.3, skew=0.0, spans=(12.0,), wd=12.4, t=(-4.9, 7.5), wap=9.4, n=4, cols=[], gsw='CONCD', dmax=0.5, clr=1.0, lamps=0.0, level=(3.45, 3.45), lanes=1, carriage=11.8, inner=0, sidewalk=1, sidewalk_w=2.6),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _guardrail(m):
    """The guardrail between the road and the walk, carried 8 m past each end."""
    roads, lay = LAST
    L, ax = lay["R"], roads["R"]["ax"]
    s0, s1, y = L["a0"] - 8.0, L["a1"] + 8.0, 3.45
    ribbon(
        m,
        ax,
        s0,
        s1,
        4.5,
        4.58,
        lambda s: y + 0.45,
        lambda s: y + 0.8,
        RAILSTEEL,
        step=12.0,
        caps=True,
    )
    for i in range(15):
        s = s0 + 0.1 + (s1 - s0 - 0.2) * i / 14
        beam(
            m, ax.p3(s, 4.68, y - 0.1), ax.p3(s, 4.68, y + 0.78), 0.12, 0.12, RAILSTEEL
        )


def build():
    out = interchange.build(THIS)
    _guardrail(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
