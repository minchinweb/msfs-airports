# H34 Henday / Lessard Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h34.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h34_henday_lessard_road` (LOD vertices 12216 / 2500 / 948), placed at 53.4800, -113.6584, datum 689.00 m. **Not compiled into the package and not seen in the sim.**

Lessard Road over Henday Drive. One structure carries both directions, with a path on the north side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85011-1 | 50, 50 | -10.05 to 6.66 | 0.0 |
| W | 85011-1 | 50, 50 | -14.52 to 6.66 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h34` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H34-henday-lessard-road` and then `python scenery-edmonton-bridges/tools/site_h34.py --sample`.
