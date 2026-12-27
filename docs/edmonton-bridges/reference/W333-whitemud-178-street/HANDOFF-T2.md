# W333 Whitemud / 178 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w333.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w333_whitemud_178_street` (LOD vertices 7784 / 2500 / 948), placed at 53.5121, -113.6300, datum 669.00 m. **Not compiled into the package and not seen in the sim.**

178 Street over Whitemud Drive. One structure carries both directions, with a median and a sidewalk.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82066-1 | 32, 30 | -8.39 to 8.32 | 0.0 |
| N | 82066-1 | 32, 30 | -4.57 to 8.32 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w333` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W333-whitemud-178-street` and then `python scenery-edmonton-bridges/tools/site_w333.py --sample`.
