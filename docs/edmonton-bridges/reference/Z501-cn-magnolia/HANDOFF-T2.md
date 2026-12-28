# Z501 CN trestle over Highway 16, Magnolia: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z501.py`. Model `br_z501_cn_magnolia` (LOD vertices 43744 / 9998 / 2498 / 948), placed at 53.592000, -114.858500, datum 731.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Both carriageways of Highway 16 pass between the concrete piers.
- Highway 757 passes between two towers.
- No tower stands in the Sturgeon River.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z501` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z501.py --sample`.
