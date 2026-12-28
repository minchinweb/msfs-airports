# Z472 CN over the Sturgeon River, Trestle Ridge: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z472.py`. Model `br_z472_cn_sturgeon_river_trestle_ridge` (LOD vertices 14596 / 2500 / 948), placed at 53.701400, -113.536700, datum 648.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The real track curves slightly; the deck is straight.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z472` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z472.py --sample`.
