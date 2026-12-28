# Z447 CPKC over Bigstone Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z447.py`. Model `br_z447_cpkc_bigstone_creek` (LOD vertices 5104 / 2498 / 950), placed at 53.038500, -113.435700, datum 748.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- A pier near the middle is seen only from above; the two equal spans are a guess.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z447` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z447-cpkc-bigstone-creek` and then `python scenery-edmonton-bridges/tools/site_z447.py --sample`.
