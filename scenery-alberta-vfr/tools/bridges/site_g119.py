"""G119 Glenora Overpass (107 Avenue over Groat Road, Alberta 76536-1, 1967): three spans of precast concrete girders, 36.7 m wide.

Sourced (docs/edmonton-bridges/reference/G119-107-avenue, HANDOFF-T2.md): spans 18.3 / 30.8 / 18.3 m, 20 degree skew, 36.7 m overall and 31.1 m
clear (Alberta); joints, pier lines, walks, median and lanes from the 2019 aerial, which agree with those figures; deck level from the
2018 LiDAR; thin deck, multi-column piers and the open railing on the parapet from the street photographs.
Assumed (flagged): girder count and depth, column count and size.
"""

import sys

from bridgelib import *
import groat
from groat import Deck

CODE, TITLE = "G119", "107 Avenue / Groat Road"
MODEL = "br_g119_107_avenue"
DATUM = 661.4
F = "G119-107-avenue"
SLAB = 0.25
SPANS = (18.3, 30.8, 18.3)
A0, K = 3.0, -0.364
# the median widens at both ends of the aerial
MED_L = profile([(9.5, 0.6), (52, 0.6), (62, 2.1), (68, 2.1), (75, 0.6)])
MED_R = profile([(9.5, -0.4), (12, -1.9), (20, -2.3), (25, -0.8), (75, -0.6)])


def build():
    fr = Frame(53.5509835, -113.549755)
    ax = fr.axis([(53.5509835, -113.55096), (53.5509835, -113.54855)])
    z = ax.L / 2 - 40.1  # s = 0 of the measured line
    y = lambda s: 668.12 - 0.0040 * (s - z) - DATUM
    s0 = z + A0
    s1 = s0 + sum(SPANS)
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1, k=K)
    # offsets are read off the aerial square to the road; the section is skewed, so the station is shifted back
    ml = lambda s: MED_L(s - z)
    mr = lambda s: MED_R(s - z)
    a, b = s0 - 2.0, s1 + 2.0
    bands = [
        -18.2,
        (-17.9, 0.5, CONC),
        (-15.5, 0.15, CONC),  # south walk
        (mr, 0.0, ASPHALT),
        (ml, 0.18, CONC),  # median
        (16.0, 0.0, ASPHALT),
        (18.2, 0.15, CONC),  # north walk
        (18.5, 0.5, CONC),
    ]
    d.sweep(bands, a, b, SLAB, step=3.0)
    d.slab(-18.2, 18.5, SLAB)
    n = 15
    d.girders([-17.0 + i * 34.3 / (n - 1) for i in range(n)], 0.85, SLAB, CONC, web=0.28, flange=0.28, brace=15.4, step=12.0)  # fmt: skip
    for e in (0, 1):
        d.abutment(e, -18.2, 18.5, SLAB, inset=0.05)
    for s in (s0 + SPANS[0], s0 + SPANS[0] + SPANS[1]):
        d.bent(s, [-16.0 + i * 32.3 / 6 for i in range(7)], 0.42, SLAB, 0.85, cap=(0.5, 0.75))  # fmt: skip
    lead = [-18.0, (-15.6, 0.15, CONC), (16.1, 0.0, ASPHALT), (18.3, 0.15, CONC)]
    d.lead(lead, a, a - 18.0, fade=10.0)
    d.lead(lead, b, b + 18.0, fade=10.0)
    for t in (-11.4, -7.8, -4.2, 4.2, 7.9, 11.6):
        d.dashes(t, a, b)
    d.rail(-18.05, 0.5, 0.75, a, b, rails=2)
    d.rail(18.35, 0.5, 0.75, a, b, rails=2)
    for t in (-15.75, 16.2):
        d.rail(t, 0.15, 0.7, a, b, rails=2)
    d.lamp(z + 28.4 + 0.364 * 18, 17.9, -1, 0.15)
    d.lamp(z + 42.0 - 0.364 * 18, -17.6, 1, 0.15)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
