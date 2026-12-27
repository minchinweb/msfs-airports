# R324 Highway 831, south of Waskatenau: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r324.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r324_waskatenau_highway_831` (LOD vertices 14840 / 2500 / 948), placed at 54.0588, -112.7802, datum 575.00 m. **Not compiled into the package and not seen in the sim.**

Highway 831 over the North Saskatchewan River south of Waskatenau: a five-span steel girder bridge (1963).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 13742-1 | 49.7, 62.5, 62.5, 62.5, 49.7 | -3.84 to 6.36 | 0.13 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r324` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R324-waskatenau-highway-831` and then `python scenery-edmonton-bridges/tools/site_r324.py --sample`.
