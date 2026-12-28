# Z489 CN bridge beside Highway 43, Cherhill: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z489.py`. Model `br_z489_cn_cherhill` (LOD vertices 2328 / 948), placed at 53.824900, -114.711000, datum 716.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The bridge stands 3 m off the OSM line: does it meet the track in the sim?

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z489` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z489.py --sample`.
