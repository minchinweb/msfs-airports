# R329 Highway 41, south of Elk Point: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r329.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r329_elk_point_highway_41` (LOD vertices 18060 / 10000 / 2500 / 948), placed at 53.8615, -110.8980, datum 522.00 m. **Not compiled into the package and not seen in the sim.**

Highway 41 over the North Saskatchewan River south of Elk Point: a five-span steel girder bridge (1983).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 70318-1 | 61, 75, 75, 75, 61 | -6.44 to 5.98 | 0.21 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r329` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R329-elk-point-highway-41` and then `python scenery-edmonton-bridges/tools/site_r329.py --sample`.
