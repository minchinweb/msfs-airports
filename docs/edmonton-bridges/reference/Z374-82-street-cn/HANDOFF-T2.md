# Z374 CN over 82 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z374.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z374_82_street_cn` (LOD vertices 8856 / 2500 / 948), placed at 53.5836, -113.4673, datum 661.00 m. **Not compiled into the package and not seen in the sim.**

The CN yard over 82 Street: five tracks on a four-span concrete bridge (1966).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 82240-1 | 8.8, 12.5, 12.5, 8.8 | -8.6 to 15.7 | 0.0 |


**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, nothing on the deck but the tracks.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z374` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z374-82-street-cn` and then `python scenery-edmonton-bridges/tools/site_z374.py --sample`.
