# Z445 CPKC over Blackmud Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z445.py`. Model `br_z445_cpkc_blackmud_creek` (LOD vertices 1312), placed at 53.379600, -113.519200, datum 686.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z445` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z445-cpkc-blackmud-creek` and then `python scenery-edmonton-bridges/tools/site_z445.py --sample`.
