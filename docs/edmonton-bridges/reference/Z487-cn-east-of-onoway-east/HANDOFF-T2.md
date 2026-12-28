# Z487 CN bridge east of Onoway, east: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z487.py`. Model `br_z487_cn_onoway_east_2` (LOD vertices 4024 / 948), placed at 53.708100, -113.971900, datum 676.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z487` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z487.py --sample`.
