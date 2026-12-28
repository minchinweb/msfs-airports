# Z504 CN bridge at Lakeshore Road: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z504.py`. Model `br_z504_cn_lakeshore_road` (LOD vertices 1424 / 948), placed at 53.573000, -114.619300, datum 724.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z504` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z504.py --sample`.
