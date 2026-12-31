"""Z440 CPKC bridge at Gwynne, west: the CPKC Wetaskiwin Subdivision over a side channel of Pipestone Creek.

Sourced: plan and length from OSM (docs/edmonton-bridges/reference/Z440-cpkc-gwynne-west); a satellite view shows a grey ballasted deck
about 6 m wide with walks at both edges.
Assumed (flagged): everything else (steel girders on concrete piers, spans, depth).  There is no LiDAR here: the model stands on the
sim's own ground at its west end (gen_bridges.ON_GROUND).
"""

from bridgelib import *
from interchange import rail_deck


def cpkc(code, title, model, folder, way, spans, foot, shift=0.0):
    """A steel girder railway bridge on the sim's ground, origin on the bank 4 m before the deck."""
    A, B = find_way(folder, way)
    fr = Frame(*A)
    ax = fr.axis([A, B])
    # m to the left, onto the sim's track (seen in the sim, 2026-12-29)
    A, B = fr.ll(*ax.en(0.0, shift)), fr.ll(*ax.en(ax.L, shift))
    ax = fr.axis([A, B])
    lat, lon = fr.ll(*ax.en(-4.0))
    fr = Frame(lat, lon)
    ax = fr.axis([A, B])
    m, L = BMesh(), ax.L
    rail_deck(
        m,
        ax,
        0.0,
        L,
        lambda s: 0.0,
        5.8,
        lambda s: -1.0,
        (0.0,),
        n_girders=4,
        depth=1.3,
        slab=0.35,
    )
    q, k = 0.0, L / sum(spans)
    for w in spans[:-1]:
        q += w * k
        prism(m, nose_plan(ax, q, 0.0, 0.6, 2.4, 0.5), foot, -1.77, CONCD)
    return dict(
        code=code,
        title=title,
        lat0=lat,
        lon0=lon,
        alt=740.0,
        parts=[(model, m)],
        frame=fr,
        axis=ax,
        views=[("a", 205.0, 25.0), ("b", 120.0, 20.0)],
        preview=dict(span=70.0, water=False),
    )


def build():
    return cpkc(
        "Z440",
        "CPKC bridge at Gwynne, west",
        "br_z440_cpkc_gwynne_west",
        "Z440-cpkc-gwynne-west",
        669620068,
        (10.2, 10.2),
        -6.0,
        shift=3.0,
    )
