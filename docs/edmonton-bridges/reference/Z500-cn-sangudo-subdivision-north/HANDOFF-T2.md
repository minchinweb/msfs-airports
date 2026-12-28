# Z500 CN bridge northwest of Mayerthorpe: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z500.py`. Model `br_z500_cn_sangudo_subdivision_north` (LOD vertices 6216 / 2500 / 948), placed at 54.021300, -115.247700, datum 724.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z500` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z500.py --sample`.
