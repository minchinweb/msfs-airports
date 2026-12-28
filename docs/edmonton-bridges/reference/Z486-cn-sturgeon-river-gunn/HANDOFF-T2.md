# Z486 CN over the Sturgeon River, Gunn: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z486.py`. Model `br_z486_cn_sturgeon_river_gunn` (LOD vertices 3880 / 948), placed at 53.717100, -114.283400, datum 715.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The bridge stands 2 m north of the OSM line: does it meet the track in the sim?

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z486` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z486.py --sample`.
