# R297 Devon Bridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r297.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r297_devon` (LOD vertices 31728 / 10000 / 2500 / 948), placed at 53.3702, -113.7522, datum 632.60 m. **Not compiled into the package and not seen in the sim.**

The Devon Bridge: Highway 60 over the North Saskatchewan River at Devon, twin four-span steel girder bridges (1986), with a path on the east side of the northbound one.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 73694-1 | 70, 90, 90, 70 | -5.74 to 7.96 | 0.0 |
| N | 73694-2 | 70, 90, 90, 70 | -8.91 to 4.29 | 0.0 |

- No street-level photo and no City aerial show this bridge; the deck edges and ends come from the LiDAR.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).

## Sim checks for William

- The colour of the girders.
- The river surface against the sim's water.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r297` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R297-devon` and then `python scenery-edmonton-bridges/tools/site_r297.py --sample`.
