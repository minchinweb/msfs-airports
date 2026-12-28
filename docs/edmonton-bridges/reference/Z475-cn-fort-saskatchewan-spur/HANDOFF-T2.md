# Z475 CN industrial spur bridge, Fort Saskatchewan: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z475.py`. Model `br_z475_cn_fort_saskatchewan_spur` (LOD vertices 2596 / 948), placed at 53.716400, -113.189100, datum 618.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z475` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z475.py --sample`.
