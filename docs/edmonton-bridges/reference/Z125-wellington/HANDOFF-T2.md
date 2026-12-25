# Z125 Wellington Bridge: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_z125.py`, on the shared builder `tools/groat.py`. Model `br_z125_wellington` (1,518 polygons, 1 chunk, last LOD 948 vertices), placed at 53.543048, -113.548035 with datum altitude 653.00 m. The package builds (exit 0). **Not seen in the sim.**

**This is the least certain of the Groat models.** The new bridge is due at the end of 2026. No drawing or photograph of it was found, and the aerials still show the 1932 arch.

**Sourced**

- One clear span with no piers, four lanes, a path on the north, a sidewalk on the south, barriers, handrails and decorative lights: the City.
- Path 4.2 m and sidewalk 2.8 m: the City's 2023 update, when an arch was still planned.
- Line: OSM. Level 664.4 m: the old deck in the 2018 LiDAR.

**Assumed**

- A 56 m span, about 4 m beyond each end of the old 47 m arch.
- Weathering-steel girders. The tender allowed steel or NU2400 concrete, and no source says which was built.
- Seven girders 2.3 m deep, and 22.5 m overall. The April 2024 preliminary drawing had 23.78 m, later to be reduced.
- The lamp design and the new deck level.

## To correct it

A photograph from the ravine trail would settle the girder type, the span and the abutments. A new aerial would settle the width. The values are at the top of `site_z125.py`.
