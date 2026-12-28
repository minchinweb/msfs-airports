# Z488 CN bridge west of Onoway: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z488.py`. Model `br_z488_cn_onoway_west` (LOD vertices 1412 / 948), placed at 53.704000, -114.242100, datum 712.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The bridge stands 3 m off the OSM line: does it meet the track in the sim?

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z488` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z488.py --sample`.
