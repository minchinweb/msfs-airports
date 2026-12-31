"""R304 Groat Bridge (Groat Road over the North Saskatchewan, 1955, new superstructure 2018-20): seven spans on six wall piers.

Sourced (docs/edmonton-bridges/reference/R304-groat, HANDOFF-T2.md): spans 33.5 / 5 x 44.5 / 33.5 m and the 9 degree skew (Alberta
74030-1); joints, barriers, path, lanes and lamps from the current Esri aerial, rectified on the bridge axis (the piers in the 2019 aerial
and the lamps stand on the same spans); deck level from the 2018 LiDAR of the old deck; haunched weathering-steel girders (Graham, DIALOG).
Scaled from the September 2026 photograph: girder depth, 1.3 m at mid-span and 2.4 m at the piers.  Assumed (flagged): the new deck keeps the old level, girder count, pier plan size.
"""

import sys

from bridgelib import *
import groat
from groat import Deck, line, way

CODE, TITLE = "R304", "Groat Bridge"
MODEL = "br_r304_groat"
DATUM = 616.31
F = "R304-groat"
CORE = [(53.535630, -113.539732), (53.538022, -113.537946)]  # the rectified line
SPANS = [33.5] + [44.5] * 5 + [33.5]
A0, K = 2.2, 0.155  # south joint on the axis, skew
SLAB = 0.3
BANDS = [
    -10.7,
    (-10.35, 1.05, CONC),  # east parapet
    (-6.05, 0.12, CONC),  # path, 4.3 m
    (-5.6, 0.95, CONC),  # barrier
    (1.95, 0.0, ASPHALT),
    (2.6, 0.95, CONC),  # median barrier
    (10.4, 0.0, ASPHALT),
    (10.9, 0.95, CONC),  # west parapet
]


def build():
    fr = Frame(53.536826, -113.538839)
    ax, z = line(fr, CORE, way(F, 944417265), way(F, 25601763, 25601730))
    y = lambda s: 632.0 - DATUM - 0.6 * ((s - z - 147.0) / 145.0) ** 2 if abs(s - z - 147.0) < 165 else 632.0 - DATUM - 0.777  # fmt: skip
    s0 = z + A0
    s1 = s0 + sum(SPANS)
    sup = [s0]
    for v in SPANS:
        sup.append(sup[-1] + v)
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1, k=K)

    def depth(s):
        q = min(abs(s - p) for p in sup[1:-1])
        return 1.3 + 1.1 * max(0.0, 1 - q / 16.0) ** 2

    a, b = s0 - 18.0, s1 + 16.0  # the barriers run on over the approach slabs
    d.sweep(BANDS, a, b, SLAB)
    d.slab(-10.7, 10.9, SLAB)
    d.girders([-9.2 + i * 18.6 / 6 for i in range(7)], depth, SLAB, RUST, flange=0.3)
    for e in (0, 1):
        d.abutment(e, -10.7, 10.9, SLAB)
    lead = [-10.4, (-6.0, 0.12, CONC), (1.9, 0.0, ASPHALT), (2.6, 0.3, CONC), (10.6, 0.0, ASPHALT)]  # fmt: skip
    d.lead(lead, a, a - 30.0)
    d.lead(lead, b, b + 30.0)
    for i, p in enumerate(sup[1:-1]):
        wet = i in (1, 2, 3)
        # three of the piers have a new collar at the base (Graham; which three is not published)
        d.wall_pier(p, -8.0, 8.2, SLAB, depth(p), 1.05, 1.4, foot=-3.0 if i < 5 else None, collar=1.2 if wet else 0.0)  # fmt: skip
        d.lamp(p, 2.27, 1, 0.9)
        d.lamp(p, 2.27, -1, 0.9)
    for t in (1.65, 2.9):
        d.paint(t, YELLOWR, a, b)
    for t in (-5.2, 10.05):
        d.paint(t, WHITE, a, b)
    for t in (-1.8, 6.6):
        d.dashes(t, a, b)
    d.rail(-10.52, 1.05, 0.35, a, b, sw=DARK, rails=1)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
