# Z477 CN over Township Road 564: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z477.py`. Model `br_z477_cn_township_road_564` (LOD vertices 3844 / 948), placed at 53.861800, -113.304800, datum 640.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Township Road 564 passes under the long span.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z477` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z477.py --sample`.
