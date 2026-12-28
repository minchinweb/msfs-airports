# Z457 CN over St. Albert Trail: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z457.py`. Model `br_z457_cn_st_albert_trail` (LOD vertices 7008 / 2500 / 948), placed at 53.583600, -113.558900, datum 668.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z457` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z457-cn-st-albert-trail` and then `python scenery-edmonton-bridges/tools/site_z457.py --sample`.
