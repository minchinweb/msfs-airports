# W394 Whitemud / 34 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w394.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w394_whitemud_34_street` (LOD vertices 8136 / 2500 / 948), placed at 53.4872, -113.3938, datum 689.00 m. **Not compiled into the package and not seen in the sim.**

34 Street over Whitemud Drive. One structure carries both directions, with a median and a path.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 85137-1 | 33.5, 31.5 | -9.98 to 10.37 | 0.215 |
| N | 85137-1 | 33.5, 31.5 | -6.76 to 10.36 | 0.215 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w394` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W394-whitemud-34-street` and then `python scenery-edmonton-bridges/tools/site_w394.py --sample`.
