# W395 CPKC over Whitemud Drive: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w395.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w395_whitemud_cpkc` (LOD vertices 5428 / 2500 / 948), placed at 53.4804, -113.4907, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

The CPKC railway over Whitemud Drive, east of Gateway Boulevard: two tracks on steel girders.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 81611-1 | 31, 32 | -3.38 to 7.84 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w395` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W395-whitemud-cpkc` and then `python scenery-edmonton-bridges/tools/site_w395.py --sample`.
