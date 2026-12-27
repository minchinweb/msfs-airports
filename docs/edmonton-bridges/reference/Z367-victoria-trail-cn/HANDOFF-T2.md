# Z367 CN over Victoria Trail: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z367.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z367_victoria_trail_cn` (LOD vertices 4568 / 2500 / 948), placed at 53.5760, -113.3829, datum 643.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over Victoria Trail: a single track on a four-span concrete bridge (1981).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 79232-1 | 12.5, 18, 18, 12.5 | -3.2 to 3.1 | -0.14 |


**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, nothing on the deck but the track.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z367` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z367-victoria-trail-cn` and then `python scenery-edmonton-bridges/tools/site_z367.py --sample`.
