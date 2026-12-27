# R330 Highway 893, south of Heinsburg: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r330.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r330_heinsburg_highway_893` (LOD vertices 19992 / 10000 / 2500 / 948), placed at 53.7714, -110.5333, datum 507.00 m. **Not compiled into the package and not seen in the sim.**

Highway 893 over the North Saskatchewan River south of Heinsburg: a five-span steel girder bridge (1961).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 75315-1 | 72.2, 79.2, 85.3, 79.2, 72.2 | -6.51 to 3.42 | 0.09 |

- The City aerial does not reach this site.
- No street photo was found.
- The elevation files keep the name `-2018-1m.tif` that the tools expect; the flight is the one named above.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2024 LiDAR (NRCAN-Frog_Lake_2024-1m); spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid shaft per pier.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r330` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R330-heinsburg-highway-893` and then `python scenery-edmonton-bridges/tools/site_r330.py --sample`.
