# A110 Highway 16A / Highway 60: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_a110.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_a110_highway_16a_highway_60` (LOD vertices 10872 / 2500 / 948), placed at 53.5413, -113.7626, datum 710.00 m. **Not compiled into the package and not seen in the sim.**

Highway 60 over Highway 16A: one four-span concrete structure (1975) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 77521-1 | 24.4, 32, 27.4, 24.4 | -4.27 to 2.98 | 0.0 |
| S | 77521-1 | 24.4, 27.4, 32, 24.4 | -8.37 to 2.98 | 0.0 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py a110` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py A110-highway-16a-highway-60` and then `python scenery-edmonton-bridges/tools/site_a110.py --sample`.
