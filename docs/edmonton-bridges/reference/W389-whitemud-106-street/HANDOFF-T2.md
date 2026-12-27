# W389 Whitemud / 106 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w389.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w389_whitemud_106_street` (LOD vertices 7104 / 2500 / 948), placed at 53.4812, -113.5043, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

106 Street over Whitemud Drive. One structure carries both directions, with a median and sidewalks on both sides.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82064-1 | 33, 26 | -8.18 to 6.05 | 0.32 |
| N | 82064-1 | 33, 26 | -8.13 to 6.04 | 0.32 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w389` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W389-whitemud-106-street` and then `python scenery-edmonton-bridges/tools/site_w389.py --sample`.
