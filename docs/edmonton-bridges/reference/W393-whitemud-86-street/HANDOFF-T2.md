# W393 Whitemud / 86 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w393.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w393_whitemud_86_street` (LOD vertices 7708 / 2500 / 948), placed at 53.4849, -113.4533, datum 683.00 m. **Not compiled into the package and not seen in the sim.**

86 Street (76 Street) over Whitemud Drive. One structure carries both directions, with a median and a sidewalk.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 79368-1 | 33.3, 34.2 | -6.1 to 6.46 | 0.0 |
| N | 79368-1 | 33.3, 34.2 | -8.07 to 6.46 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w393` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W393-whitemud-86-street` and then `python scenery-edmonton-bridges/tools/site_w393.py --sample`.
