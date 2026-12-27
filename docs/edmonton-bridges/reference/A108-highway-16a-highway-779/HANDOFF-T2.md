# A108 Highway 16A / Highway 779: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_a108.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_a108_highway_16a_highway_779` (LOD vertices 9536 / 2500 / 948), placed at 53.5412, -114.0019, datum 701.00 m. **Not compiled into the package and not seen in the sim.**

Highway 779 (48 Street) over Highway 16A at Stony Plain: one four-span concrete structure (1974) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 77254-1 | 13.7, 35.1, 35.1, 13.7 | -4.06 to 3.6 | 0.0 |
| S | 77254-1 | 13.7, 35.1, 35.1, 13.7 | -5.54 to 3.6 | 0.0 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py a108` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py A108-highway-16a-highway-779` and then `python scenery-edmonton-bridges/tools/site_a108.py --sample`.
