# W338 Whitemud / 53 Avenue: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w338.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w338_whitemud_53_avenue` (LOD vertices 8144 / 2500 / 948), placed at 53.4904, -113.5720, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

53 Avenue over Whitemud Drive, south of Quesnell Bridge. One structure carries both directions, with sidewalks on both sides.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 78531-1 | 32, 32 | -7.88 to 7.66 | 0.0 |
| E | 78531-1 | 32, 32 | -7.13 to 7.66 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w338` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W338-whitemud-53-avenue` and then `python scenery-edmonton-bridges/tools/site_w338.py --sample`.
