# Z495 CN bridge west of Sangudo 5: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z495.py`. Model `br_z495_cn_sangudo_5` (LOD vertices 1636 / 948), placed at 53.887900, -114.973100, datum 691.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z495` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z495.py --sample`.
