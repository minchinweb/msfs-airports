# Q100 Calgary Trail / Ellerslie Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q100.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q100_ellerslie_road` (LOD vertices 14228 / 2500 / 948), placed at 53.4248, -113.4931, datum 681.00 m. **Not compiled into the package and not seen in the sim.**

Ellerslie Road over Calgary Trail and Gateway Boulevard (Highway 2): one four-span structure for both directions, with a path on the south side. The creek bridge to the west is not part of it.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85040-1 | 29.5, 33.5, 33.5, 29.5 | -6.42 to 6.07 | 0.0 |
| W | 85040-1 | 29.5, 33.5, 33.5, 29.5 | -7.29 to 6.07 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q100` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q100-ellerslie-road` and then `python scenery-edmonton-bridges/tools/site_q100.py --sample`.
