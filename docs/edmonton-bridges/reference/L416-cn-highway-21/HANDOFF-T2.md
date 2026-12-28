# L416 CN over Highway 21: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_l416.py`, a configuration for `tools/interchange.py`. Model `br_l416_cn_highway_21` (LOD vertices 5352 / 2500 / 948), placed at 53.5655, -113.2468, datum 676.00 m. **Compiled 2026-12-27; not seen in the sim.**

The CN Wainwright Subdivision over Highway 21, just south of the Highway 16 cloverleaf (Y86). One track on a concrete deck wide enough for a second.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 77780-1 | 13.7, 23.3, 23.3, 13.7 | -7.8 to 2.9 | -0.754 |

- Alberta lists the spans as 23.3, 23.3, 13.7, 13.7 m. Street View shows the two long ones over the two carriageways, so the short ones are put at the ends.
- The deck edges in the LiDAR give 10.7 m, the published width.

**Sourced:** plan from OSM; spans, width and skew (Alberta); track level and deck edges (2018 LiDAR); span order, piers, girders and handrails (Street View, July 2026).

**Assumed:** girder count and depth, column size, slopes.

## Sim checks for William

- The middle pier stands between the two carriageways.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py l416` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py L416-cn-highway-21` and then `python scenery-edmonton-bridges/tools/site_l416.py --sample`.
