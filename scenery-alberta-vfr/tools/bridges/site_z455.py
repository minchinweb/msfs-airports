"""Z455 Former railway bridge near Breton: a disused timber bridge of the abandoned CPKC Breton line

Sourced (docs/edmonton-bridges/reference/Z455-former-railway-breton NOTES.md, geometry.json):
  * plan: OSM
  * satellite view, viewed 2026-12-27: brown deck with cross timbers, no rails, about 61 m long; it starts about 27 m west of the OSM bridge, so the model is moved along the line
Assumed (flagged): trestle form, 15 spans, height 8 m; no Alberta record and no photograph from the ground.  There is no LiDAR here: the model stands on the sim's own ground at one end (gen_bridges.ON_GROUND).
"""

from railspan import on_ground


def build():
    return on_ground(
        "Z455",
        "Former railway bridge near Breton",
        "br_z455_former_railway_breton",
        "Z455-former-railway-breton",
        98675739,
        (61.0 / 15,) * 15,
        "timber",
        a0=-27.0,
        off=12.5,  # onto the old bridge in the sim's photo (2026-12-29)
        drop=8.0,
        timber=dict(refuge=False, bare=True),
    )
