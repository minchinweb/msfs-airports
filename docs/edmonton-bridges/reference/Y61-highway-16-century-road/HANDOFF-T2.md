# Y61 Highway 16 / Century Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y61.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y61_highway_16_century_road` (LOD vertices 9316 / 2500 / 948), placed at 53.5697, -113.8854, datum 668.00 m. **Not compiled into the package and not seen in the sim.**

Century Road over Highway 16 at Spruce Grove: one two-span concrete box structure (1989) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 78360-1 | 40, 40 | -4.6 to 5.5 | 0.0 |
| S | 78360-1 | 40, 40 | -6.29 to 5.51 | 0.0 |

- The City aerial does not reach this site.
- The southbound level is read by hand between the vehicles in the LiDAR.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y61` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y61-highway-16-century-road` and then `python scenery-edmonton-bridges/tools/site_y61.py --sample`.
