# Z482 CN bridge near Bruderheim, west: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z482.py`. Model `br_z482_cn_bruderheim_west` (LOD vertices 1496 / 948), placed at 53.771100, -112.821400, datum 645.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z482` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z482.py --sample`.
