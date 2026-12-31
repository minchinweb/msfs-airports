"""Z466 CN over the Sturgeon River, Villeneuve: the CN Sangudo Subdivision over Highway 633, Range Road 263 and the Sturgeon River (Alberta 79008-1, 1980)

Sourced (docs/edmonton-bridges/reference/Z466-cn-sturgeon-river-villeneuve NOTES.md, geometry.json):
  * plan: OSM; track level, deck width and ends: 2018 LiDAR
  * Google Street View, June 2026 and May 2012: a brown through plate girder span over the road on two flared concrete piers, a short deck girder span west of it, and a black timber trestle with one deck girder span over the river
  * satellite view and photo bearings: road girder from about 19 to 51 m, river girder from about 81.5 to 101.5 m along the bridge
Assumed (flagged): bent count and spacing (Alberta lists 28 spans but only the first five lengths), girder depths, member sizes.
"""

import sys

from bridgelib import *
import interchange
from railspan import girders
from trestle import timber_deck


def _deck(m, ax, y, lo, hi, d, piers, pg, ground):
    """Deck girders, the through girders over the road, trestle, river girders, trestle."""
    p1, p2, r0, r1 = piers[0], piers[1], piers[9], piers[10]
    girders(m, ax, 0.0, p1, y, lo + 0.2, hi - 0.2, 1.2, BRONZE)
    girders(m, ax, r0, r1, y, lo + 0.2, hi - 0.2, 1.9, BRONZE)
    ribbon(
        m, ax, p1, p2, -2.35, 2.35, lambda s: y(s) - 0.3, y, TIMBER, step=12.0
    )  # floor and track between the through girders
    interchange._track(m, ax, p1, p2, y, (0.0,))
    for t in (-2.55, 2.55):
        ribbon(
            m,
            ax,
            p1,
            p2,
            t - 0.06,
            t + 0.06,
            lambda s: y(s) - 1.2,
            lambda s: y(s) + 1.6,
            BRONZE,
            step=12.0,
            caps=True,
        )
        for u in (1.6, -1.25):
            ribbon(
                m,
                ax,
                p1,
                p2,
                t - 0.2,
                t + 0.2,
                lambda s, u=u: y(s) + u,
                lambda s, u=u: y(s) + u + 0.06,
                BRONZE,
                step=12.0,
                caps=True,
            )
    for i in range(8):  # floor beams
        q = p1 + 0.4 + (p2 - p1 - 0.8) * i / 7
        beam(
            m,
            ax.p3(q, -2.45, y(q) - 0.75),
            ax.p3(q, 2.45, y(q) - 0.75),
            0.3,
            0.8,
            BRONZE,
        )
    for q, g in zip((p1, p2), pg):  # shaft and flared head
        prism(
            m,
            nose_plan(ax, q, 0.0, 0.7, 1.7, 0.0, (False, False)),
            g - 0.6,
            y(q) - 3.6,
            GREY,
        )
        frustum(
            m,
            nose_plan(ax, q, 0.0, 0.7, 1.7, 0.0, (False, False)),
            nose_plan(ax, q, 0.0, 1.1, 3.1, 0.0, (False, False)),
            y(q) - 3.6,
            y(q) - 2.5,
            CONC,
        )
        prism(
            m,
            nose_plan(ax, q, 0.0, 1.1, 3.1, 0.0, (False, False)),
            y(q) - 2.5,
            y(q) - 1.55,
            CONC,
        )
    for a, b, bents in ((p2, r0, range(2, 10)), (r1, ax.L, range(10, len(piers)))):
        sub = Axis([ax.en(a, 0.0), ax.en(b, 0.0)])
        near = [min(max(piers[i] - a, 0.5), b - a - 0.5) for i in bents]
        timber_deck(
            m,
            sub,
            lambda s, a=a: y(s + a),
            lo,
            hi,
            dict(d, timber=dict(refuge=a == p2)),
            near,
            [pg[i] for i in bents],
            lambda s, a=a: y(s + a),
        )
    ribbon(m, ax, -1.6, 0.0, lo - 0.8, hi + 0.8, y(0) - 4.0, y(0) - 0.02, CONC)


CODE, TITLE = "Z466", "CN over the Sturgeon River, Villeneuve"
DATUM = 656.00
F = "Z466-cn-sturgeon-river-villeneuve"
LAT0, LON0 = 53.6576, -113.7618
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z466-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z466_cn_sturgeon_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 230.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[96753254, 365161330, 96753061],
        far=5.4,
        rail=(0.0,),
        off=0.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', ab='79008-1', chain='R', way=365161330, a0=0.3, skew=0.0, spans=(19.0, 31.7, *[3.8125] * 8, 20.0, *[3.64] * 15), over=[(35.0, 6.0), (93.0, 5.0)], wd=4.6, n=2, cols=[], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(13.4, 13.15, 13.05), rail=(0.0,), lanes=1, draw=_deck),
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
