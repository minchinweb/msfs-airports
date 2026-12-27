# W386 Whitemud / 122 Street and 119 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w386.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w386_whitemud_122_street` (LOD vertices 7792 / 2500 / 948), placed at 53.4831, -113.5412, datum 658.00 m. **Not compiled into the package and not seen in the sim.**

122 Street (119 Street south of the interchange) over Whitemud Drive. One structure carries both directions, with a median and a sidewalk.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82067-1 | 29.5, 30.5 | -9.2 to 7.79 | 0.0 |
| N | 82067-1 | 29.5, 30.5 | -6.02 to 7.79 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w386` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W386-whitemud-122-street` and then `python scenery-edmonton-bridges/tools/site_w386.py --sample`.
