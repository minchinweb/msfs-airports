# Y60 Highway 16 / Jennifer Heil Way: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y60.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y60_highway_16_jennifer_heil_way` (LOD vertices 8100 / 2500 / 948), placed at 53.5696, -113.9338, datum 674.00 m. **Not compiled into the package and not seen in the sim.**

Jennifer Heil Way (Campsite Road) over Highway 16 at Spruce Grove: one two-span steel girder structure (2004) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 82043-1 | 40, 40 | -5.34 to 4.64 | -0.22 |
| S | 82043-1 | 40, 40 | -5.98 to 4.64 | -0.22 |

- The City aerial does not reach this site.
- The deck levels are read by hand between the vehicles in the LiDAR.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y60` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y60-highway-16-jennifer-heil-way` and then `python scenery-edmonton-bridges/tools/site_y60.py --sample`.
