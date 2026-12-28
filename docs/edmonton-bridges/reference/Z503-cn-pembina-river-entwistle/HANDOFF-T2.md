# Z503 CN over the Pembina River, Entwistle: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z503.py`. Model `br_z503_cn_pembina_river_entwistle` (LOD vertices 29080 / 10000 / 2500 / 948), placed at 53.592900, -115.002200, datum 713.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The two tall towers stand on the banks of the river.
- The end spans meet the ground.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z503` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z503.py --sample`.
