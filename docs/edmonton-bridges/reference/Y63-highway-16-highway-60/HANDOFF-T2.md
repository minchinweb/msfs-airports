# Y63 Highway 16 / Highway 60: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y63.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y63_highway_16_highway_60` (LOD vertices 12216 / 2500 / 948), placed at 53.5698, -113.7633, datum 675.00 m. **Not compiled into the package and not seen in the sim.**

Highway 60 over Highway 16 west of Edmonton: two separate three-span steel girder bridges (1995), the southbound one wider.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 78802-1 | 34, 34, 28 | -4.57 to 4.83 | 0.0 |
| S | 78802-2 | 28, 34, 34 | -6.88 to 5.17 | 0.0 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y63` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y63-highway-16-highway-60` and then `python scenery-edmonton-bridges/tools/site_y63.py --sample`.
