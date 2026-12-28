# Z496 Rochfort Bridge: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z496.py`. Model `br_z496_cn_rochfort_bridge` (LOD vertices 60000 / 10000 / 2500 / 948, then 60000 / 10000 / 2500 / 948, then 5252 / 2498 / 950), placed at 53.903900, -115.020500, datum 663.00 m; Model `br_z496_cn_rochfort_bridge` (LOD vertices 60000 / 10000 / 2500 / 948, then 60000 / 10000 / 2500 / 948, then 5252 / 2498 / 950), placed at 53.903900, -115.020500, datum 663.00 m; Model `br_z496_cn_rochfort_bridge` (LOD vertices 60000 / 10000 / 2500 / 948, then 60000 / 10000 / 2500 / 948, then 5252 / 2498 / 950), placed at 53.903900, -115.020500, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Both carriageways of Highway 43 pass between the concrete piers.
- The steel spans clear the Paddle River.
- Frame rate near the bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z496` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z496.py --sample`.
