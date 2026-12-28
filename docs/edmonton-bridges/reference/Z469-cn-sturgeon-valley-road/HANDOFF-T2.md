# Z469 CN over Township Road 542A: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z469.py`. Model `br_z469_cn_township_road_542a` (LOD vertices 2960 / 948), placed at 53.670600, -113.570700, datum 674.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Township Road 542A passes between the two braced towers.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z469` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z469.py --sample`.
