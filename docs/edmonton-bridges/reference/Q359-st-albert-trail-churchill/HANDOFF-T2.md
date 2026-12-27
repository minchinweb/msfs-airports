# Q359 St. Albert Trail / Sir Winston Churchill Avenue: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q359.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q359_st_albert_trail_churchill` (LOD vertices 7480 / 2500 / 948), placed at 53.6321, -113.6224, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

St. Albert Trail (Highway 2) over Sir Winston Churchill Avenue in St. Albert: one three-span concrete structure (1982) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 75215-1 | 13.5, 23.1, 12.1 | -9.45 to 6.09 | -0.085 |
| S | 75215-1 | 12.1, 23.1, 13.5 | -9.95 to 6.08 | -0.085 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q359` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q359-st-albert-trail-churchill` and then `python scenery-edmonton-bridges/tools/site_q359.py --sample`.
