# R293 Highway 11A, Rocky Mountain House: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r293.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r293_rocky_mountain_house_highway_11a` (LOD vertices 10476 / 2500 / 948), placed at 52.3764, -114.9399, datum 954.00 m. **Not compiled into the package and not seen in the sim.**

Highway 11A over the North Saskatchewan River at Rocky Mountain House: a three-span steel girder bridge (2005) with a path on the downstream side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 09847-2 | 53, 67, 53 | -8.88 to 4.38 | 0.0 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; the path (OSM) shares the deck; one solid pier shaft, as on most Alberta river bridges.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r293` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R293-rocky-mountain-house-highway-11a` and then `python scenery-edmonton-bridges/tools/site_r293.py --sample`.
