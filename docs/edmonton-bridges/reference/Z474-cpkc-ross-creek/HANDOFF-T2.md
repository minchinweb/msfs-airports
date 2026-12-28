# Z474 CPKC over Ross Creek: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z474.py`. Model `br_z474_cpkc_ross_creek` (LOD vertices 2916 / 948), placed at 53.676800, -113.131300, datum 634.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z474` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z474.py --sample`.
