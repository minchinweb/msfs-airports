# G117 102 Avenue over Groat Road: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_g117.py`, on the shared builder `tools/groat.py`. Model `br_g117_102_avenue` (2,705 polygons, 1 chunk, last LOD 948 vertices), placed at 53.543010, -113.540331 with datum altitude 638.90 m. The package builds (exit 0). **Not seen in the sim.**

**Sourced**

- 113 m overall, an 83 m steel span and 15.6 m integral abutments: the design paper. The joints on the Esri aerial are 113.0 m apart. Alberta file 02111-2 agrees on 83 m.
- Girders 4.2 m deep at the ends: ENR, 2015.
- Section, north to south: sidewalk, barrier, bike lane, curb, four lanes, barrier, sidewalk. 24.6 m overall, against 24.0 m in the LiDAR.
- Level 662.8 to 662.2 m: the 2018 LiDAR.
- Railing: the 2016 photograph.

**Assumed:** seven girder lines; 2.2 m deep at mid-span. The model's abutments are 15.0 m long, so that they and the 83 m span add up to 113 m.

**Left out:** the round openings in the railing end posts.
