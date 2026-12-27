# Z368 Victoria Trail / Kennedale Ravine: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z368.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z368_victoria_trail_kennedale` (LOD vertices 9576 / 2500 / 948), placed at 53.5859, -113.3845, datum 620.00 m. **Not compiled into the package and not seen in the sim.**

Victoria Trail over the Kennedale Ravine: one tall two-span steel girder structure (1981) for both directions, with a path on the east side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 79326-1 | 51.5, 51.5 | -7.99 to 6.21 | 0.0 |
| S | 79326-1 | 51.5, 51.5 | -4.79 to 6.21 | 0.0 |

- The deck joints in the 2019 aerial match Alberta's spans.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z368` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z368-victoria-trail-kennedale` and then `python scenery-edmonton-bridges/tools/site_z368.py --sample`.
