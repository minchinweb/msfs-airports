# Z467 CN bridge in St. Albert: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z467.py`. Model `br_z467_cn_st_albert` (LOD vertices 2696 / 948), placed at 53.612800, -113.642200, datum 663.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z467` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z467-cn-st-albert-path` and then `python scenery-edmonton-bridges/tools/site_z467.py --sample`.
