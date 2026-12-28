# Z490 CN over the Pembina River, Sangudo: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z490.py`. Model `br_z490_cn_pembina_river_sangudo` (LOD vertices 33508 / 10000 / 2500 / 948), placed at 53.888200, -114.915900, datum 656.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Range Road 71 passes under the wider bay on the west bank.
- The four tall piers stand beside the river, not in the middle of it.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z490` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z490.py --sample`.
