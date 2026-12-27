# D356 Highway 643 / Sturgeon River: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_d356.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_d356_highway_643_sturgeon_river` (LOD vertices 4092 / 948), placed at 53.8329, -113.2830, datum 620.00 m. **Not compiled into the package and not seen in the sim.**

Highway 643 over the Sturgeon River east of Gibbons: a three-span concrete girder bridge (1967), two lanes.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 08641-1 | 12.2, 25.9, 12.2 | -6.77 to 4.75 | 0.0 |

- The City aerial does not reach this site.
- No street photo was found.
- OSM does not split the road at the bridge. `geometry.json` cuts a deck piece out of way 983147824 at Alberta's position; the ids 98314782401 to 98314782403 are ours, not OSM's.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py d356` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py D356-highway-643-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_d356.py --sample`.
