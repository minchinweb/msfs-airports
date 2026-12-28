# Z471 CN over Crozier Avenue: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z471.py`. Model `br_z471_cn_crozier_avenue` (LOD vertices 1432 / 948), placed at 53.687000, -113.533000, datum 661.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The sim ground may fill the arch: the LiDAR shows the road open, but the sim terrain may not.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z471` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z471.py --sample`.
