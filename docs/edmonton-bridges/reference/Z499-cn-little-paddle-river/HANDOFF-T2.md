# Z499 CN over the Little Paddle River, Mayerthorpe: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z499.py`. Model `br_z499_cn_little_paddle_river` (LOD vertices 10264 / 2500 / 948), placed at 53.959800, -115.150800, datum 690.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The fill reaches the sim ground on both sides and does not cover the river.
- The sim ground may already hold a fill: look for doubled slopes.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z499` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z499.py --sample`.
