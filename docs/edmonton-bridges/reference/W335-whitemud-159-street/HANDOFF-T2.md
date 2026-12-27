# W335 Whitemud / 159 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w335.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w335_whitemud_159_street` (LOD vertices 7944 / 2500 / 948), placed at 53.5120, -113.5967, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

159 Street over Whitemud Drive. One structure carries both directions, with a median and sidewalks on both sides.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 78071-1 | 24.5, 24.5 | -7.8 to 6.42 | 0.0 |
| N | 78071-1 | 24.5, 24.5 | -6.87 to 6.42 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w335` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W335-whitemud-159-street` and then `python scenery-edmonton-bridges/tools/site_w335.py --sample`.
