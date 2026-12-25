"""G347 Groat Road over Victoria Park Road, 200 m north of the river (Alberta 74281-1, 1955): a curved three-span concrete slab.

Sourced (docs/edmonton-bridges/reference/R304-groat, HANDOFF-G347.md): spans 9.4 / 13.7 / 9.4 m, 6 degree skew, 16.8 m wide (Alberta);
plan from the two OSM carriageways; barriers, lines and lamps from the current Esri aerial; deck level and crossfall (6 %, down to the west) from
the 2018 LiDAR.  Rehabilitated in 2019 in the Groat Bridge contract.  Assumed (flagged): slab thickness, column count and size.
"""

import sys

from bridgelib import *
import groat
from groat import Deck, way

CODE, TITLE = "G347", "Groat Road / Victoria Park Road"
MODEL = "br_g347_victoria_park"
DATUM = 626.2
F = "R304-groat"
SPANS = (9.4, 13.7, 9.4)
SLAB = 0.65
BANDS = [
    -8.0,
    (-7.6, 0.85, CONC),
    (0.2, 0.0, ASPHALT),
    (0.7, 0.85, CONC),
    (8.4, 0.0, ASPHALT),
    (8.8, 0.85, CONC),
]


def axis(fr):
    """Midway between the carriageways, from 60 m before the bridge way to 60 m past it (s = 60 at its south end)."""
    nb = fr.axis(way(F, 27127412, 25601739, 37749243))
    sb = fr.axis(way(F, -25601745, -25601743, -157597134))
    z = fr.axis(way(F, 27127412)).L
    pts = []
    for i in range(32):
        e, n = nb.en(z - 60.0 + 5.0 * i)
        q, _t = project(sb, e, n, 3000)
        u, v = sb.en(q)
        pts.append(((e + u) / 2, (n + v) / 2))
    return Axis(pts)


def build():
    fr = Frame(53.539926, -113.538096)
    ax = axis(fr)
    s0 = 60.0
    s1 = s0 + sum(SPANS)
    y = lambda s: 632.55 + 0.0102 * (s - 60.0) - DATUM
    m = BMesh()
    d = Deck(m, fr, ax, F, DATUM, y, s0, s1, k=-0.1, fall=-0.06)
    a, b = s0 - 9.0, s1 + 9.0
    d.sweep(BANDS, a, b, SLAB, step=3.0)
    d.slab(-8.0, 8.8, SLAB, step=3.0)
    lead = [-7.8, (0.2, 0.0, ASPHALT), (0.7, 0.2, CONC), (8.6, 0.0, ASPHALT)]
    d.lead(lead, a, a - 26.0)
    d.lead(lead, b, b + 26.0)
    for e in (0, 1):
        d.abutment(e, -8.0, 8.8, SLAB, inset=0.05)
    for s in (s0 + SPANS[0], s0 + SPANS[0] + SPANS[1]):
        d.bent(s, (-6.0, -2.0, 2.0, 6.5), 0.35, SLAB, 0.0, cap=(0.45, 0.6))
    for t, sw in ((-0.2, YELLOWR), (1.1, YELLOWR), (5.3, WHITE), (-3.9, WHITE), (-7.3, WHITE)):  # fmt: skip
        d.paint(t, sw, a, b)
    d.lamp(s0 - 8.0, 8.6, -1, 0.85)
    d.lamp(s1 + 8.0, -7.8, 1, 0.85)
    return groat.result(sys.modules[__name__], m, fr, axis=ax, deck=d)
