# Q346 Highway 37 / Sturgeon River: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_q346.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q346_highway_37_sturgeon_river` (1,194 polygons, 1 chunk, last LOD 948 vertices), placed at 53.7159, -113.5533, datum 649.20 m. The package builds (exit 0). **Not seen in the sim.**

Highway 37 over the Sturgeon River, 4 km west of Namao. One structure (1969), three spans. Added at William's request; the inventory had listed this point as Q102.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| H37 | 876-1 | Both directions | 15.2, 15.2, 15.2 | -6.4 to 6.3 | 3.2 to the ground / none |

- The river is not flattened. The sim keeps its own water and banks here.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from Esri World Imagery; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** 0.7 m girder depth. Girder count and depth, column count and size, 4:1 grass slopes.

## Sim checks for William

- The river level and the banks under the deck.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py q346`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q346-highway-37-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_q346.py --sample`.
