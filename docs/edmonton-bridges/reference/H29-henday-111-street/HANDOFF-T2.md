# H29 Henday / 111 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h29.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h29_henday_111_street` (LOD vertices 12012 / 2500 / 948), placed at 53.4347, -113.5195, datum 684.00 m. **Not compiled into the package and not seen in the sim.**

111 Street over Henday Drive, west of the Blackmud Creek arches (H28): one structure for both directions, with a path on the east side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 85019-1 | 55, 51 | -7.23 to 6.71 | 0.0 |
| S | 85019-1 | 51, 55 | -4.66 to 6.7 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h29` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H29-henday-111-street` and then `python scenery-edmonton-bridges/tools/site_h29.py --sample`.
