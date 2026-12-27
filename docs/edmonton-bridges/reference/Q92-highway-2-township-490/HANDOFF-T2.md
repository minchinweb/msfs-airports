# Q92 Highway 2 / Township Road 490: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q92.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q92_highway_2_township_490` (LOD vertices 6488 / 2500 / 948), placed at 53.1922, -113.5982, datum 748.00 m. **Not compiled into the package and not seen in the sim.**

Township Road 490 (Glen Park Road) over Highway 2 south of Leduc: a two-way four-span bridge (1964).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 75677-1 | 13.1, 30, 30.8, 13.1 | -5.78 to 6.16 | 0.113 |

- The City aerial does not reach this site.
- Alberta lists rolled steel beams; the photos show brown weathering steel.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q92` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q92-highway-2-township-490` and then `python scenery-edmonton-bridges/tools/site_q92.py --sample`.
