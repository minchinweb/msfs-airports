# Z493 CN bridge west of Sangudo 3: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z493.py`. Model `br_z493_cn_sangudo_3` (LOD vertices 2444 / 948), placed at 53.887600, -114.948600, datum 680.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z493` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z493.py --sample`.
