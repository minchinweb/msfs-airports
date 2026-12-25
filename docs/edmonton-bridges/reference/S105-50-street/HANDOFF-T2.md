# S105 Sherwood Park Freeway / 50 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s105.py`, a configuration for `tools/interchange.py`. Model `br_s105_50_street` (2,030 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51434, -113.41844 with datum altitude 666.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| NB half | 76095-1 | 29, 29 | 13 degrees | -7.35 to 7.35 | 5.1 / not published |
| SB half | 76095-1 | 29, 29 | 13 degrees | -6.7 to 7.4 | 5.2 / not published |


The City plans to replace this bridge with a wider one; that work is not funded.

**Sourced:** spans, concrete girders, skew and widths (Alberta, 1968); footways and the raised median from the 2019 aerial; levels from the 2018 LiDAR.

**Assumed:** girder count and depth (1.1 m), pier columns.

## Sim checks for William

- The join with Z126 north of the ramp signals: Z126 leaves street level about 60 m north of them.
