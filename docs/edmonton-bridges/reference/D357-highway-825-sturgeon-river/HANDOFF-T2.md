# D357 Highway 825 / Sturgeon River: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_d357.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_d357_highway_825_sturgeon_river` (LOD vertices 4280 / 2500 / 948), placed at 53.7872, -113.2233, datum 609.00 m. **Not compiled into the package and not seen in the sim.**

Highway 825 over the Sturgeon River: a two-way three-span steel girder bridge (2022).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 02301-2 | 17.9, 17.9, 17.9 | -5.9 to 7.1 | 0.25 |

- The City aerial does not reach this site.
- The LiDAR is from 2018 and shows the bridge that this one replaced in 2022, on the same line. Its level and its edges are used, widened to the published 12.0 m roadway.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).

## Sim checks for William

- The bridge is newer than the LiDAR: its level and its approaches.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py d357` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py D357-highway-825-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_d357.py --sample`.
