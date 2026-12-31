"""Z471 CN over Crozier Avenue: the CN Westlock Subdivision over Crozier Avenue, a concrete arch under the fill

Sourced (docs/edmonton-bridges/reference/Z471-cn-crozier-avenue NOTES.md, geometry.json):
  * plan: OSM, moved 0.8 m sideways to the line the LiDAR shows; track level, deck width and ends: 1 m LiDAR
  * Google Street View, April 2026: one concrete arch about 11 m wide and 5 m high, block retaining walls in steps on both sides
Assumed (flagged): arch curve, barrel length 22 m (from the satellite view), wing wall lengths. There is no Alberta record.
"""

import math
import sys

from bridgelib import *
import interchange


def _arch(m, ax, y, lo, hi, d, piers, pg, ground):
    """A concrete arch under the fill: barrel, portal walls with stepped wings, grass slopes up to the track."""
    c, road, half, rise, T, top = (
        ax.L / 2,
        663.0 - DATUM,
        5.45,
        4.8,
        11.0,
        668.4 - DATUM,
    )
    ribbon(m, ax, 0, ax.L, lo, hi, lambda s: y(s) - 1.0, y, BALLAST, step=12.0)
    interchange._track(m, ax, 0, ax.L, y, (0.0,))
    n = 16
    P = [
        (
            c - half * math.cos(math.pi * i / n),
            road - 0.5 if i in (0, n) else road + rise * math.sin(math.pi * i / n),
        )
        for i in range(n + 1)
    ]
    for (a, ya), (b, yb) in zip(P, P[1:]):
        q = ((a + b) / 2, (ya + yb) / 2)
        out = ax.p3(q[0] + (q[0] - c), 0.0, q[1] + (q[1] - road) + 0.2)
        m.poly(
            [ax.p3(a, -T, ya), ax.p3(b, -T, yb), ax.p3(b, T, yb), ax.p3(a, T, ya)],
            CONC,
            out,
        )
        for sg in (1, -1):
            m.poly(
                [
                    ax.p3(a, sg * T, ya),
                    ax.p3(b, sg * T, yb),
                    ax.p3(b, sg * T, top),
                    ax.p3(a, sg * T, top),
                ],
                CONC,
                ax.p3(q[0], 0.0, q[1]),
            )
    for sg in (1, -1):
        t0, t1 = sorted((sg * T, sg * (T - 0.4)))
        for a, b, h in (
            (0.0, c - half, top),
            (c + half, ax.L, top),
            (-4.0, 0.0, road + 3.9),
            (ax.L, ax.L + 4.0, road + 3.9),
            (-7.0, -4.0, road + 2.6),
            (ax.L + 4.0, ax.L + 7.0, road + 2.6),
        ):
            ribbon(m, ax, a, b, t0, t1, road - 1.0, h, GREY)
        e = hi if sg > 0 else lo
        inner = ax.p3(c, sg * 7.0, road)
        m.poly(
            [
                ax.p3(0.06, e, y(0) - 0.3),
                ax.p3(ax.L - 0.06, e, y(ax.L) - 0.3),
                ax.p3(ax.L - 0.06, sg * T, top),
                ax.p3(0.06, sg * T, top),
            ],
            GRASS,
            inner,
        )
        for s in (0.06, ax.L - 0.06):  # ends of the earth over the arch
            m.poly(
                [
                    ax.p3(s, e, y(s) - 0.3),
                    ax.p3(s, sg * T, top),
                    ax.p3(s, sg * T, road + 1.0),
                    ax.p3(s, e, road + 1.0),
                ],
                GRASS,
                inner,
            )


CODE, TITLE = "Z471", "CN over Crozier Avenue"
DATUM = 661.00
F = "Z471-cn-crozier-avenue"
LAT0, LON0 = 53.687, -113.533
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z471-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z471_cn_crozier_avenue"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 90.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "R": dict(
        ways=[37808339, 37808342, 37808341],
        far=5.4,
        rail=(0.0,),
        off=0.8,
        app=(60.0, 60.0),
    ),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='R', chain='R', way=37808342, a0=1.9, spans=(14.60,), t=(-4.2, 4.2), wd=8.4, level=(8.9, 8.87), rail=(0.0,), lamps=0.0, lanes=1, ab='', skew=0.0, n=2, cols=[], gsw='CONC', dmax=1.0, clr=0.5, over=[(9.2, 4.0)], draw=_arch),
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
