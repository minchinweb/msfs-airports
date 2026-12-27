# Q358 St. Albert Trail / Sturgeon River: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q358.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q358_st_albert_trail_sturgeon_river` (LOD vertices 7480 / 2500 / 948), placed at 53.6368, -113.6239, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

St. Albert Trail (Highway 2) over the Sturgeon River in St. Albert: one wide three-span concrete structure (1982) with a footway on each side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 72954-1 | 12.8, 12.5, 12.8 | -13.24 to 6.03 | 0.0 |
| S | 72954-1 | 12.8, 12.5, 12.8 | -12.57 to 6.03 | 0.0 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q358` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q358-st-albert-trail-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_q358.py --sample`.
