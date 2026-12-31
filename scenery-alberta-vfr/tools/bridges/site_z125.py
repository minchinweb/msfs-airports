"""Z125 Wellington Bridge (102 Avenue over the Groat ravine): the clear-span girder bridge due at the end of 2026, not the 1932 arch.

Sourced (docs/edmonton-bridges/reference/Z125-wellington, HANDOFF-T2.md): line from OSM; deck level from the 2018 LiDAR of the old bridge;
one clear span, no piers, four lanes, 4.2 m path on the north, 2.8 m sidewalk on the south, barriers, handrails and decorative lights (City).
Assumed (flagged): NO drawing of the built bridge is public.  The 56 m span (4 m beyond each end of the old 47 m arch), steel rather than NU2400 girders,
their count and depth, the overall width and the lamp design are placeholders until photographs or drawings exist.
"""

import sys

from bridgelib import *
import groat
from groat import Deck, line, way

CODE, TITLE = "Z125", "Wellington Bridge"
MODEL = "br_z125_wellington"
DATUM = 653.0
F = "Z125-wellington"
SLAB = 0.3
S0, S1 = 4.1, 60.1  # assumed; the old deck joints were at 8.4 and 55.8
BANDS = [
    -10.7,
    (-10.4, 0.2, CONC),
    (-7.5, 0.15, CONC),  # south walk
    (-7.1, 0.85, CONC),
    (6.9, 0.0, ASPHALT),
    (7.3, 0.85, CONC),
    (11.5, 0.15, CONC),  # north path
    (11.8, 0.2, CONC),
]


def build():
    fr = Frame(53.543048, -113.548035)
    ax, z = line(fr, way(F, 37749246))
    y = lambda s: 664.38 - DATUM
    s0, s1 = z + S0, z + S1
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1)
    d.sweep(BANDS, s0 - 4.0, s1 + 4.0, SLAB)
    d.slab(-10.7, 11.8, SLAB)
    d.girders([-9.2 + i * 19.5 / 6 for i in range(7)], 2.3, SLAB, RUST, flange=0.35)
    for e in (0, 1):
        d.abutment(e, -10.7, 11.8, SLAB, inset=0.05)
    lead = [-10.5, (-7.3, 0.15, CONC), (7.1, 0.0, ASPHALT), (11.6, 0.15, CONC)]
    d.lead(lead, s0 - 4.0, s0 - 24.0)
    d.lead(lead, s1 + 4.0, s1 + 24.0)
    a, b = s0 - 4.0, s1 + 4.0
    d.paint(-0.1, YELLOWR, a, b)
    for t in (-3.5, 3.3):
        d.dashes(t, a, b)
    for t in (-10.55, 11.65):
        d.rail(t, 0.2, 1.2, a, b, sw=DARK, rails=3)
    for i in range(4):  # decorative lights on both barriers
        s = s0 + 5.0 + i * (s1 - s0 - 10.0) / 3
        d.lamp(s, -7.3, 1, 0.8, h=5.5, arm=0.9)
        d.lamp(s, 7.1, -1, 0.8, h=5.5, arm=0.9)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
