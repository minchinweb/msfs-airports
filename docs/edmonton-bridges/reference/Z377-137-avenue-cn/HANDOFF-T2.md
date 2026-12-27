# Z377 CN over 137 Avenue: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z377.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z377_137_avenue_cn` (LOD vertices 3624 / 948), placed at 53.5994, -113.5654, datum 676.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over 137 Avenue: a single track on a two-span steel girder bridge (2010).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 85307-1 | 24.8, 20.8 | -5.85 to 8.75 | 0.0 |

- The deck is wider than its one track, as Alberta's 14.6 m says.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder type from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, nothing on the deck but the track.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z377` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z377-137-avenue-cn` and then `python scenery-edmonton-bridges/tools/site_z377.py --sample`.
