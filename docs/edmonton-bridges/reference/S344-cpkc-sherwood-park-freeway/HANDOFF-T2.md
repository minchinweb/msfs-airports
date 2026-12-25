# S344 CPKC over Sherwood Park Freeway: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s344.py`, a configuration for `tools/interchange.py`. Model `br_s344_cpkc_freeway` (1,275 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51481, -113.42482 with datum altitude 664.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| CP | 76096-1 | 11.6, 30.5, 30.5, 11.6 | 30 degrees | -9.1 to 1.0 | 5.4 / not published |


New code: this bridge was in no inventory. A train stood on it during the 2018 LiDAR flight, so `sample()` reads the deck level on the empty south half.

**Sourced:** spans, steel girders, skew and width (Alberta, 1968); the empty second-track half from the 2019 aerial; red girders, handrails and paired rectangular pier shafts from 2018 photos.

**Assumed:** girder count and depth (2.0 m), shaft widths.

## Sim checks for William

- Whether the sim draws its own track on the ground through the freeway.
- The track level where the model meets the sim's railway.
