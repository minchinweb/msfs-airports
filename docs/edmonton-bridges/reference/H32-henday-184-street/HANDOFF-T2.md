# H32 Henday / 184 Street (Cameron Heights Drive): Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h32.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h32_henday_184_street` (LOD vertices 13792 / 2500 / 948), placed at 53.4666, -113.6315, datum 681.00 m. **Not compiled into the package and not seen in the sim.**

184 Street (Cameron Heights Drive) over Henday Drive, on a skew. One structure carries both directions, with a path on the north side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85013-1 | 49.025, 66.037 | -4.01 to 6.94 | -0.6 |
| W | 85013-1 | 66.037, 49.025 | -11.65 to 7.08 | -0.6 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h32` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H32-henday-184-street` and then `python scenery-edmonton-bridges/tools/site_h32.py --sample`.
