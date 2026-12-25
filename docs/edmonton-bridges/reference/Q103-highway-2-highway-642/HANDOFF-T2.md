# Q103 Highway 2 / Highway 642: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_q103.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q103_highway_2_highway_642` (2,382 polygons, 1 chunk, last LOD 948 vertices), placed at 53.8018, -113.6612, datum 699.00 m. The package builds (exit 0). **Not seen in the sim.**

Highway 2 over Highway 642 (100 Avenue) west of Morinville. Two structures: northbound from 1966 and southbound from 1985, three spans each.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| S | 76102-2 | Southbound | 10, 20, 10 | -7.0 to 8.8 | 5.6 / 5.46 |
| N | 76102-1 | Northbound | 12.2, 16.8, 12.2 | -8.3 to 7.0 | 5.3 / 5.46 |

- The 2018 LiDAR does not reach here. Levels come from NRCan's mosaic, which holds the 2015 Gibbons survey.
- The City aerial is blank here. Esri imagery sits 1 to 2 m off the LiDAR; edges follow the LiDAR.

**Sourced:** plan from OSM; levels and deck edges from NRCan's 1 m mosaic (2015 survey); joints, skews and lane lines from Esri World Imagery; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** 0.7 m (1966) and 1.0 m (1985) girder depth. Girder count and depth, column count and size, 4:1 grass slopes.

## Sim checks for William

- The clearance over Highway 642.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py q103`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q103-highway-2-highway-642` and then `python scenery-edmonton-bridges/tools/site_q103.py --sample`.
