"""T133 Stony Plain Road over Groat Road (2023-24): one integral steel span carrying two Valley Line West tracks between single lanes.

Sourced (docs/edmonton-bridges/reference/T133-stony-plain, HANDOFF-T2.md): deck, abutment lines (47.7 m apart on the axis), barriers, track
slab, walks and lamps from the current Esri aerial, rectified on the line midway between the OSM tracks; the EIA has the span about 8 m
shorter than the old three spans of 18.6 m, which gives the same 47.8 m; the level is that of the old road, which the EIA says is kept (2018 LiDAR); steel
haunched girders on integral abutments, clearance 6 m or more (EIA, project agreement).
Assumed (flagged): girder count and depth.  The overhead line is not drawn (its poles were not up in the aerial).
"""

import sys

from bridgelib import *
import groat
from groat import Deck, line, way
from interchange import _track

CODE, TITLE = "T133", "Stony Plain Road / Groat Road"
MODEL = "br_t133_stony_plain"
DATUM = 656.2
F = "T133-stony-plain"
SLAB = 0.3
S0, S1 = 10.3, 58.0
BANDS = [
    -13.9,
    (-13.6, 0.3, CONC),
    (-9.4, 0.15, CONC),  # south path
    (-8.7, 0.85, CONC),
    (-5.0, 0.0, ASPHALT),
    (-4.4, 0.85, CONC),
    (4.4, 0.0, CONCD),  # track slab
    (5.1, 0.85, CONC),
    (9.1, 0.0, ASPHALT),
    (9.8, 0.85, CONC),
    (13.3, 0.15, CONC),  # north walk
    (13.6, 0.3, CONC),
]
# the inner railing on the north walk swings out around the lamp and lookout
WANDER = profile([(-9, 11.2), (11, 11.4), (14, 12.5), (18, 12.8), (24, 11.5), (44, 11.4), (46.5, 13.0)])  # fmt: skip


def build():
    fr = Frame(53.547849, -113.545925)
    A, B = way(F, 1160377622), way(F, -1222393198)
    core = mid_axis(fr, A, B)
    ax, z = line(fr, [fr.ll(*p) for p in core.p], way(F, 1160377620)[-6:], way(F, 1221236007)[:12])  # fmt: skip
    lev = profile([(-30, 665.95), (-10, 665.72), (0, 665.6), (15, 665.5), (55, 665.55), (70, 665.62), (90, 665.8)])  # fmt: skip
    y = lambda s: lev(s - z) - DATUM
    s0, s1 = z + S0, z + S1
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1, k=-0.30, k1=-0.45)
    d.sweep(BANDS, s0 - 5.0, s1 + 5.0, SLAB)
    d.slab(-13.9, 13.6, SLAB)

    def depth(s):
        return 1.6 + 0.6 * max(0.0, 1 - min(s - s0, s1 - s) / 14.0) ** 2

    d.girders([-12.4 + i * 24.6 / 8 for i in range(9)], depth, SLAB, RUST, flange=0.35)
    for e in (0, 1):
        d.abutment(e, -13.9, 13.6, SLAB, inset=0.05)
    a, b = s0 - 5.0, s1 + 5.0
    lead = [-13.7, (-9.0, 0.15, CONC), (-4.7, 0.0, ASPHALT), (4.7, 0.1, CONCD), (9.4, 0.0, ASPHALT), (13.4, 0.15, CONC)]  # fmt: skip
    d.lead(lead, a, a - 22.0)
    d.lead(lead, b, b + 22.0)
    _track(m, d.ax, a, b, y, (-2.7, 2.7))
    d.rail(-13.75, 0.3, 1.2, a, b)
    d.rail(13.45, 0.3, 1.2, a, b)
    d.rail(-9.05, 0.85, 0.5, a, b, rails=1)
    d.rail(9.45, 0.85, 0.5, a, b, rails=1)
    d.rail(-11.0, 0.15, 1.1, z + 27.0, b, rails=2)
    d.rail(lambda s: WANDER(s - z), 0.15, 1.1, z + 6.0, z + 46.0, rails=2, step=3.0)
    for s, t, sg in ((17.0, 10.3, -1), (51.5, 10.3, -1), (17.5, -9.9, 1), (52.0, -9.9, 1)):  # fmt: skip
        d.lamp(z + s, t, sg, 0.1)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
