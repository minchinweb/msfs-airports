# Z492 CN trestle west of Sangudo 2: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z492.py`. Model `br_z492_cn_sangudo_trestle_2` (LOD vertices 11528 / 2500 / 948), placed at 53.888000, -114.935500, datum 673.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z492` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z492.py --sample`.
