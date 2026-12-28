# Z443 CPKC over 63 Avenue: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z443.py`. Model `br_z443_cpkc_63_avenue` (LOD vertices 8764 / 2500 / 948), placed at 53.499900, -113.491400, datum 666.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Tracks sit on both decks, and the piers stand clear of the lanes of 63 Avenue.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z443` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z443-cpkc-63-avenue` and then `python scenery-edmonton-bridges/tools/site_z443.py --sample`.
