# Z494 CN bridge west of Sangudo 4: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z494.py`. Model `br_z494_cn_sangudo_4` (LOD vertices 3348 / 948), placed at 53.886300, -114.964100, datum 686.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z494` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z494.py --sample`.
