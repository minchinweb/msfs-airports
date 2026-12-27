# W391 Whitemud / 97 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w391.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w391_whitemud_97_street` (LOD vertices 5604 / 2500 / 948), placed at 53.4809, -113.4794, datum 670.00 m. **Not compiled into the package and not seen in the sim.**

97 Street over Whitemud Drive, one two-way bridge with a sidewalk.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 79367-1 | 36.7, 40.5 | -9.87 to 7.24 | -0.19 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w391` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W391-whitemud-97-street` and then `python scenery-edmonton-bridges/tools/site_w391.py --sample`.
