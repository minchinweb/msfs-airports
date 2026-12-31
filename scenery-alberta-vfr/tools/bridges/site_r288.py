"""R288 Bighorn Dam: the walkway from the dam crest to the water intake tower (OSM way 286019018 is near it).

Sourced: line, 68 m length, 5 m width and the tower's 10 m square top from an aerial, a few metres either way (the tower leans in the picture).
Assumed: everything vertical (girder depth, tower depth, rails, the frame on the tower); no pier shows in the walkway's shadow, so none is modelled.
The dam itself is an earth bank and is left to the sim's terrain.  No LiDAR: placed on the sim's own ground at the crest end
(gen_bridges.ON_GROUND).
"""

from bridgelib import *

MID = (
    52.310274,
    -116.32701155,
)  # middle of the OSM way: the aerial was measured from here
SHORE, TOWER = (-5.2, -30.8), (-17.8, 36.4)  # crest end, tower end (m)


def build():
    f0 = Frame(*MID)
    a, b = f0.ll(*SHORE), f0.ll(*TOWER)
    fr = Frame(*a)
    ax = fr.axis([a, b])
    m, L = BMesh(), ax.L
    ribbon(m, ax, -3.0, L, -2.5, 2.5, 0.0, 0.3, CONC, step=10)
    for t in (-1.7, 1.7):
        ribbon(m, ax, -1.0, L, t - 0.25, t + 0.25, -2.4, -0.01, CONCD, step=20)
    ribbon(m, ax, -4.0, 1.0, -3.0, 3.0, -5.0, -2.41, CONCD)
    for t in (-2.4, 2.4):
        for y in (0.85, 1.35):
            ribbon(m, ax, -3.0, L, t - 0.04, t + 0.04, y - 0.05, y + 0.05, GREY)
        for i in range(29):
            s = -2.9 + (L + 2.8) * i / 28
            ribbon(m, ax, s - 0.05, s + 0.05, t - 0.05, t + 0.05, 0.3, 1.3, GREY)
    s0, s1 = L - 0.1, L + 10.4
    ribbon(m, ax, s0, s1, -5.2, 5.2, -45.0, 0.45, CONC)
    ribbon(m, ax, s0 + 2.5, s1 - 2.0, -3.0, 3.0, 0.45, 4.2, LROOF, sw_top=GREY)
    for t in (-5.1, 5.1):
        ribbon(m, ax, s0, s1, t - 0.08, t + 0.08, 0.45, 1.5, GREY)
    ribbon(m, ax, s1 - 0.16, s1, -5.0, 5.0, 0.45, 1.5, GREY)
    return dict(
        code="R288",
        title="Bighorn Dam intake walkway",
        lat0=a[0],
        lon0=a[1],
        alt=1319.4,
        parts=[("br_r288_bighorn_intake", m)],
        frame=fr,
        axis=ax,
        views=[("a", 60.0, 15.0)],
        preview=dict(water=False),
    )
