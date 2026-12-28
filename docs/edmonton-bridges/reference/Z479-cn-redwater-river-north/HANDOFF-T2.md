# Z479 CN over the Redwater River, north: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z479.py`. Model `br_z479_cn_redwater_river_north` (LOD vertices 2864 / 948), placed at 53.980200, -113.122900, datum 601.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z479` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z479.py --sample`.
