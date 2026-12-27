# H35 Henday / Callingwood Road (62 Avenue): Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h35.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h35_henday_callingwood_road` (LOD vertices 14188 / 2500 / 948), placed at 53.4943, -113.6591, datum 690.00 m. **Not compiled into the package and not seen in the sim.**

Callingwood Road (62 Avenue) over Henday Drive: one three-span structure for both directions, with a path on the north side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85010-1 | 44.008, 45.808, 32.906 | -9.82 to 6.65 | 0.16 |
| W | 85010-1 | 32.906, 45.808, 44.008 | -9.49 to 6.65 | 0.16 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h35` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H35-henday-callingwood-road` and then `python scenery-edmonton-bridges/tools/site_h35.py --sample`.
