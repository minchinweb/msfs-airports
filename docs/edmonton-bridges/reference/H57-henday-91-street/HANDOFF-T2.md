# H57 Henday / 91 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h57.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h57_henday_91_street` (LOD vertices 12744 / 2500 / 948), placed at 53.4375, -113.4668, datum 681.00 m. **Not compiled into the package and not seen in the sim.**

91 Street over Henday Drive, just east of the Calgary Trail interchange (H27). One structure carries both directions, with a path on the west side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 85023-1 | 55.61, 59.411 | -10.01 to 6.05 | -0.082 |
| N | 85023-1 | 59.411, 55.61 | -8.8 to 6.05 | -0.082 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h57` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H57-henday-91-street` and then `python scenery-edmonton-bridges/tools/site_h57.py --sample`.
