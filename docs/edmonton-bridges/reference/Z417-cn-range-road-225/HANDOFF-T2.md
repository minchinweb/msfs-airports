# Z417 CN over Range Road 225: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z417.py`, a configuration for `tools/interchange.py`. Model `br_z417_cn_range_road_225` (LOD vertices 4052 / 948), placed at 53.5540, -113.2225, datum 684.00 m. **Compiled 2026-12-27; not seen in the sim.**

The CN Wainwright Subdivision over Range Road 225 and Oldman Creek: black plate girders on four steel bents, two of them braced together as a tower beside the creek.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | none | 9.1, 9.7, 7.4, 5.8, 7.3 | -3.0 to 3.0 | 0.0 |

- No Alberta record of the railway bridge. File 00175-1 is the road culvert for the creek beside it.
- The spans were worked out from the bearing of each bent in one Street View picture; expect about 0.5 m of error. The deck ends found this way agree with the LiDAR.

**Sourced:** plan from OSM; track level, deck edges and ends (2018 LiDAR); bent positions, colour and bracing (Street View, April 2026).

**Assumed:** girder count and depth, member sizes, slopes.

## Sim checks for William

- Range Road 225 passes between the first two bents from the east.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z417` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z417-cn-range-road-225` and then `python scenery-edmonton-bridges/tools/site_z417.py --sample`.
