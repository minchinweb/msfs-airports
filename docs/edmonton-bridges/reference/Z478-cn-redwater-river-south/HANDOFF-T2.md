# Z478 CN over the Redwater River, south: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z478.py`. Model `br_z478_cn_redwater_river_south` (LOD vertices 7976 / 2500 / 948), placed at 53.977500, -113.122300, datum 601.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z478` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z478.py --sample`.
