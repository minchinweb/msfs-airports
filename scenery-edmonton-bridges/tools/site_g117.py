"""G117 102 Avenue over Groat Road (Alberta 02111-2, B408, 2016): one 83 m haunched steel span between 15.6 m concrete abutments.

Sourced (docs/edmonton-bridges/reference/G117-102-avenue, HANDOFF-T2.md): 113 m overall, 83 m steel span, 15.6 m integral abutments (design
paper; the joints on the aerial are 113.0 m apart); girders 4.2 m deep at the ends (ENR 2015); section from the current Esri
aerial (sidewalks, bike lane, curb, four lanes, barriers); deck level from the 2018 LiDAR; railing from the 2016 photograph.
Assumed (flagged): seven girder lines (seven girder sections were being placed in April 2015), 2.2 m depth at mid-span.
"""

import sys

from bridgelib import *
import groat
from groat import Deck, line, way

CODE, TITLE = "G117", "102 Avenue / Groat Road"
MODEL = "br_g117_102_avenue"
DATUM = 638.9
F = "G117-102-avenue"
SLAB = 0.3
S0, S1 = -0.5, 112.5
SEAT = 15.0  # abutment length (113 m less the 83 m span, halved)
BANDS = [
    -10.4,
    (-10.1, 0.2, CONC),
    (-7.7, 0.15, CONC),  # south walk
    (-7.2, 0.8, CONC),
    (7.8, 0.0, ASPHALT),
    (8.5, 0.15, CONC),  # bike lane curb
    (11.3, 0.0, ASPHALT),
    (11.8, 0.8, CONC),
    (13.9, 0.15, CONC),  # north walk
    (14.2, 0.2, CONC),
]


def build():
    fr = Frame(53.543010, -113.540331)
    ax, z = line(fr, way(F, 25601853), way(F, 504698254), way(F, 1278086768))
    y = lambda s: 662.82 - 0.0053 * (s - z) - DATUM
    s0, s1 = z + S0, z + S1
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1)
    d.sweep(BANDS, s0, s1, SLAB)
    d.slab(-10.4, 14.2, SLAB)
    a, b = s0 + SEAT, s1 - SEAT

    def depth(s):
        u = min(1.0, min(s - a, b - s) / 30.0)
        return 2.2 + 2.0 * (1 - max(0.0, u)) ** 2

    d.girders([-9.0 + i * 21.8 / 6 for i in range(7)], depth, SLAB, RUST, a, b, flange=0.35)  # fmt: skip
    # the abutments reach from the ends of the deck to the ends of the steel span
    d.s0, d.s1 = a, b
    for e in (0, 1):
        d.abutment(e, -10.4, 14.2, SLAB, depth=SEAT, inset=0.4)
    d.s0, d.s1 = s0, s1
    lead = [-10.2, (-7.3, 0.15, CONC), (11.5, 0.0, ASPHALT), (14.0, 0.15, CONC)]
    d.lead(lead, s0, s0 - 16.0, fade=9.0)
    d.lead(lead, s1, s1 + 16.0, fade=9.0)
    d.paint(0.2, YELLOWR, s0, s1)
    for t in (-3.7, 3.4):
        d.dashes(t, s0, s1)
    for t in (-10.25, 14.05):
        d.rail(t, 0.2, 1.25, s0, s1, rails=4)
    d.rail(-7.45, 0.8, 0.45, s0, s1, rails=1)
    for s, t, sg in ((31.0, 12.1, -1), (85.0, 12.1, -1), (31.5, -8.0, 1), (85.0, -8.0, 1)):  # fmt: skip
        d.lamp(z + s, t, sg, 0.1)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
