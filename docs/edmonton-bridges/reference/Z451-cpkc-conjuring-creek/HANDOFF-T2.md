# Z451 CPKC over Conjuring Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z451.py`. Model `br_z451_cpkc_conjuring_creek` (LOD vertices 2260 / 948), placed at 53.257500, -113.827700, datum 720.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z451` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z451-cpkc-conjuring-creek` and then `python scenery-edmonton-bridges/tools/site_z451.py --sample`.
