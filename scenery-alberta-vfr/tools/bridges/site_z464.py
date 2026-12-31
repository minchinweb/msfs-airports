"""Z464 CN Sundance Spur bridge: the CN spur to the Sundance power plant over a channel

Sourced (docs/edmonton-bridges/reference/Z464-cn-sundance-spur NOTES.md, geometry.json):
  * plan: OSM
  * satellite view, viewed 2026-12-27: brown timber-coloured deck about 11 m long over open water, short wing walls
Assumed (flagged): trestle form, three spans, height; no Alberta record and no photograph from the ground.  There is no LiDAR here: the model stands on the sim's own ground at one end (gen_bridges.ON_GROUND).
"""

from railspan import on_ground


def build():
    return on_ground(
        "Z464",
        "CN Sundance Spur bridge",
        "br_z464_cn_sundance_spur",
        "Z464-cn-sundance-spur",
        538109128,
        (3.67, 3.66, 3.67),
        "timber",
        a0=1.9,
        drop=4.0,
        timber=dict(refuge=False),
    )
