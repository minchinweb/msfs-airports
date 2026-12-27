# R331 R331: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r331.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r331_marwayne_highway_897` (LOD vertices 27480 / 10000 / 2500 / 948), placed at 53.6603, -110.3368, datum 507.00 m. **Not compiled into the package and not seen in the sim.**

Highway 897 over the North Saskatchewan River north of Marwayne (Lea Park): five steel through trusses (1957), two lanes.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 71145-1 | 61, 61, 61, 61, 61 | -2.85 to 4.85 | 0.0 |

- The City aerial does not reach this site.
- No street photo was found.
- The elevation files keep the name `-2018-1m.tif` that the tools expect; the flight is the one named above.

**Sourced:** plan from OSM; deck level, truss lines, truss height and shape, and span positions from the 2021 LiDAR (NRCAN-Lloydminster_2021-1m); spans, type, roadway width and 5.9 m overhead clearance from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, ten panels to a span, member sizes, paint colour, one solid shaft per pier, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r331` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R331-marwayne-highway-897` and then `python scenery-edmonton-bridges/tools/site_r331.py --sample`.
