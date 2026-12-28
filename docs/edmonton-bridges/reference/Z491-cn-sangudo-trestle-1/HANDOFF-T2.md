# Z491 CN trestle west of Sangudo 1: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z491.py`. Model `br_z491_cn_sangudo_trestle_1` (LOD vertices 7644 / 2500 / 948), placed at 53.887400, -114.927700, datum 674.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z491` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z491.py --sample`.
