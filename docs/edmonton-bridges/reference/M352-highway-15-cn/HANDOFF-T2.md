# M352 CN over Highway 15: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_m352.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_m352_highway_15_cn` (LOD vertices 5144 / 2498 / 948), placed at 53.7106, -113.2425, datum 618.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over Highway 15 southwest of Fort Saskatchewan: a single track on three steel spans of 1967 and two added when the highway was twinned.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 76701-1 | 14.2, 14.2, 15.5, 15.5, 15.5, 3.4 | -2.4 to 2.4 | 0.0 |

- The City aerial does not reach this site.
- No street photo was found.
- The 2018 LiDAR shows the bridge before it was lengthened by two spans for the second carriageway.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, the two spans added for the highway twinning (14.2 m each, from the 78 m bridge in OSM less the 1967 spans), girder colour.

## Sim checks for William

- The west end: the two added spans are newer than the LiDAR.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py m352` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py M352-highway-15-cn` and then `python scenery-edmonton-bridges/tools/site_m352.py --sample`.
