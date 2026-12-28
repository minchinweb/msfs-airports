# Z484 CN bridge east of Onoway, west: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z484.py`. Model `br_z484_cn_onoway_east_1` (LOD vertices 2836 / 948), placed at 53.708700, -114.042900, datum 681.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The bridge stands 2 m north of the OSM line: does it meet the track in the sim?

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z484` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z484.py --sample`.
