# H33 Henday / Wedgewood Creek: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h33.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h33_henday_wedgewood_creek` (LOD vertices 16972 / 10000 / 2500 / 948), placed at 53.4709, -113.6472, datum 656.00 m. **Not compiled into the package and not seen in the sim.**

Henday Drive over Wedgewood Creek in west Edmonton: twin three-span concrete girder bridges (2005), three lanes each way.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 85012-1 | 41.5, 52, 41.5 | -7.85 to 7.57 | 0.0 |
| E | 85012-2 | 41.5, 52, 41.5 | -7.08 to 7.92 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps (the photos show a few on the barriers).

## Sim checks for William

- The creek below against the sim's terrain.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h33` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H33-henday-wedgewood-creek` and then `python scenery-edmonton-bridges/tools/site_h33.py --sample`.
