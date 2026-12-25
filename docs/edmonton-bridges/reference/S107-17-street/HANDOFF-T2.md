# S107 Sherwood Park Freeway / 17 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s107.py`, a configuration for `tools/interchange.py`. Model `br_s107_17_street` (3,588 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51715, -113.36913 with datum altitude 690.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| NB | 76092-2 N | 34.6, 39 | 15 degrees | -6.3 to 9.3 | 6.0 / 5.7 |
| SB | 76092-4 S | 34.6, 39 | 15 degrees | -6.3 to 9.3 | 6.3 / 6.0 |
| PATH | 76092-4 S | on the SB deck | 15 degrees | -1.5 to 2.55 | 6.4 / 6.0 |


**Sourced:** spans, girder type, skew, clear width and clearance (Alberta, 2016); abutment walls and edges from the 2018 LiDAR; path from the 2019 aerial; three-column bents from 2018 photos.

**Assumed:** girder count and depth (1.95 m), column size.

## Sim checks for William

- The approach embankments against the ramps.
