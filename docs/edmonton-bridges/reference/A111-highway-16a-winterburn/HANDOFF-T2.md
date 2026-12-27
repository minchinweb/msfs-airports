# A111 Highway 16A / Winterburn Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_a111.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_a111_highway_16a_winterburn` (LOD vertices 10128 / 2500 / 948), placed at 53.5412, -113.6887, datum 696.00 m. **Not compiled into the package and not seen in the sim.**

Winterburn Road (215 Street) over Highway 16A (Stony Plain Road): one three-span steel girder structure (1972) for both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 72705-1 | 30.5, 51.8, 30.5 | -4.47 to 4.27 | 0.0 |
| S | 72705-1 | 30.5, 51.8, 30.5 | -5.29 to 4.27 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py a111` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py A111-highway-16a-winterburn` and then `python scenery-edmonton-bridges/tools/site_a111.py --sample`.
