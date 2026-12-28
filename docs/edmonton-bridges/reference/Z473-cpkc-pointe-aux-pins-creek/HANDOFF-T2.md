# Z473 CPKC over Pointe-aux-Pins Creek: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z473.py`. Model `br_z473_cpkc_pointe_aux_pins_creek` (LOD vertices 5708 / 2500 / 948), placed at 53.616300, -113.230200, datum 630.00 m. **Compiled into the package 2026-12-28, not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z473` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z473.py --sample`.
