# Z452 CPKC bridge west of Calmar: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z452.py`. Model `br_z452_cpkc_west_of_calmar` (LOD vertices 2116 / 948), placed at 53.257500, -113.836100, datum 723.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z452` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z452-cpkc-west-of-calmar` and then `python scenery-edmonton-bridges/tools/site_z452.py --sample`.
