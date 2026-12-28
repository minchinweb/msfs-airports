# Z485 CN over Kilini Creek: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z485.py`. Model `br_z485_cn_kilini_creek` (LOD vertices 2900 / 948), placed at 53.699400, -114.123300, datum 684.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z485` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z485.py --sample`.
