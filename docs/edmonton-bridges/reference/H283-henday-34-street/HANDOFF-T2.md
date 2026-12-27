# H283 Henday / 34 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h283.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h283_henday_34_street` (LOD vertices 5436 / 2500 / 948), placed at 53.4355, -113.3943, datum 719.00 m. **Not compiled into the package and not seen in the sim.**

34 Street over Henday Drive, one two-way bridge with a path on the west side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 85069-1 | 36.907, 36.907 | -9.45 to 4.49 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h283` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H283-henday-34-street` and then `python scenery-edmonton-bridges/tools/site_h283.py --sample`.
