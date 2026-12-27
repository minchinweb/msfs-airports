# Z361 Ray Gibbon Drive / Sturgeon River: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z361.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z361_ray_gibbon_drive_sturgeon_river` (LOD vertices 8712 / 2500 / 948), placed at 53.6196, -113.6570, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

Ray Gibbon Drive over the Sturgeon River in St. Albert: twin three-span concrete bridges (2008 and 2022).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 79146-1 | 16.4, 20, 16.4 | -10.5 to 5.6 | -0.1 |
| E | 79146-2 | 16, 20, 16 | -6.2 to 6.2 | -0.1 |

- The City aerial does not reach this site.
- The path runs on the outer side of the northbound bridge, behind a barrier, as the LiDAR shows.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps; the southbound bridge (2022, newer than the LiDAR): its width, and its level, taken from the northbound one.

## Sim checks for William

- The southbound bridge: its level and approaches. It is newer than the LiDAR.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z361` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z361-ray-gibbon-drive-sturgeon-river` and then `python scenery-edmonton-bridges/tools/site_z361.py --sample`.
