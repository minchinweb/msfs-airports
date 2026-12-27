# Y64 Highway 16 / Winterburn Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_y64.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_y64_highway_16_winterburn` (LOD vertices 8136 / 2500 / 948), placed at 53.5703, -113.6891, datum 696.00 m. **Not compiled into the package and not seen in the sim.**

Winterburn Road (215 Street) over Highway 16 at the west edge of Edmonton: one two-span steel girder structure (1999) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 85048-1 | 39, 39 | -7.03 to 5.28 | -0.165 |
| S | 85048-1 | 39, 39 | -5.6 to 5.29 | -0.165 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py y64` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Y64-highway-16-winterburn` and then `python scenery-edmonton-bridges/tools/site_y64.py --sample`.
