# S104 Mill Creek Bridge: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s104.py`, a configuration for `tools/interchange.py`. Model `br_s104_mill_creek` (5,075 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51803, -113.47338 with datum altitude 642.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| EB half | 06617-1 | 24.9, 25.6, 31.2, 31.2, 31.2, 30.0, 24.6, 24.0 | 0 | -5.65 to 5.0 | ravine |
| WB half | 06617-1 | the same | 0 | -7.25 to 3.4 | ravine |


**Span order.** Alberta lists only the first five spans (24.4, 24.4, 24.4, 29.9, 29.9). The nine joints on the aerial read as two short, four long, two short, so the aerial is used, scaled to the published length.

**Sourced:** eight spans, 222.7 m, 21.3 m gross and 15.8 m clear width (Alberta, 1961); joints and footways from the 2019 aerial; levels and edges from the 2018 LiDAR; barriers and rails from street photos.

**Assumed:** girder count and depth (1.6 m), two round columns per half at each pier, lamp spacing. No photo of the underside was found.

## Sim checks for William

- Whether the ravine terrain leaves the piers standing free.
- Whether the sim already draws this bridge and doubles it.
- The flag poles along the deck are not modelled.
