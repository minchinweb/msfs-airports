"""R286 track bridge over the North Saskatchewan River near the Weeping Wall (OSM way 663996306).

Sourced: line from OSM; an aerial shows a narrow deck about 11 m by 3 m.  Assumed: everything else (timber deck on two steel beams, kerbs, no
railing, concrete ends).  No LiDAR: placed on the sim's own ground at the east end (gen_bridges.ON_GROUND).
"""

from bridgelib import *

A, B = (52.1209703, -116.9838301), (52.1208764, -116.9839642)


def build():
    fr = Frame(*A)
    ax = fr.axis([A, B])
    m, L = BMesh(), ax.L
    ribbon(m, ax, 0, L, -1.5, 1.5, 0.0, 0.15, TIMBER, step=2)
    for t in (-1.0, 1.0):
        ribbon(m, ax, 0.3, L - 0.3, t - 0.15, t + 0.15, -0.6, -0.01, RUST)
    for t in (-1.4, 1.4):
        ribbon(m, ax, 0, L, t - 0.1, t + 0.1, 0.16, 0.4, TIMBER)
    for p, q in ((-0.6, 0.9), (L - 0.9, L + 0.6)):
        ribbon(m, ax, p, q, -1.8, 1.8, -3.0, -0.62, CONCD)
    return dict(
        code="R286",
        title="Track bridge near the Weeping Wall",
        lat0=A[0],
        lon0=A[1],
        alt=1503.9,
        parts=[("br_r286_track_bridge", m)],
        frame=fr,
        axis=ax,
        views=[("a", 300.0, 12.0)],
        preview=dict(water=False),
    )
