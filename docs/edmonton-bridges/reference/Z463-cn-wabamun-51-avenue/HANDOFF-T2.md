# Z463 CN at 51 Avenue, Wabamun: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z463.py`. Model `br_z463_cn_51_avenue_wabamun` (LOD vertices 2128 / 948), placed at 53.556700, -114.484800, datum 723.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The LiDAR shows no opening here, so the sim ground may bury the span.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z463` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z463-cn-wabamun-51-avenue` and then `python scenery-edmonton-bridges/tools/site_z463.py --sample`.
