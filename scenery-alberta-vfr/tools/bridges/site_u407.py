"""U407 23 Avenue underpass, Capital Line South (under construction in 2026, modelled finished): walled ramps down to a covered section
under the 23 Avenue and 111 Street corner.
Portals and wall lengths: scaled from the plan in the City's 2024 booklet (pages 15 and 16).  Street levels: 2018 LiDAR.
Assumed: rail depth (6.5 m below the street at the portals), walls, copings.  The booklet has most of the Skyrattler berm removed west of
the south ramp, so the ground there is levelled.
"""

from lrtlib import _T, CS, PARTNER
from lrtunder import *

GAP = profile([(CS(4440), 4.3), (CS(4660), 11.94)])


def build():
    left = lambda s: GAP(s) + 2.7
    out = underpass("U407", "23 Avenue underpass", [
        dict(rid=112, s0=CS(3965), s1=CS(4211), R=-2.7, L=7.0, mouth=CS(4211), top=[(CS(3965), 679.4), (CS(4100), 680.0), (CS(4211), 678.9)], right=(CS(3965), CS(4211)), left=(CS(3965), CS(4211))),
        dict(rid=112, s0=CS(4404), s1=CS(4631), R=-2.7, L=left, mouth=CS(4404), top=[(CS(4404), 676.9), (CS(4480), 676.2), (CS(4631), 675.3)], right=(CS(4404), CS(4631)), left=(CS(4404), CS(4631))),
    ], CONC, coping=CONCD)  # fmt: skip
    # the berm levelled beside the south ramp
    ax, fr = out["axis"], out["frame"]
    top = profile(
        [(3820, 678.4), (3965, 679.4), (4100, 680.0), (4211, 678.9), (4300, 677.6)]
    )
    for a, b in zip(grid(3820.0, 4300.0, 20.0), grid(3820.0, 4300.0, 20.0)[1:]):
        inner = 7.9 if b <= 4212 else -2.0
        ring = [
            ax.en(CS(s), t) for s, t in ((a, inner), (b, inner), (b, 15.0), (a, 15.0))
        ]
        out["terrain_extra"].append(("flatten", "U407 berm removed", round(top((a + b) / 2), 2), [fr.ll(*p) for p in ring]))  # fmt: skip
    return out
