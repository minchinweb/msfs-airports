# Z470 CN trestle west of Crozier Avenue: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z470.py`. Model `br_z470_cn_crozier_west` (LOD vertices 4608 / 2500 / 948), placed at 53.684200, -113.540900, datum 660.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The farm lane passes under the wider bay.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z470` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z470.py --sample`.
