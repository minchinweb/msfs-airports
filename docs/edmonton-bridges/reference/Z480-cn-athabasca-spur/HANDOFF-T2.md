# Z480 CN Athabasca Spur bridge: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z480.py`. Model `br_z480_cn_athabasca_spur` (LOD vertices 1972 / 948), placed at 53.873900, -113.638400, datum 696.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z480` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z480.py --sample`.
