# D354 CN over Highway 28A: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_d354.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_d354_highway_28a_cn` (LOD vertices 4424 / 2500 / 948), placed at 53.8377, -113.3222, datum 645.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over Highway 28A at Gibbons: a single track on a skewed three-span concrete bridge (1973).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 76398-1 | 4.6, 17.7, 21.6, 19.5 | -4.8 to 1.8 | 0.66 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, span order.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py d354` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py D354-highway-28a-cn` and then `python scenery-edmonton-bridges/tools/site_d354.py --sample`.
