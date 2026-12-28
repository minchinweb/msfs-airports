# Z505 CN bridge west of Wildwood: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z505.py`. Model `br_z505_cn_wildwood` (LOD vertices 1972 / 948), placed at 53.605500, -115.270300, datum 786.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z505` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z505.py --sample`.
