# R332 Highway 17, south of Onion Lake: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r332.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r332_onion_lake_highway_17` (LOD vertices 22244 / 10000 / 2500 / 948), placed at 53.6037, -110.0110, datum 498.00 m. **Not compiled into the package and not seen in the sim.**

Highway 17 over the North Saskatchewan River at the Saskatchewan border: a six-span steel girder bridge (1985).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 70789-1 | 49, 63, 84, 84, 84, 70 | -4.74 to 5.49 | -0.07 |

- The City aerial does not reach this site.
- No street photo was found.
- The elevation files keep the name `-2018-1m.tif` that the tools expect; the flight is the one named above.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2021 LiDAR (NRCAN-Lloydminster_2021-1m); spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid shaft per pier; the sixth span (70 m) is the published total less the other five.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r332` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R332-onion-lake-highway-17` and then `python scenery-edmonton-bridges/tools/site_r332.py --sample`.
