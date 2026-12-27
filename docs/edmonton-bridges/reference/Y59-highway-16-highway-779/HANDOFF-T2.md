# Y59 Highway 16 / Highway 779: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y59.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y59_highway_16_highway_779` (LOD vertices 8624 / 2500 / 948), placed at 53.5697, -114.0003, datum 698.00 m. **Not compiled into the package and not seen in the sim.**

Highway 779 over Highway 16 north of Stony Plain: one two-span steel girder structure (1998) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 81874-1 | 40.9, 40.9 | -6.0 to 4.59 | -0.21 |
| S | 81874-1 | 40.9, 40.9 | -5.82 to 4.58 | -0.21 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y59` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y59-highway-16-highway-779` and then `python scenery-edmonton-bridges/tools/site_y59.py --sample`.
