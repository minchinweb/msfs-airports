"""Z418 CN over Township Road 530: the two tracks of the CN Wainwright Subdivision over Township Road 530 (Baseline Road), on two different bridges

Sourced (docs/edmonton-bridges/reference/Z418-cn-township-road-530 NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; track levels and deck edges: 2018 LiDAR (a train stood on the northeast track, so its level is the bare track at each end);
  * Google Street View, May 2026: abutment and pier stations; southwest bridge: rusty through plate girders over the road, steel
    deck girders beside it, concrete caps on steel piles; northeast bridge: pale concrete girder deck on one round column per pier.
Assumed (flagged): girder count and depth below the track, pile count, column size, 4:1 slopes. There is no Alberta record of the railway bridges.
"""

import json
import sys

from bridgelib import *
import interchange
from t2lib import *

CODE, TITLE = "Z418", "CN over Township Road 530"
DATUM = 712.00
F = "Z418-cn-township-road-530"
LAT0, LON0 = 53.5415, -113.1314
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z418-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z418_cn_township_road_530"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 320.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "SW": dict(
        ways=[234433663, 234433664, 234433651], far=6.4, rail=(0.0,), app=(90.0, 90.0)
    ),
    "NE": dict(
        ways=[497129545, 174575865, 51536488], far=6.4, rail=(0.0,), app=(90.0, 90.0)
    ),
}
YH = {"under": [382966434]}
RAIL = []
DECKS = [
    dict(name='SW', ab='', chain='SW', way=234433664, a0=4.5, skew=0.0, spans=(9.0, 22.3, 14.2), wd=6.0, t=(-3.0, 3.0), n=4, cols=[-1.8, 1.8], shafts=(0.3, []), gsw='RUST', dmax=1.15, clr=4.5, lamps=0.0, level=(6.5, 6.4), rail=(0.0,), lanes=1),
    dict(name='NE', ab='', chain='NE', way=174575865, a0=4.0, skew=0.0, spans=(14.7, 17.8, 14.7), wd=5.8, t=(-3.3, 2.5), n=3, cols=[-0.4], shafts=(0.3, []), gsw='CONC', dmax=1.35, clr=4.4, lamps=0.0, level=(6.5, 6.4), rail=(0.0,), lanes=1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _piers(m):
    """The through girders and capped steel piles of the southwest bridge, and the round columns of the northeast one."""
    roads, lay = LAST
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))["bridges"]
    for d in DECKS:
        L, ax = lay[d["name"]], roads[d["chain"]]["ax"]
        for q, g in zip(L["piers"], smp[d["name"]]["pier_ground"]):
            s, top, foot = L["base"] + q, d["ydeck"](q) - 0.42 - d["dmax"], g - 0.4
            if d["name"] == "NE":
                x, z = ax.en(s, -0.4)
                cyl(m, x, z, 0.75, 0.75, foot, top + 0.15, CONC, n=16)
                continue
            prism(
                m,
                nose_plan(ax, s, 0.0, 0.7, 3.6, 0.0, (False, False)),
                top - 1.4,
                top,
                CONC,
            )
            for t in (-3.0, -1.5, 0.0, 1.5, 3.0):
                beam(m, ax.p3(s, t, foot), ax.p3(s, t, top - 1.35), 0.4, 0.4, BLACKST)
            for a, b in ((-3.0, 0.0), (3.0, 0.0)):
                beam(
                    m,
                    ax.p3(s + 0.25, a, foot + 0.6),
                    ax.p3(s + 0.25, b, top - 1.5),
                    0.15,
                    0.15,
                    BLACKST,
                )
        if d["name"] == "SW":
            y = lambda s, d=d, b=L["base"]: d["ydeck"](s - b)
            s0, s1 = (L["base"] + q for q in L["piers"])
            for t in (-3.35, 3.05):
                ribbon(
                    m,
                    ax,
                    s0,
                    s1,
                    t + 0.1,
                    t + 0.2,
                    lambda s: y(s) - 1.5,
                    lambda s: y(s) + 0.9,
                    RUST,
                    step=12.0,
                    caps=True,
                )
                for h in (-1.56, 0.9):
                    ribbon(
                        m,
                        ax,
                        s0,
                        s1,
                        t,
                        t + 0.3,
                        lambda s, h=h: y(s) + h,
                        lambda s, h=h: y(s) + h + 0.06,
                        RUST,
                        step=12.0,
                        caps=True,
                    )


def build():
    out = interchange.build(THIS)
    _piers(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
