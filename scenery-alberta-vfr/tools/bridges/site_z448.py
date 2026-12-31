"""Z448 Highway 13 over CPKC, Wetaskiwin: a two-lane highway over the CPKC track (Alberta 76719-1, 1980).

Sourced (docs/edmonton-bridges/reference/Z448-highway-13-wetaskiwin): plan from OSM; Alberta Structure-Export.csv: 19.8 + 21.3 + 19.8 m, 35 degrees
of skew, 14.9 m wide, concrete caps on steel piles; satellite view, viewed 2026-12-27: joint lines and both deck ends; Google Street View, May 2026:
two lanes with wide shoulders, metal railing.
Assumed (flagged): girder type and depth, pile count.  There is no LiDAR here: the model stands on the sim's own ground on the west approach
(gen_bridges.ON_GROUND), and the deck is level.
"""

import math

from bridgelib import *
from interchange import _skew_deck
from t2lib import girder_deck

F = "Z448-highway-13-wetaskiwin"


def build():
    A, B = find_way(F, 64297469)
    fr = Frame(*A)
    ax = fr.axis([A, B])
    lat, lon = fr.ll(*ax.en(8.1))
    fr = Frame(lat, lon)
    ax = fr.axis([A, B])
    ax = Axis([ax.en(18.1), ax.en(79.0)])  # the deck: the OSM line runs past it
    # the track runs northwest to southeast under a road heading east: joints and piers follow it
    k = -math.tan(math.radians(35.0))
    d = dict(wd=14.9, t=(-7.45, 7.45))
    sub = _skew_deck(ax, k, lambda s: 0.1, d)
    m, L, y = BMesh(), 60.9, lambda s: 0.1
    girder_deck(
        m,
        sub,
        0.0,
        L,
        y,
        -7.45,
        7.45,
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
    for q in (19.8, 41.1):
        prism(
            m, nose_plan(sub, q, 0.0, 0.5, 6.6, 0.0, (False, False)), -2.2, -1.15, CONC
        )
        for i in range(7):
            t = -6.0 + 2.0 * i
            beam(m, sub.p3(q, t, -10.0), sub.p3(q, t, -2.15), 0.35, 0.35, RUST)
    return dict(
        code="Z448",
        title="Highway 13 over CPKC, Wetaskiwin",
        lat0=lat,
        lon0=lon,
        alt=760.0,
        parts=[("br_z448_highway_13_wetaskiwin", m)],
        frame=fr,
        axis=ax,
        views=[("a", 205.0, 25.0), ("b", 120.0, 40.0)],
        preview=dict(span=110.0, water=False),
    )
