# Z372 CN over the Capital Line: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z372.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z372_cn_over_lrt` (LOD vertices 3140 / 948), placed at 53.5849, -113.4380, datum 649.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway's East Junction line over the Capital Line LRT: one single-track three-span plate girder bridge (1990).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 82223-1 | 15.7, 25.6, 17.2 | -2.1 to 3.8 | 0.0 |

- Alberta's position (53.5835, -113.4409) is 215 m southwest, where the LRT is in a tunnel under the CN main line. OSM's 60.5 m East Junction bridge over the LRT matches Alberta's 58.5 m of spans.
- No street photo was found.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, square joints, steel colour, girder depth below the track; the LRT's overhead line is not drawn.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z372` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z372-cn-over-lrt` and then `python scenery-edmonton-bridges/tools/site_z372.py --sample`.
