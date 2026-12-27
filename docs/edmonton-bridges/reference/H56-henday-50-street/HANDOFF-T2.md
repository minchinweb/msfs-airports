# H56 Henday / 50 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h56.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h56_henday_50_street` (LOD vertices 11556 / 2500 / 948), placed at 53.4356, -113.4180, datum 711.00 m. **Not compiled into the package and not seen in the sim.**

50 Street over Henday Drive. One structure carries both directions, with a path on the west side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 85068-1 | 55.317, 55.317 | -8.2 to 5.42 | 0.0 |
| N | 85068-1 | 55.317, 55.317 | -7.6 to 5.42 | 0.0 |

- The northbound side widens by about 2 m toward its south end, as in the aerial.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h56` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H56-henday-50-street` and then `python scenery-edmonton-bridges/tools/site_h56.py --sample`.
