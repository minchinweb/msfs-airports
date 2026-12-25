# Q349 Highway 2 / CN, Morinville: Tier 2 handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_q349.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q349_highway_2_cn_morinville` (1,964 polygons, 1 chunk, last LOD 948 vertices), placed at 53.7965, -113.6612, datum 702.00 m. The package builds (exit 0). **Not seen in the sim.**

Highway 2 over the CN Westlock Subdivision, 0.6 km south of Q103. Two structures of three spans each: southbound from 1985 and northbound from 2024.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| S | 76054-2 | Southbound | 11.1, 13, 11.1 | -9.5 to 8.2 | 6.7 / none |
| N | 76054-3 | Northbound | 11, 16.26, 11 | -8.8 to 6.3 | 6.6 / none |

- **The northbound bridge is newer than the sources.** It replaced a 1966 bridge (76054-1) in 2024. The latest photo shows only its foundations. The spans are Alberta's, set on those foundations.
- Lane lines come from the 2014 image. In the latest one, both directions share the southbound bridge.
- The LiDAR is NRCan's mosaic, which holds the 2015 Gibbons survey. The City aerial is blank here.
- The approaches stop 240 m toward Q103, so the two models do not overlap.

**Sourced:** plan from OSM; levels and deck edges from NRCan's 1 m mosaic (2015 survey); joints, skews and lane lines from Esri World Imagery (2014 and 2025 releases); spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The northbound deck width (clear roadway plus 1.5 m) and level (the old bridge's), and that its lane lines are unchanged. Girder count and depth, column count and size, 4:1 grass slopes, the 6.5 m clearance limit over the track.

## Sim checks for William

- The northbound bridge, against the real one if you have seen it, and the clearance over the track.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py q349`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q349-highway-2-cn-morinville` and then `python scenery-edmonton-bridges/tools/site_q349.py --sample`.
