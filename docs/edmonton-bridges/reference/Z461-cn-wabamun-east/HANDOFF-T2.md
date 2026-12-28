# Z461 CN bridge at Wabamun, east: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z461.py`. Model `br_z461_cn_wabamun_east` (LOD vertices 5556 / 2500 / 948), placed at 53.553300, -114.451200, datum 722.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z461` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z461-cn-wabamun-east` and then `python scenery-edmonton-bridges/tools/site_z461.py --sample`.
