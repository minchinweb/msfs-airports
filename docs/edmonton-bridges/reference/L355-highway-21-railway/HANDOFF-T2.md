# L355 Highway 21 over CPKC: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_l355.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_l355_highway_21_railway` (LOD vertices 11344 / 2500 / 948), placed at 53.6045, -113.2457, datum 652.00 m. **Not compiled into the package and not seen in the sim.**

Highway 21 over the CPKC railway at Akenside: twin three-span steel girder bridges (1982 and 1983) on a 52 degree skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 79441-1 | 25, 31, 25 | -6.8 to 5.8 | -1.31 |
| S | 79441-2 | 25, 31, 25 | -7.01 to 6.02 | -1.3 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py l355` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py L355-highway-21-railway` and then `python scenery-edmonton-bridges/tools/site_l355.py --sample`.
