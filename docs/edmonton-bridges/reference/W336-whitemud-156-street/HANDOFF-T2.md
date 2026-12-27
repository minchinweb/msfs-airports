# W336 Whitemud / 156 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w336.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w336_whitemud_156_street` (LOD vertices 6436 / 2500 / 948), placed at 53.5120, -113.5904, datum 665.00 m. **Not compiled into the package and not seen in the sim.**

156 Street over Whitemud Drive, one two-way bridge.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 76681-1 | 12.3, 22.9, 23.8, 11.4 | -10.78 to 9.99 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w336` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W336-whitemud-156-street` and then `python scenery-edmonton-bridges/tools/site_w336.py --sample`.
