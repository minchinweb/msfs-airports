# S106 Sherwood Park Freeway / Argyll Road: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s106.py`, a configuration for `tools/interchange.py`. Model `br_s106_argyll_flyover` (1,500 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51596, -113.43113 with datum altitude 664.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| EB | 76097-2 | 23.0, 31.1, 24.1, 19.1 | 59 degrees | -5.9 to 5.9 | 5.3 / not published |


This box was listed as "34 Street and 67 Street", one marker halfway between two places. S106 is now only this flyover, which carries the eastbound freeway over the westbound ramp to Argyll Road. The eastern part is S345.

**Sourced:** spans, steel girders and width (Alberta, 2012); joint skew and lamps from the 2019 aerial; levels from the 2018 LiDAR; the three-column bent north of the road and the square hammerhead south of it from 2018 photos.

**Assumed:** girder depth (1.6 m), column sizes, the third pier (drawn like the first).

## Sim checks for William

- Clear road under the deck, and the skewed ends against the terrain.
