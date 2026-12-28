# Z481 CN bridge near Bruderheim, east: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z481.py`. Model `br_z481_cn_bruderheim_east` (LOD vertices 1496 / 948), placed at 53.768300, -112.814000, datum 645.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The real bents stand at an angle to the track; these are square.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z481` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z481.py --sample`.
