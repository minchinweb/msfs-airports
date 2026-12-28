# Z449 CPKC over Whitemud Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z449.py`. Model `br_z449_cpkc_whitemud_creek` (LOD vertices 2176 / 948), placed at 53.257700, -113.649800, datum 706.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z449` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z449-cpkc-whitemud-creek` and then `python scenery-edmonton-bridges/tools/site_z449.py --sample`.
