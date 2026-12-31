"""Z460 CN over Mink Creek: the two CN Edson Subdivision tracks over Mink Creek

Sourced (docs/edmonton-bridges/reference/Z460-cn-mink-creek NOTES.md, geometry.json):
  * plan: OSM
  * satellite view, viewed 2026-12-27: two ballasted tracks, abutment ends about 24 m apart
Assumed (flagged): short concrete spans on steel piles, three spans, height; no Alberta record and no photograph from the ground.  There is no LiDAR here: the model stands on the sim's own ground at one end (gen_bridges.ON_GROUND).
"""

from railspan import on_ground


def build():
    return on_ground(
        "Z460",
        "CN over Mink Creek",
        "br_z460_cn_mink_creek",
        "Z460-cn-mink-creek",
        1371598102,
        (8.0, 8.0, 8.0),
        "slab",
        a0=-0.8,
        tracks=(2.3, -2.3),
        t=(-5.2, 5.2),
        drop=5.0,
        off=2.3,
    )
