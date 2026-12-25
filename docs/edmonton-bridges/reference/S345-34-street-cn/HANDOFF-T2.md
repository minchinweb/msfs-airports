# S345 Sherwood Park Freeway / 34 Street and CN: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_s345.py`, a configuration for `tools/interchange.py`. Model `br_s345_34_street_cn` (3,976 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51713, -113.3901 with datum altitude 674.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| ST34 | 76094-1 | 27.4, 16.2, 27.4 | 3 degrees, drawn square | -7.6 to 7.3 | 5.1 / 5.17 measured |
| EB | 76093-1 E | 13.7, 19.2, 16.8 | 0 | -6.75 to 6.95 | 7.1 / 7.3 |
| WB | 76093-2 W | 16.8, 19.2, 13.7 | 0 | -7.05 to 6.65 | 6.9 / 7.3 |


New code, split from S106. 34 Street and the CN decks are 500 m apart in one model.

**Sourced:** spans, widths, clearances (Alberta, 1968); nine girders per span from the 2024 inspection of 34 Street; joints from the 2019 aerial; levels and edges from the 2018 LiDAR; the raking legs from 2018 photos.

**Assumed:** girder depths (1.05 and 0.7 m), leg size, rake and count, pier columns and girder count of the CN decks.

## Sim checks for William

- Clear freeway under 34 Street and clear track under the two CN decks.
