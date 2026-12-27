# R291 Highway 11, Rocky Mountain House: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r291.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r291_rocky_mountain_house_highway_11` (LOD vertices 10224 / 2500 / 948), placed at 52.4100, -114.9542, datum 946.00 m. **Not compiled into the package and not seen in the sim.**

Highway 11 over the North Saskatchewan River at Rocky Mountain House: a five-span concrete girder bridge (1971), two lanes.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| B | 77177-1 | 33.5, 33.5, 33.5, 33.5, 33.5 | -6.39 to 7.22 | 0.0 |

- The City aerial does not reach this site.
- The street photos show the deck and the two-rail steel railings, not the girders.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder depth and colour; one solid pier shaft, as on most Alberta river bridges.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r291` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R291-rocky-mountain-house-highway-11` and then `python scenery-edmonton-bridges/tools/site_r291.py --sample`.
