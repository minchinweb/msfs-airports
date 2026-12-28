# Z476 CN over the Sturgeon River, Gibbons: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z476.py`. Model `br_z476_cn_sturgeon_river_gibbons` (LOD vertices 50768 / 10000 / 2500 / 948), placed at 53.851000, -113.301400, datum 622.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The river passes between the two concrete piers.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z476` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z476.py --sample`.
