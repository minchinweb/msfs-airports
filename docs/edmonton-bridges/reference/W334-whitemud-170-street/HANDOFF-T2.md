# W334 Whitemud / 170 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w334.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w334_whitemud_170_street` (LOD vertices 11328 / 2500 / 948), placed at 53.5122, -113.6153, datum 665.00 m. **Not compiled into the package and not seen in the sim.**

170 Street over Whitemud Drive: two bridges, one for each direction.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82068-2 | 39.5, 41 | -6.39 to 11.53 | -0.33 |
| N | 82068-1 | 33, 38 | -5.57 to 8.69 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w334` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W334-whitemud-170-street` and then `python scenery-edmonton-bridges/tools/site_w334.py --sample`.
