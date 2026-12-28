# Z418 CN over Township Road 530: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z418.py`, a configuration for `tools/interchange.py`. Model `br_z418_cn_township_road_530` (LOD vertices 7268 / 2500 / 948), placed at 53.5415, -113.1314, datum 712.00 m. **Compiled 2026-12-27; not seen in the sim.**

The two tracks of the CN Wainwright Subdivision over Township Road 530 (Baseline Road), 2 miles south of Highway 16 at Ardrossan. Two different bridges 5.6 m apart: rusty steel through girders on the southwest track, a pale concrete deck on the northeast one.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| SW | none | 9.0, 22.3, 14.2 | -3.0 to 3.0 | 0.0 |
| NE | none | 14.7, 17.8, 14.7 | -3.3 to 2.5 | 0.0 |

- No Alberta record of the railway bridges. File 78165-1 is a road over the railway that was proposed and not built.
- A train stood on the northeast track in the 2018 LiDAR. Its level is read from the bare track at each end of the bridge.
- The spans were worked out from bearings in two Street View pictures. The piers are good to about 1 m, the abutments to about 3 m.

**Sourced:** plan from OSM; track levels, southwest deck edge (2018 LiDAR); pier and abutment positions, girder types and colours (Street View, May 2026).

**Assumed:** girder count and depth below the track, pile count, column size, northeast deck edges, slopes.

## Sim checks for William

- The road passes between the piers of both bridges.
- Nothing flickers where the two railway embankments meet.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z418` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z418-cn-township-road-530` and then `python scenery-edmonton-bridges/tools/site_z418.py --sample`.
