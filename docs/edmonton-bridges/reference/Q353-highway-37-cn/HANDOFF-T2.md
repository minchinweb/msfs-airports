# Q353 CN over Highway 37: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q353.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q353_highway_37_cn` (LOD vertices 3672 / 948), placed at 53.7148, -113.5581, datum 665.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over Highway 37 west of Namao: a single track on a 1912 bridge.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 76895-1 | 3.2, 4.3, 17.1, 7.1, 4.4 | -3.6 to 2.9 | 0.0 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, girder colour; steel under every span (the record has timber end spans).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q353` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q353-highway-37-cn` and then `python scenery-edmonton-bridges/tools/site_q353.py --sample`.
