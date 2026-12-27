# Z371 CN over Fort Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z371.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z371_fort_road_cn` (LOD vertices 4820 / 2500 / 948), placed at 53.5835, -113.4469, datum 654.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over Fort Road: two single-track through plate girder bridges side by side, each with a span over each carriageway.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 79673-1 | 31.1, 35 | -3.0 to 3.0 | 1.24 |
| S | 79673-2 | 35, 31.1 | -3.6 to 2.4 | 1.24 |

- Fort Road was widened to six lanes by 2024 and the rail crossing with it. The LiDAR and the photos show the older single 31.1 m spans, so the second span follows OSM's 72 m bridge.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder type from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, the span over the second carriageway (35 m, through girders like the first).

## Sim checks for William

- The second span and the level of the wider Fort Road under it.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z371` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z371-fort-road-cn` and then `python scenery-edmonton-bridges/tools/site_z371.py --sample`.
