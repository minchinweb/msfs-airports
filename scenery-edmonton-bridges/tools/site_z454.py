"""Z454 Former railway bridge at Sunnybrook Creek: a disused timber bridge of the abandoned CPKC Breton line

Sourced (docs/edmonton-bridges/reference/Z454-sunnybrook-creek NOTES.md, geometry.json):
  * plan: OSM
  * satellite view, viewed 2026-12-27: brown deck with cross timbers, no rails; solid for about 49 m from the west abutment and ragged for 6 m more.  About 14 m further east stands the other
    abutment; trees, or a missing piece, lie between
Assumed (flagged): trestle form, 13 spans, height 7 m, the east end closed at 55 m; no Alberta record and no photograph from the ground.  There is no LiDAR here: the model stands on the sim's own ground at one end (gen_bridges.ON_GROUND).
"""

from railspan import on_ground


def build():
    return on_ground(
        "Z454",
        "Former railway bridge at Sunnybrook Creek",
        "br_z454_sunnybrook_creek",
        "Z454-sunnybrook-creek",
        98678160,
        (55.0 / 13,) * 13,
        "timber",
        a0=-4.0,
        drop=7.0,
        timber=dict(refuge=False, bare=True),
    )
