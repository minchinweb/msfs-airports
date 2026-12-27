# W342 Whitemud / 50 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w342.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w342_whitemud_50_street` (LOD vertices 8260 / 2500 / 948), placed at 53.4873, -113.4182, datum 677.00 m. **Not compiled into the package and not seen in the sim.**

50 Street over Whitemud Drive. One structure carries both directions, with a median and a sidewalk.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 80624-1 | 33.8, 35 | -5.87 to 10.12 | -0.1 |
| N | 80624-1 | 33.8, 35 | -8.68 to 10.13 | -0.1 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w342` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W342-whitemud-50-street` and then `python scenery-edmonton-bridges/tools/site_w342.py --sample`.
