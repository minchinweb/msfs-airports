# Z468 Baseline Road over CPKC: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z468.py`. Model `br_z468_baseline_road_cpkc` (LOD vertices 9280 / 2500 / 948), placed at 53.541200, -113.373400, datum 672.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The two carriageways meet at the median with no gap.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z468` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z468-baseline-road-cpkc` and then `python scenery-edmonton-bridges/tools/site_z468.py --sample`.
