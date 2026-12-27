# Z362 Boudreau Road / Sturgeon River: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z362.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z362_boudreau_road_sturgeon_river` (LOD vertices 7828 / 2500 / 948), placed at 53.6475, -113.6138, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

Boudreau Road over the Sturgeon River in St. Albert: twin three-span concrete bridges (1981), the southbound one with a path.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 79201-2 | 14.7, 25, 14.7 | -7.5 to 3.6 | 0.0 |
| N | 79201-1 | 14.7, 25, 14.7 | -2.4 to 6.8 | 0.0 |

- The City aerial does not reach this site.
- The northbound deck lies about 2.3 m left of its OSM line. The path is on the southbound bridge.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z362` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z362-boudreau-road-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_z362.py --sample`.
