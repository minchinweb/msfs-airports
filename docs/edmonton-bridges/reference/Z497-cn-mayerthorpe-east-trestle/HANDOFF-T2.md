# Z497 CN trestle east of Mayerthorpe: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z497.py`. Model `br_z497_cn_mayerthorpe_east` (LOD vertices 23548 / 10000 / 2500 / 948), placed at 53.937500, -115.077700, datum 680.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z497` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z497.py --sample`.
