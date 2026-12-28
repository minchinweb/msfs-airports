# Z462 CN bridge at Wabamun, west: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z462.py`. Model `br_z462_cn_wabamun_west` (LOD vertices 21508 / 10000 / 2500 / 948), placed at 53.555200, -114.453900, datum 722.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The caps and piles stand in the water, not on a filled causeway.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z462` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z462-cn-wabamun-west` and then `python scenery-edmonton-bridges/tools/site_z462.py --sample`.
