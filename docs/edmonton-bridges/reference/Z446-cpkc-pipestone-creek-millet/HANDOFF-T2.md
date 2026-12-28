# Z446 CPKC over Pipestone Creek, Millet: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z446.py`. Model `br_z446_cpkc_pipestone_creek` (LOD vertices 2628 / 948), placed at 53.079200, -113.465500, datum 738.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z446` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z446-cpkc-pipestone-creek-millet` and then `python scenery-edmonton-bridges/tools/site_z446.py --sample`.
