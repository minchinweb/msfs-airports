# Z507 Range Road 75A over CN, Evansburg: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z507.py`. Model `br_z507_range_road_75a_evansburg` (LOD vertices 4248 / 2500 / 948), placed at 53.594900, -115.021400, datum 780.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The tracks pass between the piers.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z507` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z507.py --sample`.
