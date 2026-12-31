"""Z442 Highway 13 over CPKC, Bittern Lake (Alberta 76720-1, 1977).

Sourced (docs/edmonton-bridges/reference/Z442-highway-13-bittern-lake): plan from OSM; Alberta Structure-Export.csv: three rolled-beam spans of
15.2 + 18.3 + 18.3 m, 33 degrees of skew, 13.4 m clear roadway, concrete caps on steel piles; Google Street View, viewed 2026-12-27: two lanes with wide
shoulders, concrete curbs, two-rail railing on posts.
Assumed (flagged): the 15.2 m span at the west end, girder depth, pile count.  There is no LiDAR here: the model stands on the sim's own ground on
the west approach (gen_bridges.ON_GROUND), and the deck rises 0.35 m to the east, as the ground does (measured in the sim, 2026-12-29).
"""

import math

from bridgelib import *
from interchange import _skew_deck
from t2lib import girder_deck

F = "Z442-highway-13-bittern-lake"


def build():
    A, B = find_way(F, 64300793)
    fr = Frame(*A)
    ax = fr.axis([A, B])
    lat, lon = fr.ll(*ax.en(-10.0))
    fr = Frame(lat, lon)
    ax = fr.axis([A, B])
    # the track runs southwest to northeast under a road heading east-southeast: joints and piers follow it
    k = math.tan(math.radians(33.0))
    d = dict(wd=14.3, t=(-7.15, 7.15))
    y = lambda s: 0.25 + 0.35 * max(0.0, min(1.0, s / 51.8))
    sub = _skew_deck(ax, k, y, d)
    m, L = BMesh(), 51.8
    girder_deck(
        m,
        sub,
        0.0,
        L,
        y,
        -7.15,
        7.15,
        lambda s: -1.0,
        n_girders=8,
        depth=0.85,
        slab=0.25,
        inner=0,
        carriage=7.4,
        lanes=2,
        lamp_step=0.0,
        girder_sw=RUST,
    )
    for q in (15.2, 33.5):
        prism(
            m, nose_plan(sub, q, 0.0, 0.5, 6.6, 0.0, (False, False)), -2.2, -1.15, CONC
        )
        for i in range(7):
            t = -6.0 + 2.0 * i
            beam(m, sub.p3(q, t, -10.0), sub.p3(q, t, -2.15), 0.35, 0.35, RUST)
    return dict(
        code="Z442",
        title="Highway 13 over CPKC, Bittern Lake",
        lat0=lat,
        lon0=lon,
        alt=760.0,
        parts=[("br_z442_highway_13_bittern_lake", m)],
        frame=fr,
        axis=ax,
        views=[("a", 205.0, 25.0), ("b", 120.0, 40.0)],
        preview=dict(span=110.0, water=False),
    )
