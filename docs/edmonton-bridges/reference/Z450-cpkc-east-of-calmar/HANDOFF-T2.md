# Z450 CPKC bridge east of Calmar: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z450.py`. Model `br_z450_cpkc_east_of_calmar` (LOD vertices 2672 / 948), placed at 53.257700, -113.667900, datum 712.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z450` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z450-cpkc-east-of-calmar` and then `python scenery-edmonton-bridges/tools/site_z450.py --sample`.
