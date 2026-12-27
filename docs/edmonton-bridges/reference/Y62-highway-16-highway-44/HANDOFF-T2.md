# Y62 Highway 16 / Highway 44: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y62.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y62_highway_16_highway_44` (LOD vertices 8696 / 2500 / 948), placed at 53.5703, -113.8091, datum 666.00 m. **Not compiled into the package and not seen in the sim.**

Highway 44 over Highway 16 east of Spruce Grove: one two-span steel girder structure (1992) for both directions, on a skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 80965-1 | 42, 42 | -5.9 to 4.78 | 0.39 |
| S | 80965-1 | 42, 42 | -5.8 to 4.78 | 0.39 |

- The City aerial does not reach this site.
- The deck slopes across, so the two carriageways differ by up to 0.3 m. The southbound level is read by hand between the vehicles.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y62` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y62-highway-16-highway-44` and then `python scenery-edmonton-bridges/tools/site_y62.py --sample`.
