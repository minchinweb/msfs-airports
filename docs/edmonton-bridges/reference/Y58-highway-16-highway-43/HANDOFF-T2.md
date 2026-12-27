# Y58 Highway 16 / Highway 43: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y58.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y58_highway_16_highway_43` (LOD vertices 9468 / 2500 / 948), placed at 53.5702, -114.2214, datum 724.00 m. **Not compiled into the package and not seen in the sim.**

Highway 16 over Highway 43 west of Stony Plain: twin three-span concrete bridges (1961) on a skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 75195-1 | 14, 24.4, 17.1 | -7.34 to 6.37 | -0.795 |
| W | 75195-2 | 17.1, 24.4, 14 | -7.89 to 5.8 | -0.735 |

- The City aerial does not reach this site.
- The girders are painted blue, as in the street photo.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps on the decks.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y58` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y58-highway-16-highway-43` and then `python scenery-edmonton-bridges/tools/site_y58.py --sample`.
