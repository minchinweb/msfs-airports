# Z498 CN over Range Road 83, Mayerthorpe: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z498.py`. Model `br_z498_cn_range_road_83` (LOD vertices 7292 / 2500 / 948), placed at 53.947600, -115.117500, datum 698.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Range Road 83 passes under the wider bay.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z498` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z498.py --sample`.
