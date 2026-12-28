# Z444 CPKC over 13 Avenue: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z444.py`. Model `br_z444_cpkc_13_avenue` (LOD vertices 1460), placed at 53.441400, -113.486200, datum 673.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The walls beside 13 Avenue are not modelled: look at how the sim ground meets the road.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z444` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z444-cpkc-13-avenue` and then `python scenery-edmonton-bridges/tools/site_z444.py --sample`.
